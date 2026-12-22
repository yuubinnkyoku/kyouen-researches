"""Independent verification of Round-31: F8388608 and F16777216 base changes.

Verifies output/f8388608_base_change_geometry.json,
output/f16777216_base_change_geometry.json and the extended
output/tower_summary.json (24 rows) without importing
f8388608_f16777216_census.py or tower_summary.py.

The verifier:
  1. Enumerates W(E6) from e6.generators()/e6.enumerate_group (51840 elements)
     and labels every element by (order, 27-cycle type, trace) computed from
     field_spectrum.json.  Recomputes literal g^k for k=1..24 by repeated
     composition over all 51840 elements; g^23 and g^24 are additionally
     cross-checked through independent addition chains, through g^24 * g^-1
     (inverse permutation), and through g^4, g^6, g^7, g^11, g^12 products.
  2. Verifies the F8388608 (g^23) and F16777216 (g^24) Frobenius class maps on
     all 25 classes, including:
        - 23 mod order in {0,1,2,3,5,7,11}; 24 mod order in {0,4,6};
        - literal class(g^23) = class(g) for all 25 classes (identity map),
          literal class(g^23) = formula (C1 / class(g) / power[k]);
        - literal class(g^24) = power[4] (orders 5,10), power[6] (order 9),
          C1 otherwise; literal g^4, g^6 equal power[4], power[6];
        - literal traces and 27-cycle types equal those of the target class.
  3. Rebuilds all 36 rows for both fields and compares every row, partition,
     point/line histogram, t-value set, 27-line orbit list, summary, bounds
     and checks block against the stored JSONs and hard-coded Round-31
     constants.  Point counts are checked against q^2+1+q*t; line counts
     against c1+23c23 (F8388608) / c1+2c2+3c3+4c4+6c6+8c8+12c12+24c24
     (F16777216), and both against the literal number of fixed lines of
     g^23 / g^24.
  4. Verifies the F8388608 partition equals the stored F128 partition (and
     the F2 class partition) per rep, and that F128 is NOT a subfield of
     F8388608 (7 does not divide 23: the equality is a class-map fact).
     Verifies F16777216 contains F4,F8,F16,F64,F256,F4096 (2,3,4,6,8,12 | 24),
     recomputes the F16/F64-isomorphism closure from the stored F16 classes
     and F64 components (19 components), checks it equals the claimed
     F4096/ F16777216 closure components, checks all components lie inside
     one Frobenius class and each class is a union of components, and the
     bounds 3<=N<=19.
  5. Verifies the 24-row tower_summary.json: every row rebuilt from literal
     g^e for all 24 fields q=2^e (class maps, points, lines, t-values),
     Frobenius counts, 27-line counts, point ranges, partition sizes,
     exact counts q<=64, upper bounds, the new q=8388608/q=16777216 rows,
     and the new same_partition_groups including
     {2,128,...,8388608}.
  6. Small-q sanity: direct evaluation at all 15 nonzero points of F2^4 for
     the 36 F2 reps; all 24 stored field geometries checked against literal
     g^e (points q^2+1+q*t, lines = fixed lines of g^e).

Writes only output/verify_f8388608_f16777216_geometry.json.
Run with:  uv run --locked python verify_f8388608_f16777216_geometry.py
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
Q23 = 8388608            # 2^23
Q24 = 16777216           # 2^24
BASE23 = Q23 * Q23 + 1   # 70368744177665
BASE24 = Q24 * Q24 + 1   # 281474976710657

# Round-31 claimed constants, hard-coded so a changed JSON cannot move them.
EXPECTED_SIZES_23 = {
    "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4, "C14": 2,
    "C15": 2, "C16": 1, "C17": 1, "C18": 2, "C19": 1, "C20": 6, "C21": 1,
    "C22": 2, "C23": 2, "C24": 2, "C25": 2,
}
EXPECTED_POINT_HIST_23 = {
    70368727400449: 1, 70368735789057: 3, 70368744177665: 8,
    70368752566273: 11, 70368760954881: 9, 70368769343489: 2,
    70368777732097: 1, 70368786120705: 1,
}
EXPECTED_LINE_HIST_23 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_T23 = [-2, -1, 0, 1, 2, 3, 4, 5]
EXPECTED_ORBITS_27_23 = []

EXPECTED_SIZES_24 = {"C1": 30, "C11": 2, "C15": 4}
EXPECTED_POINT_HIST_24 = {
    281474943156225: 2, 281475010265089: 4, 281475094151169: 30,
}
EXPECTED_LINE_HIST_24 = {0: 2, 2: 4, 27: 30}
EXPECTED_T24 = [-2, 2, 7]
EXPECTED_ORBITS_27_24 = [
    66880, 66881, 66882, 66891, 66904, 66912, 66913, 66920, 66921,
    67144, 67145, 67176, 67194, 67195, 67920, 67928, 68105, 68109,
    68121, 68125, 68169, 68173, 68185, 68189, 69968, 69969, 70178,
    70179, 70192, 78091,
]
EXPECTED_CLOSURE_SIZES_24 = [8, 7, 2, 2, 2, 2] + [1] * 13

QS = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192,
      16384, 32768, 65536, 131072, 262144, 524288, 1048576, 2097152,
      4194304, 8388608, 16777216]
EXPECTED_NFROB = [18, 10, 12, 7, 17, 6, 18, 6, 11, 9, 18, 4, 18, 10,
                  10, 6, 18, 5, 18, 6, 12, 10, 18, 3]
EXPECTED_N27 = [0, 2, 2, 5, 2, 15, 0, 11, 4, 6, 0, 24, 0, 2, 4, 11,
                0, 17, 0, 9, 2, 2, 0, 30]
EXPECTED_GROUPS = [[2, 128, 2048, 8192, 131072, 524288, 8388608],
                   [4, 16384, 4194304],
                   [8, 2097152],
                   [256, 65536]]
ISO_EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
UPPER_EXPECT = {
    128: 36, 256: 22, 512: 30, 1024: 24, 2048: 36, 4096: 19, 8192: 36,
    16384: 25, 32768: 29, 65536: 22, 131072: 36, 262144: 21,
    524288: 36, 1048576: 21, 2097152: 30, 4194304: 25, 8388608: 36,
    16777216: 19,
}
EXPECTED_NEW_ROW_23 = {
    "q": 8388608, "degree": 23, "n_frobenius_classes": 18,
    "n_iso_classes_lower": 18, "n_iso_classes_upper": 36,
    "iso_classes_exact": False, "n_27_line_orbits": 0,
    "t_values": [-2, -1, 0, 1, 2, 3, 4, 5],
    "min_points": 70368727400449, "max_points": 70368786120705,
    "invariants_complete": None, "aut": None,
    "partition_sizes": {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1},
}
EXPECTED_NEW_ROW_24 = {
    "q": 16777216, "degree": 24, "n_frobenius_classes": 3,
    "n_iso_classes_lower": 3, "n_iso_classes_upper": 19,
    "iso_classes_exact": False, "n_27_line_orbits": 30,
    "t_values": [-2, 2, 7],
    "min_points": 281474943156225, "max_points": 281475094151169,
    "invariants_complete": None, "aut": None,
    "partition_sizes": {"2": 1, "30": 1, "4": 1},
}

EXPECTED_STMT_23 = (
    "18 <= N_F8388608 <= 36 (F8388608-Frobenius classes; trivial upper "
    "bound \u2014 F8388608 has only F2 as subfield of our fields)"
)
EXPECTED_STMT_24 = (
    "3 <= N_F16777216 <= 19 (F16777216-Frobenius classes; F4096 closure = "
    "F16/F64 closure)"
)

INPUT_FILES = [
    "f8388608_base_change_geometry.json",
    "f16777216_base_change_geometry.json",
    "tower_summary.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f128_base_change_geometry.json",
    "f4096_base_change_geometry.json",
    "f16_isomorphism_classes_final.json",
    "f64_base_change_geometry.json",
    "q2_geometric_fingerprints.json",
    "f4_base_change_geometry.json",
] + ["f%d_base_change_geometry.json" % q for q in QS if q >= 8]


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
        failures.append({"check": name,
                         "detail": detail if isinstance(detail, str)
                         else str(detail)[:3000]})


def cycle_type(perm):
    seen = [False] * len(perm)
    out = []
    for i in range(len(perm)):
        if not seen[i]:
            j = i
            n = 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                n += 1
            out.append(n)
    return tuple(sorted(out, reverse=True))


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
    return sorted(sorted(int(x) for x in g) for g in groups if g)


def union_closure(groups, reps):
    idx = {r: i for i, r in enumerate(reps)}
    parent = list(range(len(reps)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for g in groups:
        g = list(g)
        for x in g[1:]:
            ra, rb = find(idx[g[0]]), find(idx[x])
            if ra != rb:
                parent[ra] = rb
    by = defaultdict(list)
    for r in reps:
        by[find(idx[r])].append(r)
    return sorted([sorted(v) for v in by.values()],
                  key=lambda v: (-len(v), v))


def groups_partition(groups, reps):
    flat = [x for g in groups for x in g]
    return sorted(flat) == sorted(reps) and len(flat) == len(set(flat))


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def main():
    t_start = time.time()
    checks, failures, info = {}, [], {}

    inputs = {name: load_json(name) for name in INPUT_FILES}
    geo23 = inputs["f8388608_base_change_geometry.json"]
    geo24 = inputs["f16777216_base_change_geometry.json"]
    tower = inputs["tower_summary.json"]
    f2 = inputs["f2_isomorphism_classes.json"]
    fs = inputs["field_spectrum.json"]
    cpm = inputs["class_power_map.json"]
    f128 = inputs["f128_base_change_geometry.json"]
    f4096 = inputs["f4096_base_change_geometry.json"]
    f16iso = inputs["f16_isomorphism_classes_final.json"]
    f64geo = inputs["f64_base_change_geometry.json"]
    q2geom = inputs["q2_geometric_fingerprints.json"]
    f4geo = inputs["f4_base_change_geometry.json"]

    info["inputs_sha256"] = {name: sha256_file(name) for name in INPUT_FILES}
    info["q_values"] = {"q23": Q23, "q24": Q24,
                        "23_is_prime": is_prime(23),
                        "q23_squared_plus_1": BASE23,
                        "q24_squared_plus_1": BASE24}

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc)
    power = cpm["power"]

    # -------------------------------------------------- field_spectrum audit
    check(checks, failures, "field_spectrum_has_25_classes",
          len(labels) == 25 and len(fs["per_class"]) == 25, labels)
    ct_issues = []
    for c in labels:
        ct = tuple(sorted(pc[c]["cycle_type_27"], reverse=True))
        if sum(ct) != 27 or perm_order(ct) != pc[c]["order"]:
            ct_issues.append(c)
    check(checks, failures,
          "all_25_cycle_types_sum_27_and_order_equals_lcm", not ct_issues,
          ct_issues)
    orders = sorted(set(pc[c]["order"] for c in labels))
    check(checks, failures, "class_orders_are_1_2_3_4_5_6_8_9_10_12",
          orders == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12], orders)
    key_to_label = {}
    for c in labels:
        key = (pc[c]["order"],
               tuple(sorted(pc[c]["cycle_type_27"], reverse=True)),
               pc[c]["trace"])
        key_to_label.setdefault(key, c)
    check(checks, failures,
          "order_cycle_type_trace_key_is_unique_for_25_classes",
          len(key_to_label) == 25, len(key_to_label))
    all_ct_lengths = sorted({x for c in labels
                             for x in pc[c]["cycle_type_27"]})
    check(checks, failures,
          "class_cycle_lengths_are_1_2_3_4_5_6_8_9_10_12_no_21_to_24",
          all_ct_lengths == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
          and not ({21, 22, 23, 24} & set(all_ct_lengths))
          and all(pc[c]["order"] % 23 != 0 for c in labels)
          and all(pc[c]["order"] != 24 for c in labels),
          all_ct_lengths)

    # --------------------------------------- independent W(E6) computation
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    check(checks, failures, "group_order_51840_distinct",
          len(group) == 51840 and len(set(group)) == 51840, len(group))
    check(checks, failures, "identity_trace_7", oracle.trace(ident) == 7,
          oracle.trace(ident))
    check(checks, failures,
          "group_order_not_divisible_by_23_but_divisible_by_24",
          51840 % 23 != 0 and 51840 % 24 == 0)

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
    POWERS = list(range(1, 25))
    pow_cls = {k: defaultdict(set) for k in POWERS}
    pow_tr = {k: defaultdict(set) for k in POWERS}
    pow_ct = {k: defaultdict(set) for k in POWERS}
    literal_cycle_lengths = {k: set() for k in POWERS}
    literal_traces = {k: set() for k in POWERS}
    alt_bad = Counter()
    unmatched_powers = 0

    for p in group:
        # naive repeated composition: hs[k] = p^k for k = 1..24
        hs = {1: p}
        cur = p
        for k in range(2, 25):
            cur = e6.compose(cur, p)
            hs[k] = cur

        # inverse permutation, independently from the cycle structure
        inv = [0] * 27
        for i, x in enumerate(p):
            inv[x] = i
        pinv = tuple(inv)
        if e6.compose(p, pinv) != ident or e6.compose(pinv, p) != ident:
            alt_bad["inverse_identity"] += 1

        # independent addition chains / alternative products for g^23
        if e6.compose(hs[16], hs[7]) != hs[23]:
            alt_bad["g23_as_g16_g7"] += 1
        if e6.compose(hs[12], hs[11]) != hs[23]:
            alt_bad["g23_as_g12_g11"] += 1
        if e6.compose(hs[20], hs[3]) != hs[23]:
            alt_bad["g23_as_g20_g3"] += 1
        if e6.compose(hs[8], e6.compose(hs[8], hs[7])) != hs[23]:
            alt_bad["g23_as_g8_g8_g7"] += 1
        if e6.compose(hs[24], pinv) != hs[23]:
            alt_bad["g23_as_g24_times_ginv"] += 1
        if e6.compose(hs[11], e6.compose(hs[11], p)) != hs[23]:
            alt_bad["g23_as_g11_sq_g"] += 1

        # independent addition chains / alternative products for g^24
        if e6.compose(hs[12], hs[12]) != hs[24]:
            alt_bad["g24_as_g12_sq"] += 1
        if e6.compose(hs[16], hs[8]) != hs[24]:
            alt_bad["g24_as_g16_g8"] += 1
        if e6.compose(hs[23], p) != hs[24]:
            alt_bad["g24_as_g23_g"] += 1
        p3 = hs[3]
        p3sq = e6.compose(p3, p3)
        p3four = e6.compose(p3sq, p3sq)
        if e6.compose(p3four, p3four) != hs[24]:
            alt_bad["g24_as_g3_eighth"] += 1
        if e6.compose(hs[6], e6.compose(hs[6], hs[12])) != hs[24]:
            alt_bad["g24_as_g6_g6_g12"] += 1

        # small products used by the class-map formulas
        if e6.compose(hs[2], hs[2]) != hs[4]:
            alt_bad["g4_as_g2_sq"] += 1
        if e6.compose(hs[3], hs[3]) != hs[6]:
            alt_bad["g6_as_g3_sq"] += 1
        if e6.compose(hs[4], hs[3]) != hs[7]:
            alt_bad["g7_as_g4_g3"] += 1
        if e6.compose(hs[5], hs[6]) != hs[11]:
            alt_bad["g11_as_g5_g6"] += 1
        if e6.compose(hs[6], hs[6]) != hs[12]:
            alt_bad["g12_as_g6_sq"] += 1

        lab = elem_label[p]
        for k in POWERS:
            h = hs[k]
            ct = cycle_type(h)
            tr = oracle.trace(h)
            literal_cycle_lengths[k].update(ct)
            literal_traces[k].add(tr)
            labk = key_to_label.get((perm_order(ct), ct, tr))
            if labk is None:
                unmatched_powers += 1
            else:
                pow_cls[k][lab].add(labk)
            pow_tr[k][lab].add(tr)
            pow_ct[k][lab].add(ct)

    check(checks, failures,
          "g23_computed_six_ways_agree_all_51840 "
          "(g16*g7, g12*g11, g20*g3, g8*g8*g7, g24*g^-1, g11^2*g)",
          all(alt_bad[k] == 0 for k in (
              "g23_as_g16_g7", "g23_as_g12_g11", "g23_as_g20_g3",
              "g23_as_g8_g8_g7", "g23_as_g24_times_ginv",
              "g23_as_g11_sq_g", "inverse_identity")), dict(alt_bad))
    check(checks, failures,
          "g24_computed_five_ways_agree_all_51840 "
          "(g12^2, g16*g8, g23*g, g3^8, g6*g6*g12)",
          all(alt_bad[k] == 0 for k in (
              "g24_as_g12_sq", "g24_as_g16_g8", "g24_as_g23_g",
              "g24_as_g3_eighth", "g24_as_g6_g6_g12")), dict(alt_bad))
    check(checks, failures,
          "g4_g6_g7_g11_g12_computed_alternatively_agree_all_51840",
          all(alt_bad[k] == 0 for k in (
              "g4_as_g2_sq", "g6_as_g3_sq", "g7_as_g4_g3",
              "g11_as_g5_g6", "g12_as_g6_sq")), dict(alt_bad))
    check(checks, failures, "all_power_classes_identified",
          unmatched_powers == 0, unmatched_powers)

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

    check(checks, failures,
          "stored_class_power_map_1_to_6_equals_literal_group_powers",
          all(power[str(k)][c] == direct[k][c]
              for k in range(1, 7) for c in labels),
          {str(k): {c: [power[str(k)][c], direct[k][c]] for c in labels
                    if power[str(k)][c] != direct[k][c]}
           for k in range(1, 7)
           if any(power[str(k)][c] != direct[k][c] for c in labels)})
    check(checks, failures, "power1_is_identity_map_all25",
          all(power["1"][c] == c for c in labels))

    # ------------------------------------------ F8388608 class-map claims
    rem23 = {c: 23 % pc[c]["order"] for c in labels}
    check(checks, failures,
          "23_mod_order_values_0_1_2_3_5_7_11_for_all_25",
          sorted(set(rem23.values())) == [0, 1, 2, 3, 5, 7, 11],
          sorted(set(rem23.values())))
    cls23_formula = {}
    for c in labels:
        k = rem23[c]
        if k == 0:
            cls23_formula[c] = "C1"
        elif k in (7, 11):
            cls23_formula[c] = c
        else:
            cls23_formula[c] = power[str(k)][c]
    check(checks, failures,
          "literal_g23_class_equals_order_power_formula_all_25",
          all(direct[23][c] == cls23_formula[c] for c in labels),
          {c: [direct[23][c], cls23_formula[c]] for c in labels
           if direct[23][c] != cls23_formula[c]})
    check(checks, failures,
          "literal_g23_class_equals_original_class_identity_map_all_25",
          all(direct[23][c] == c for c in labels),
          {c: [c, direct[23][c]] for c in labels
           if direct[23][c] != c})
    check(checks, failures,
          "g23_is_identity_class_iff_order_divides_23_all25",
          all((direct[23][c] == "C1") == (23 % pc[c]["order"] == 0)
              for c in labels))
    check(checks, failures,
          "trace_g23_equals_field_spectrum_trace_of_original_class_all_25",
          all(trace_k[23][c] == pc[c]["trace"] for c in labels),
          {c: [trace_k[23][c], pc[c]["trace"]] for c in labels
           if trace_k[23][c] != pc[c]["trace"]})
    check(checks, failures,
          "cycle_type_g23_equals_field_spectrum_cycle_type_of_original_all_25",
          all(ctype_k[23][c] == tuple(sorted(
              pc[c]["cycle_type_27"], reverse=True))
              for c in labels))
    check(checks, failures,
          "g7_class_equals_g_class_on_classes_with_23_mod_order_7",
          sorted(c for c in labels if rem23[c] == 7) == ["C20"]
          and all(direct[7][c] == c for c in labels if rem23[c] == 7))
    check(checks, failures,
          "g11_class_equals_g_class_on_classes_with_23_mod_order_11",
          sorted(c for c in labels if rem23[c] == 11) == ["C13", "C24"]
          and all(direct[11][c] == c for c in labels if rem23[c] == 11))
    check(checks, failures,
          "literal_g23_has_no_23_cycle_and_cycle_lengths_equal_all_class_lengths",
          23 not in literal_cycle_lengths[23]
          and sorted(literal_cycle_lengths[23]) == all_ct_lengths,
          sorted(literal_cycle_lengths[23]))

    # ------------------------------------------ F16777216 class-map claims
    rem24 = {c: 24 % pc[c]["order"] for c in labels}
    check(checks, failures, "24_mod_order_values_0_4_6_for_all_25",
          sorted(set(rem24.values())) == [0, 4, 6],
          sorted(set(rem24.values())))
    cls24_formula = {}
    for c in labels:
        k = rem24[c]
        if k == 0:
            cls24_formula[c] = "C1"
        else:
            cls24_formula[c] = power[str(k)][c]
    check(checks, failures,
          "literal_g24_class_equals_order_power_formula_all_25",
          all(direct[24][c] == cls24_formula[c] for c in labels),
          {c: [direct[24][c], cls24_formula[c]] for c in labels
           if direct[24][c] != cls24_formula[c]})
    check(checks, failures,
          "g24_is_identity_class_iff_order_divides_24_all25",
          all((direct[24][c] == "C1") == (24 % pc[c]["order"] == 0)
              for c in labels),
          {c: [direct[24][c], pc[c]["order"]] for c in labels
           if (direct[24][c] == "C1") != (24 % pc[c]["order"] == 0)})
    check(checks, failures,
          "literal_g4_class_equals_power4_all25 "
          "and_literal_g6_class_equals_power6_all25",
          all(direct[4][c] == power["4"][c]
              and direct[6][c] == power["6"][c] for c in labels),
          {c: [direct[4][c], power["4"][c], direct[6][c], power["6"][c]]
           for c in labels if direct[4][c] != power["4"][c]
           or direct[6][c] != power["6"][c]})
    expected_map24 = {c: "C1" for c in labels}
    expected_map24.update({"C14": "C11", "C15": "C15", "C25": "C15"})
    check(checks, failures,
          "literal_g24_class_map_equals_expected_three_class_map_all25",
          direct[24] == expected_map24,
          {c: [direct[24][c], expected_map24[c]] for c in labels
           if direct[24][c] != expected_map24[c]})
    check(checks, failures,
          "trace_g24_equals_field_spectrum_trace_of_target_class_all_25",
          all(trace_k[24][c] == pc[direct[24][c]]["trace"]
              for c in labels),
          {c: [trace_k[24][c], pc[direct[24][c]]["trace"]]
           for c in labels
           if trace_k[24][c] != pc[direct[24][c]]["trace"]})
    check(checks, failures,
          "cycle_type_g24_equals_field_spectrum_cycle_type_of_target_all_25",
          all(ctype_k[24][c] == tuple(sorted(
              pc[direct[24][c]]["cycle_type_27"], reverse=True))
              for c in labels))
    check(checks, failures,
          "literal_g24_has_no_24_cycle_and_only_lengths_1_3_5",
          24 not in literal_cycle_lengths[24]
          and sorted(literal_cycle_lengths[24]) == [1, 3, 5],
          sorted(literal_cycle_lengths[24]))

    info["frobenius"] = {
        "exponents": [23, 24],
        "class_orders": {c: pc[c]["order"] for c in labels},
        "remainder_23_mod_order": rem23,
        "remainder_23_values": sorted(set(rem23.values())),
        "remainder_24_mod_order": rem24,
        "remainder_24_values": sorted(set(rem24.values())),
        "class_map_g23": direct[23],
        "class_map_g24": direct[24],
        "class_map_g4": direct[4],
        "class_map_g6": direct[6],
        "class_map_g7": direct[7],
        "class_map_g11": direct[11],
        "trace_g23_by_class": trace_k[23],
        "trace_g24_by_class": trace_k[24],
        "cycle_type_g23_by_class": {c: list(ctype_k[23][c])
                                    for c in labels},
        "cycle_type_g24_by_class": {c: list(ctype_k[24][c])
                                    for c in labels},
        "literal_power_agreement": dict(alt_bad),
        "literal_cycle_lengths_g23": sorted(literal_cycle_lengths[23]),
        "literal_cycle_lengths_g24": sorted(literal_cycle_lengths[24]),
        "g23_identity_map_all25": all(direct[23][c] == c for c in labels),
        "g24_target_counts_over_25_classes": dict(Counter(
            direct[24][c] for c in labels)),
    }

    # --------------------------------------------------------- F2 orbits
    orbits = f2["orbits"]
    reps = sorted(int(o["rep"]) for o in orbits)
    cls_f2 = {int(o["rep"]): o["class"] for o in orbits}
    coeffs = {int(o["rep"]): o["rep_coefficients"] for o in orbits}
    check(checks, failures, "36_f2_orbits_distinct_with_valid_classes",
          len(reps) == 36 and len(set(reps)) == 36
          and all(cls_f2[r] in pc for r in reps)
          and len(set(cls_f2.values())) == 18
          and "C1" not in set(cls_f2.values()),
          {"n_reps": len(reps), "n_classes": len(set(cls_f2.values()))})

    # ------------------------------------------------- subfield arithmetic
    crit23 = {d: ((2 ** 23 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 23)}
    div23 = [d for d in range(1, 24) if 23 % d == 0]
    contained23 = [d for d in range(1, 23) if crit23[d]]
    check(checks, failures,
          "f8388608_degree23_prime_only_subfield_F2",
          is_prime(23) and div23 == [1, 23]
          and contained23 == [1] and crit23[1]
          and not any(crit23[d] for d in range(2, 23))
          and [d for d in range(1, 25) if 23 % d == 0] == [1, 23],
          {"divisors": div23, "contained": contained23})
    crit24 = {d: ((2 ** 24 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 25)}
    div24 = [d for d in range(1, 25) if 24 % d == 0]
    contained24 = [d for d in range(1, 25) if crit24[d]]
    check(checks, failures,
          "f16777216_degree24_contains_F4_F8_F16_F64_F256_F4096",
          div24 == [1, 2, 3, 4, 6, 8, 12, 24]
          and contained24 == [1, 2, 3, 4, 6, 8, 12, 24]
          and all(crit24[d] == (24 % d == 0) for d in range(1, 25))
          and all(24 % d == 0 for d in (2, 3, 4, 6, 8, 12))
          and all(24 % d != 0 for d in (5, 7, 9, 10, 11, 14, 16, 18)),
          {"divisors": div24, "contained": contained24})
    info["subfields"] = {
        "F8388608": {"degree": 23, "divisors": div23,
                     "contained_degrees": contained23,
                     "contains_F128": 23 % 7 == 0,
                     "contains_F4096": 23 % 12 == 0},
        "F16777216": {"degree": 24, "divisors": div24,
                      "contained_degrees": contained24,
                      "contains_F4_F8_F16_F64_F256_F4096": True,
                      "contains_F32": 24 % 5 == 0,
                      "contains_F128": 24 % 7 == 0},
    }

    # ========================================================== F8388608
    pred23 = {}
    bad_line23 = []
    for rep in reps:
        cl = cls_f2[rep]
        c23 = direct[23][cl]
        t23 = trace_k[23][cl]
        ct = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct)
        nl23 = cc.get(1, 0) + 23 * cc.get(23, 0)
        lit23 = ctype_k[23][cl].count(1)
        cls_c1 = pc[c23]["cycle_type_27"].count(1)
        if not (nl23 == lit23 == cls_c1):
            bad_line23.append({"rep": rep, "formula": nl23,
                               "literal_fixed": lit23,
                               "class_c1": cls_c1})
        pred23[rep] = {
            "rep": rep, "class_f2": cl, "class_f8388608": c23,
            "t23": t23, "n_points_f8388608": BASE23 + Q23 * t23,
            "n_lines_f8388608": nl23,
        }
    check(checks, failures,
          "f8388608_line_formula_c1_plus_23c23_equals_literal_fixed_all36",
          not bad_line23, bad_line23[:10])
    check(checks, failures,
          "f8388608_no_27_line_orbit_and_no_class_has_23_cycle",
          all(pred23[r]["n_lines_f8388608"] != 27 for r in reps)
          and all(23 not in pc[c]["cycle_type_27"] for c in labels)
          and all(pc[c]["order"] % 23 != 0 for c in labels))

    by_rep23 = defaultdict(list)
    for row in geo23["rows"]:
        by_rep23[row.get("rep")].append(row)
    check(checks, failures, "f8388608_rows_36_unique_reps_equal_f2_reps",
          len(geo23["rows"]) == 36 and len(by_rep23) == 36
          and sorted(by_rep23) == reps)
    mism23 = [
        {"rep": rep, "claimed": by_rep23.get(rep), "ours": pred23[rep]}
        for rep in reps
        if len(by_rep23.get(rep, [])) != 1
        or by_rep23[rep][0] != pred23[rep]
    ]
    check(checks, failures,
          "f8388608_all_36_rows_exactly_match_recomputed_fields",
          not mism23, mism23[:8])

    part23 = partition_of(
        {r: pred23[r]["class_f8388608"] for r in reps})
    sizes23 = {c: len(v) for c, v in part23.items()}
    claimed23 = geo23["f8388608_frobenius_classes"]
    claimed_part23 = {c: sorted(int(x) for x in v)
                      for c, v in claimed23["class_to_reps"].items()}
    check(checks, failures, "f8388608_frobenius_partition_matches_claim",
          part23 == claimed_part23
          and sizes23 == {k: int(v) for k, v in claimed23["sizes"].items()}
          and claimed23["n"] == len(part23),
          {"ours_sizes": sizes23, "claimed_sizes": claimed23["sizes"]})
    check(checks, failures,
          "f8388608_eighteen_frobenius_classes_with_expected_sizes",
          len(part23) == 18 and sizes23 == EXPECTED_SIZES_23, sizes23)

    point_hist23 = dict(Counter(pred23[r]["n_points_f8388608"]
                                for r in reps))
    line_hist23 = dict(Counter(pred23[r]["n_lines_f8388608"]
                               for r in reps))
    claimed_ph23 = {int(k): int(v)
                    for k, v in geo23["point_count_histogram"].items()}
    claimed_lh23 = {int(k): int(v)
                    for k, v in geo23["line_count_histogram"].items()}
    check(checks, failures,
          "f8388608_point_histogram_matches_claim_and_expected",
          point_hist23 == claimed_ph23 == EXPECTED_POINT_HIST_23,
          {"ours": point_hist23})
    check(checks, failures,
          "f8388608_line_histogram_matches_claim_and_expected",
          line_hist23 == claimed_lh23 == EXPECTED_LINE_HIST_23,
          {"ours": line_hist23})
    t23_values = sorted(set(pred23[r]["t23"] for r in reps))
    orbits27_23 = sorted(r for r in reps
                         if pred23[r]["n_lines_f8388608"] == 27)
    check(checks, failures, "f8388608_t23_values_expected",
          t23_values == EXPECTED_T23, t23_values)
    check(checks, failures,
          "f8388608_no_27_line_orbit_list_matches_claim_and_C1_reps",
          orbits27_23 == EXPECTED_ORBITS_27_23
          == [int(x) for x in geo23["summary"]
              ["orbits_with_27_f8388608_lines"]]
          == sorted(r for r in reps
                    if pred23[r]["class_f8388608"] == "C1"),
          orbits27_23)
    check(checks, failures,
          "f8388608_min_max_points_formula_and_rows",
          min(pred23[r]["n_points_f8388608"] for r in reps)
          == Q23 * Q23 + 1 + Q23 * min(t23_values) == 70368727400449
          and max(pred23[r]["n_points_f8388608"] for r in reps)
          == Q23 * Q23 + 1 + Q23 * max(t23_values) == 70368786120705)

    # ---- F128 partition equality (class-map fact, NOT a subfield)
    f128_claimed = f128["f128_frobenius_classes"]
    f128_part = {c: sorted(int(x) for x in v)
                 for c, v in f128_claimed["class_to_reps"].items()}
    f128_rows = {int(r["rep"]): r for r in f128["rows"]}
    f128_map = {r: f128_rows[r]["class_f128"] for r in reps}
    f128_part_literal = partition_of(
        {r: direct[7][cls_f2[r]] for r in reps})
    check(checks, failures,
          "f128_stored_frobenius_partition_equals_literal_g7_partition",
          f128_part == f128_part_literal
          and all(f128_map[r] == direct[7][cls_f2[r]] for r in reps)
          and f128_claimed["n"] == 18,
          {"stored_n": f128_claimed["n"]})
    check(checks, failures,
          "f8388608_partition_equals_f128_partition",
          part23 == f128_part and f128_claimed["n"] == len(part23)
          and part23 == f128_part_literal
          and geo23["partition_equals_f128"] is True
          and geo23["checks"]["partition_equals_f128"] is True,
          {"equal": part23 == f128_part, "f128_n": f128_claimed["n"]})
    check(checks, failures,
          "f8388608_per_rep_class_map_and_t23_equal_f128_class_map_and_t7",
          all(pred23[r]["class_f8388608"] == f128_map[r]
              and pred23[r]["t23"] == f128_rows[r]["t7"] for r in reps),
          {"class_differences": [
              r for r in reps if pred23[r]["class_f8388608"] != f128_map[r]],
           "t_differences": [
               r for r in reps if pred23[r]["t23"] != f128_rows[r]["t7"]]})
    f2_part = partition_of({r: cls_f2[r] for r in reps})
    check(checks, failures,
          "f8388608_partition_equals_f2_class_partition_and_map",
          part23 == f2_part
          and all(pred23[r]["class_f8388608"] == cls_f2[r] for r in reps),
          {"equal": part23 == f2_part})
    check(checks, failures,
          "f8388608_partition_equality_with_f128_is_not_subfield_persistence",
          23 % 7 != 0 and 7 not in [d for d in range(1, 24) if 23 % d == 0]
          and all(23 % d != 0 for d in (2, 3, 4, 6, 8, 12)),
          "F128 is not a subfield of F8388608 (7 does not divide 23)")

    expected_summary23 = {
        "t23_values": t23_values,
        "min_points": min(pred23[r]["n_points_f8388608"] for r in reps),
        "max_points": max(pred23[r]["n_points_f8388608"] for r in reps),
        "n_orbits_with_27_f8388608_lines": len(orbits27_23),
        "orbits_with_27_f8388608_lines": orbits27_23,
        "lower_bound_f8388608_classes": len(part23),
        "upper_bound_f8388608_classes": 36,
    }
    check(checks, failures,
          "f8388608_summary_block_exactly_equals_recomputation",
          geo23["summary"] == expected_summary23
          and geo23["summary"]["n_orbits_with_27_f8388608_lines"] == 0,
          {"claimed": geo23["summary"], "ours": expected_summary23})
    b23 = geo23["bounds_f8388608_classes"]
    check(checks, failures,
          "f8388608_bounds_18_le_N_le_36_match_recomputed_lower_upper",
          b23 == {"lower": len(part23), "upper": 36,
                  "statement": EXPECTED_STMT_23}
          and b23["lower"] == 18 and b23["upper"] == 36
          and b23["lower"] <= b23["upper"] <= len(reps)
          and geo23["summary"]["lower_bound_f8388608_classes"] == b23["lower"]
          and geo23["summary"]["upper_bound_f8388608_classes"] == b23["upper"],
          {"lower": len(part23), "claimed": b23})
    check(checks, failures, "f8388608_claim_checks_block_all_true",
          geo23["checks"] == {
              "all_36_rows": True,
              "eighteen_f8388608_frobenius_classes": True,
              "g23_identity_map": True,
              "partition_equals_f128": True}
          and geo23["g23_class_identity_map"] is True
          and geo23["partition_equals_f128"] is True
          and geo23["q_from"] == 2 and geo23["q_to"] == Q23
          and geo23["n_f2_orbits"] == 36,
          geo23["checks"])

    info["f8388608"] = {
        "q": Q23, "degree_over_F2": 23, "q_squared_plus_1": BASE23,
        "n_classes": len(part23), "sizes": sizes23, "partition": part23,
        "point_histogram": {str(k): v for k, v in sorted(point_hist23.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist23.items())},
        "t23_values": t23_values,
        "orbits_with_27_lines": orbits27_23,
        "rows_checked": len(pred23),
        "all_rows_match_claim": not mism23,
        "partition_equals_f128": part23 == f128_part,
        "partition_equals_f2_class_partition": part23 == f2_part,
        "per_rep_class_map_equals_f128": all(
            pred23[r]["class_f8388608"] == f128_map[r] for r in reps),
        "g23_identity_class_map": all(direct[23][c] == c for c in labels),
        "recomputed_rows": [pred23[r] for r in reps],
        "bounds": {"lower": len(part23), "upper": 36, "claimed": b23},
        "closure": None,
    }

    # ========================================================== F16777216
    pred24 = {}
    bad_line24 = []
    for rep in reps:
        cl = cls_f2[rep]
        c24 = direct[24][cl]
        t24 = trace_k[24][cl]
        ct = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct)
        nl24 = sum(d * cc.get(d, 0) for d in (1, 2, 3, 4, 6, 8, 12, 24))
        lit24 = ctype_k[24][cl].count(1)
        cls_c1 = pc[c24]["cycle_type_27"].count(1)
        if not (nl24 == lit24 == cls_c1):
            bad_line24.append({"rep": rep, "formula": nl24,
                               "literal_fixed": lit24,
                               "class_c1": cls_c1})
        pred24[rep] = {
            "rep": rep, "class_f2": cl, "class_f16777216": c24,
            "t24": t24, "n_points_f16777216": BASE24 + Q24 * t24,
            "n_lines_f16777216": nl24,
        }
    check(checks, failures,
          "f16777216_line_formula_c1_2c2_3c3_4c4_6c6_8c8_12c12_24c24_"
          "equals_literal_fixed_all36",
          not bad_line24, bad_line24[:10])
    check(checks, failures,
          "f16777216_no_24_cycle_in_any_class_and_no_order_24",
          all(24 not in pc[c]["cycle_type_27"] for c in labels)
          and all(pc[c]["order"] != 24 for c in labels))

    by_rep24 = defaultdict(list)
    for row in geo24["rows"]:
        by_rep24[row.get("rep")].append(row)
    check(checks, failures, "f16777216_rows_36_unique_reps_equal_f2_reps",
          len(geo24["rows"]) == 36 and len(by_rep24) == 36
          and sorted(by_rep24) == reps)
    mism24 = [
        {"rep": rep, "claimed": by_rep24.get(rep), "ours": pred24[rep]}
        for rep in reps
        if len(by_rep24.get(rep, [])) != 1
        or by_rep24[rep][0] != pred24[rep]
    ]
    check(checks, failures,
          "f16777216_all_36_rows_exactly_match_recomputed_fields",
          not mism24, mism24[:8])

    part24 = partition_of(
        {r: pred24[r]["class_f16777216"] for r in reps})
    sizes24 = {c: len(v) for c, v in part24.items()}
    claimed24 = geo24["f16777216_frobenius_classes"]
    claimed_part24 = {c: sorted(int(x) for x in v)
                      for c, v in claimed24["class_to_reps"].items()}
    check(checks, failures, "f16777216_frobenius_partition_matches_claim",
          part24 == claimed_part24
          and sizes24 == {k: int(v) for k, v in claimed24["sizes"].items()}
          and claimed24["n"] == len(part24),
          {"ours_sizes": sizes24, "claimed_sizes": claimed24["sizes"]})
    check(checks, failures,
          "f16777216_three_frobenius_classes_C1_30_C11_2_C15_4",
          len(part24) == 3 and sizes24 == EXPECTED_SIZES_24, sizes24)

    point_hist24 = dict(Counter(pred24[r]["n_points_f16777216"]
                                for r in reps))
    line_hist24 = dict(Counter(pred24[r]["n_lines_f16777216"]
                               for r in reps))
    claimed_ph24 = {int(k): int(v)
                    for k, v in geo24["point_count_histogram"].items()}
    claimed_lh24 = {int(k): int(v)
                    for k, v in geo24["line_count_histogram"].items()}
    check(checks, failures,
          "f16777216_point_histogram_matches_claim_and_expected",
          point_hist24 == claimed_ph24 == EXPECTED_POINT_HIST_24,
          {"ours": point_hist24})
    check(checks, failures,
          "f16777216_line_histogram_matches_claim_and_expected",
          line_hist24 == claimed_lh24 == EXPECTED_LINE_HIST_24,
          {"ours": line_hist24})
    t24_values = sorted(set(pred24[r]["t24"] for r in reps))
    orbits27_24 = sorted(r for r in reps
                         if pred24[r]["n_lines_f16777216"] == 27)
    check(checks, failures, "f16777216_t24_values_expected",
          t24_values == EXPECTED_T24, t24_values)
    check(checks, failures,
          "f16777216_27_line_orbit_list_matches_claim_and_equals_C1_reps",
          orbits27_24 == EXPECTED_ORBITS_27_24
          == [int(x) for x in geo24["summary"]
              ["orbits_with_27_f16777216_lines"]]
          == sorted(r for r in reps
                    if pred24[r]["class_f16777216"] == "C1"),
          len(orbits27_24))
    check(checks, failures,
          "f16777216_min_max_points_formula_and_rows",
          min(pred24[r]["n_points_f16777216"] for r in reps)
          == Q24 * Q24 + 1 + Q24 * min(t24_values) == 281474943156225
          and max(pred24[r]["n_points_f16777216"] for r in reps)
          == Q24 * Q24 + 1 + Q24 * max(t24_values) == 281475094151169)

    # ---- F4096 / F16 / F64 closure recomputation
    f4096_claimed = f4096["f4096_frobenius_classes"]
    f4096_part = {c: sorted(int(x) for x in v)
                  for c, v in f4096_claimed["class_to_reps"].items()}
    f4096_rows = {int(r["rep"]): r for r in f4096["rows"]}
    f4096_map = {r: f4096_rows[r]["class_f4096"] for r in reps}
    f4096_part_literal = partition_of(
        {r: direct[12][cls_f2[r]] for r in reps})
    check(checks, failures,
          "f4096_stored_frobenius_partition_equals_literal_g12_partition",
          f4096_part == f4096_part_literal
          and all(f4096_map[r] == direct[12][cls_f2[r]] for r in reps)
          and f4096_claimed["n"] == 4,
          {"stored_n": f4096_claimed["n"]})
    check(checks, failures,
          "f16777216_partition_refines_f4096_partition_not_equal",
          all(len({pred24[r]["class_f16777216"] for r in v}) == 1
              for v in f4096_part.values())
          and part24 != f4096_part
          and set(part24) == {"C1", "C11", "C15"},
          {"f4096_sizes": {c: len(v) for c, v in f4096_part.items()},
           "f16777216_sizes": sizes24})

    f16_groups = normalize_groups(f16iso["isomorphism_classes"])
    f64_components = normalize_groups(
        f64geo["isomorphism_closure"]["components"])
    check(checks, failures,
          "f16_isomorphism_groups_22_partition_36_reps",
          len(f16_groups) == 22
          and f16iso["n_f16_isomorphism_classes"] == 22
          and groups_partition(f16_groups, reps),
          {"n_groups": len(f16_groups)})
    check(checks, failures,
          "f64_isomorphism_components_21_partition_36_reps",
          len(f64_components) == 21
          and f64geo["isomorphism_closure"]["n_components"] == 21
          and groups_partition(f64_components, reps),
          {"n_components": len(f64_components)})
    check(checks, failures,
          "f16_groups_and_f64_components_inside_one_f16777216_frob_class",
          all(len({pred24[x]["class_f16777216"] for x in g}) == 1
              for g in f16_groups + f64_components),
          [g for g in f16_groups + f64_components
           if len({pred24[x]["class_f16777216"] for x in g}) != 1][:5])

    closure24 = union_closure(f16_groups + f64_components, reps)
    claimed_closure24 = normalize_groups(
        geo24["isomorphism_closure"]["components"])
    claimed_closure4096 = normalize_groups(
        f4096["isomorphism_closure"]["components"])
    check(checks, failures,
          "f16777216_f16_f64_closure_19_equals_claimed_components",
          len(closure24) == 19
          and sorted(closure24) == sorted(claimed_closure24)
          and sorted(closure24) == sorted(claimed_closure4096)
          and geo24["isomorphism_closure"]["n_components"] == 19
          and f4096["isomorphism_closure"]["n_components"] == 19,
          {"ours_n": len(closure24),
           "claimed_n": geo24["isomorphism_closure"]["n_components"],
           "exact_list_equal": sorted(closure24) == sorted(claimed_closure24)})
    check(checks, failures,
          "f16777216_closure_component_sizes_8_7_2_2_2_2_and_13_singletons",
          [len(g) for g in closure24] == EXPECTED_CLOSURE_SIZES_24,
          [len(g) for g in closure24])
    check(checks, failures,
          "f16777216_closure_components_form_partition_of_36_reps",
          groups_partition(closure24, reps))
    inside24 = [list(g) for g in closure24
                if len({pred24[r]["class_f16777216"] for r in g}) != 1]
    check(checks, failures,
          "every_f16777216_closure_component_inside_one_frob_class",
          not inside24
          and geo24["isomorphism_closure"][
              "each_component_inside_one_f16777216_frobenius_class"] is True,
          inside24[:5])
    comps_by_class24 = defaultdict(list)
    for grp in closure24:
        comps_by_class24[pred24[grp[0]]["class_f16777216"]].append(grp)
    union_ok24 = (set(comps_by_class24) == set(part24)
                  and all(sorted(x for grp in comps_by_class24[c]
                                 for x in grp) == part24[c]
                          for c in part24))
    check(checks, failures,
          "each_f16777216_frob_class_is_union_of_closure_components",
          union_ok24)
    ncomp24 = {c: len(v) for c, v in sorted(
        comps_by_class24.items(), key=lambda kv: int(kv[0][1:]))}
    check(checks, failures,
          "closure_components_per_frob_class_C1_13_C11_2_C15_4",
          ncomp24 == {"C1": 13, "C11": 2, "C15": 4}, ncomp24)

    expected_summary24 = {
        "t24_values": t24_values,
        "min_points": min(pred24[r]["n_points_f16777216"] for r in reps),
        "max_points": max(pred24[r]["n_points_f16777216"] for r in reps),
        "n_orbits_with_27_f16777216_lines": len(orbits27_24),
        "orbits_with_27_f16777216_lines": orbits27_24,
        "lower_bound_f16777216_classes": len(part24),
        "upper_bound_f16777216_classes": len(closure24),
    }
    check(checks, failures,
          "f16777216_summary_block_exactly_equals_recomputation",
          geo24["summary"] == expected_summary24,
          {"claimed": geo24["summary"], "ours": expected_summary24})
    b24 = geo24["bounds_f16777216_classes"]
    check(checks, failures,
          "f16777216_bounds_3_le_N_le_19_match_recomputed_lower_upper",
          b24 == {"lower": len(part24), "upper": len(closure24),
                  "statement": EXPECTED_STMT_24}
          and b24["lower"] == 3 and b24["upper"] == 19
          and b24["lower"] <= b24["upper"] <= len(reps)
          and geo24["summary"]["lower_bound_f16777216_classes"] == b24["lower"]
          and geo24["summary"]["upper_bound_f16777216_classes"] == b24["upper"],
          {"lower": len(part24), "upper": len(closure24), "claimed": b24})
    check(checks, failures, "f16777216_claim_checks_block_all_true",
          geo24["checks"] == {
              "all_36_rows": True,
              "closure_19_components_inside_frobenius_classes": True,
              "three_f16777216_frobenius_classes": True}
          and geo24["q_from"] == 2 and geo24["q_to"] == Q24
          and geo24["n_f2_orbits"] == 36,
          geo24["checks"])
    check(checks, failures,
          "f16777216_closure_metadata_claim_text_matches",
          geo24["isomorphism_closure"]["closure_of"]
          == "F16- and F64-isomorphisms (= F4096 closure, 19 components); "
             "F256 also subset but its iso classes are not computed")

    info["f16777216"] = {
        "q": Q24, "degree_over_F2": 24, "q_squared_plus_1": BASE24,
        "n_classes": len(part24), "sizes": sizes24, "partition": part24,
        "point_histogram": {str(k): v for k, v in sorted(point_hist24.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist24.items())},
        "t24_values": t24_values,
        "orbits_with_27_lines": orbits27_24,
        "rows_checked": len(pred24),
        "all_rows_match_claim": not mism24,
        "recomputed_rows": [pred24[r] for r in reps],
        "closure": {
            "n_components": len(closure24),
            "component_sizes": [len(g) for g in closure24],
            "components": closure24,
            "matches_claim": sorted(closure24) == sorted(claimed_closure24),
            "matches_f4096_closure":
                sorted(closure24) == sorted(claimed_closure4096),
            "every_component_inside_one_f16777216_class": not inside24,
            "each_f16777216_class_union_of_components": union_ok24,
            "n_components_per_f16777216_class": ncomp24,
            "f16_iso_groups": len(f16_groups),
            "f64_closure_components": len(f64_components),
        },
        "bounds": {"lower": len(part24), "upper": len(closure24),
                   "claimed": b24},
    }

    # rep-level Frobenius class sizes (the quantities quoted in the claims)
    info["frobenius"]["g24_frobenius_class_sizes_over_36_reps"] = {
        c: len(v) for c, v in part24.items()}
    info["frobenius"]["g23_frobenius_class_sizes_over_36_reps"] = {
        c: len(v) for c, v in part23.items()}

    # ================================================ extended tower summary
    check(checks, failures,
          "tower_q_values_and_rows_24_fields_q2_to_16777216",
          tower["q_values"] == QS
          and len(tower["rows"]) == 24
          and [r["q"] for r in tower["rows"]] == QS)
    trows = {}
    duplicate_q = []
    for r in tower["rows"]:
        if r["q"] in trows:
            duplicate_q.append(r["q"])
        trows[r["q"]] = r
    check(checks, failures, "tower_rows_have_24_unique_q",
          len(trows) == 24 and not duplicate_q, duplicate_q)
    check(checks, failures, "tower_degrees_are_log2_q",
          all(r["degree"] == (q.bit_length() - 1) for q, r in trows.items()))

    # Rebuild every field from literal g^e (e = log2 q) for all 24 fields.
    per_field_geo = {}
    for q in QS:
        if q == 2:
            per_field_geo[q] = q2geom
        elif q == 4:
            per_field_geo[q] = f4geo
        else:
            per_field_geo[q] = inputs["f%d_base_change_geometry.json" % q]

    literal_rows_mismatch = []
    stored_row_counts_ok = True
    stored_partitions_ok = True
    lab_at = {}
    parts = {}
    for q in QS:
        e = q.bit_length() - 1
        geo = per_field_geo[q]
        rows = {int(r["rep"]): r for r in geo["rows"]}
        if len(geo["rows"]) != 36 or len(rows) != 36 or set(rows) != set(reps):
            stored_row_counts_ok = False
        lab = {}
        for rep in reps:
            row = rows.get(rep, {})
            cl = cls_f2[rep]
            exp_cls = direct[e][cl]
            exp_t = trace_k[e][cl]
            exp_points = q * q + 1 + q * exp_t
            exp_lines = ctype_k[e][cl].count(1)
            lab[rep] = exp_cls
            problems = []
            if q == 2:
                if row.get("class") != exp_cls:
                    problems.append(["class", row.get("class"), exp_cls])
                if row.get("n_points") != exp_points:
                    problems.append(["points", row.get("n_points"), exp_points])
                if row.get("n_lines") != exp_lines:
                    problems.append(["lines", row.get("n_lines"), exp_lines])
                if row.get("class") != cls_f2[rep]:
                    problems.append(["class_f2", row.get("class"), cls_f2[rep]])
            elif q == 4:
                if row.get("square_class_f4") != exp_cls:
                    problems.append(["class", row.get("square_class_f4"),
                                     exp_cls])
                if row.get("n_points_f4") != exp_points:
                    problems.append(["points", row.get("n_points_f4"),
                                     exp_points])
                if row.get("n_lines_f4") != exp_lines:
                    problems.append(["lines", row.get("n_lines_f4"),
                                     exp_lines])
                if row.get("class_f2") != cls_f2[rep]:
                    problems.append(["class_f2", row.get("class_f2"),
                                     cls_f2[rep]])
            else:
                if row.get("class_f%d" % q) != exp_cls:
                    problems.append(["class", row.get("class_f%d" % q),
                                     exp_cls])
                if row.get("n_points_f%d" % q) != exp_points:
                    problems.append(["points", row.get("n_points_f%d" % q),
                                     exp_points])
                if row.get("n_lines_f%d" % q) != exp_lines:
                    problems.append(["lines", row.get("n_lines_f%d" % q),
                                     exp_lines])
                tkey = "t%d" % e
                if tkey in row and row[tkey] != exp_t:
                    problems.append(["t", row.get(tkey), exp_t])
                if row.get("class_f2") != cls_f2[rep]:
                    problems.append(["class_f2", row.get("class_f2"),
                                     cls_f2[rep]])
            if row.get("rep") != rep:
                problems.append(["rep", row.get("rep"), rep])
            if problems:
                literal_rows_mismatch.append({"q": q, "rep": rep,
                                              "problems": problems})
        lab_at[q] = lab
        parts[q] = normalize_groups(partition_of(lab).values())

        # stored class_to_reps must equal the literal partition
        if q == 2:
            continue
        if q == 4:
            sq = normalize_groups(g["reps"]
                                  for g in geo["partition_by_square_class"])
            if sq != parts[q]:
                stored_partitions_ok = False
        else:
            c2r = geo["f%d_frobenius_classes" % q]["class_to_reps"]
            claimed_part = {c: sorted(int(x) for x in v)
                            for c, v in c2r.items()}
            if claimed_part != partition_of(lab):
                stored_partitions_ok = False

    check(checks, failures,
          "all_24_fields_rows_36_reps_and_class_labels_equal_literal_g_e",
          stored_row_counts_ok and not literal_rows_mismatch,
          literal_rows_mismatch[:10])
    check(checks, failures,
          "all_24_fields_points_lines_t_equal_literal_g_e_formulas",
          not literal_rows_mismatch,
          {"n_mismatch": len(literal_rows_mismatch),
           "first": literal_rows_mismatch[:5]})
    check(checks, failures,
          "all_24_fields_stored_frobenius_partitions_equal_literal_partitions",
          stored_partitions_ok)
    check(checks, failures,
          "tower_q2_rows_36_and_class_map_matches_f2_class_partition",
          len(per_field_geo[2]["rows"]) == 36
          and parts[2] == normalize_groups(
              partition_of({r: cls_f2[r] for r in reps}).values()))
    check(checks, failures,
          "tower_q4_partition_equals_literal_g2_partition_and_f4_rows",
          parts[4] == normalize_groups(
              partition_of({r: direct[2][cls_f2[r]]
                            for r in reps}).values())
          and all(g["square_class"] ==
                  {r: direct[2][cls_f2[r]] for r in reps}[g["reps"][0]]
                  and len(g["reps"]) == len(set(g["reps"]))
                  for g in f4geo["partition_by_square_class"]))

    recomputed = {}
    for q in QS:
        e = q.bit_length() - 1
        geo = per_field_geo[q]
        rows = {int(r["rep"]): r for r in geo["rows"]}
        if q == 2:
            points = [rows[r]["n_points"] for r in reps]
            lines = [rows[r]["n_lines"] for r in reps]
        elif q == 4:
            points = [rows[r]["n_points_f4"] for r in reps]
            lines = [rows[r]["n_lines_f4"] for r in reps]
        else:
            points = [rows[r]["n_points_f%d" % q] for r in reps]
            lines = [rows[r]["n_lines_f%d" % q] for r in reps]
        labels_q = sorted(set(lab_at[q].values()))
        # t_values in tower_summary are traces of the target W(E6) classes
        # (= traces of g^e); trace_k[e][c] would be the trace of g^e for
        # g in class c, which is a different (class-level) quantity.
        tvals = sorted({pc[c]["trace"] for c in labels_q})
        c1 = [r for r in reps if lab_at[q][r] == "C1"]
        recomputed[q] = {
            "n_frobenius_classes": len(parts[q]),
            "n_27_line_orbits_by_C1": len(c1),
            "n_27_line_orbits_by_27_lines": sum(1 for x in lines if x == 27),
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
        for key in ("n_frobenius_classes", "n_27_line_orbits",
                    "t_values", "min_points", "max_points",
                    "partition_sizes"):
            ours = (rc["n_27_line_orbits_by_C1"]
                    if key == "n_27_line_orbits" else rc[key])
            if tr.get(key) != ours:
                row_mismatches.append({"q": q, "field": key,
                                       "tower": tr.get(key),
                                       "recomputed": ours})
    check(checks, failures,
          "tower_all_24_rows_match_independent_recomputation",
          row_mismatches == [], row_mismatches[:12])
    check(checks, failures,
          "tower_n27_by_C1_equals_n27_by_27_lines_all_24",
          all(recomputed[q]["n_27_line_orbits_by_C1"]
              == recomputed[q]["n_27_line_orbits_by_27_lines"]
              for q in QS))
    check(checks, failures,
          "tower_point_minmax_formula_equals_rows_all_24",
          all(recomputed[q]["min_points"]
              == recomputed[q]["min_points_formula"]
              and recomputed[q]["max_points"]
              == recomputed[q]["max_points_formula"] for q in QS))

    nf_list = [trows[q]["n_frobenius_classes"] for q in QS]
    n27_list = [trows[q]["n_27_line_orbits"] for q in QS]
    check(checks, failures,
          "tower_frobenius_counts_24_terms_end_18_3",
          nf_list == EXPECTED_NFROB
          and nf_list == [len(parts[q]) for q in QS]
          and nf_list[-2:] == [18, 3], nf_list)
    check(checks, failures,
          "tower_27_line_counts_24_terms_end_0_30",
          n27_list == EXPECTED_N27
          and n27_list == [recomputed[q]["n_27_line_orbits_by_C1"]
                           for q in QS]
          and n27_list[-2:] == [0, 30], n27_list)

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

    geo_bounds_issues = []
    for q in QS:
        if q < 128:
            continue
        geo = per_field_geo[q]
        bk = "bounds_f%d_classes" % q
        if q == 128:
            if not (geo["summary"]["lower_bound_f128_classes"]
                    == len(parts[q]) == trows[q]["n_iso_classes_lower"]
                    and trows[q]["n_iso_classes_upper"] == 36):
                geo_bounds_issues.append({"q": q, "error": "q128 summary"})
        elif bk in geo:
            b = geo[bk]
            if not (b["lower"] == len(parts[q])
                    and b["upper"] == UPPER_EXPECT[q]
                    == trows[q]["n_iso_classes_upper"]
                    and b["lower"] == trows[q]["n_iso_classes_lower"]):
                geo_bounds_issues.append({"q": q, "bounds": b})
        else:
            geo_bounds_issues.append({"q": q, "error": "no bounds key"})
    check(checks, failures,
          "tower_upper_bounds_match_per_field_geometry_bounds_all_fields",
          not geo_bounds_issues, geo_bounds_issues[:10])

    check(checks, failures,
          "tower_new_row_q8388608_exactly_equals_expected",
          trows.get(8388608) == EXPECTED_NEW_ROW_23,
          {"claimed": trows.get(8388608), "expected": EXPECTED_NEW_ROW_23})
    check(checks, failures,
          "tower_new_row_q16777216_exactly_equals_expected",
          trows.get(16777216) == EXPECTED_NEW_ROW_24,
          {"claimed": trows.get(16777216), "expected": EXPECTED_NEW_ROW_24})
    check(checks, failures,
          "tower_new_rows_agree_with_field_json_summaries_and_bounds",
          trows[8388608]["n_frobenius_classes"]
          == geo23["f8388608_frobenius_classes"]["n"]
          and trows[8388608]["t_values"]
          == geo23["summary"]["t23_values"]
          and trows[8388608]["n_27_line_orbits"]
          == geo23["summary"]["n_orbits_with_27_f8388608_lines"]
          and trows[8388608]["min_points"] == geo23["summary"]["min_points"]
          and trows[8388608]["max_points"] == geo23["summary"]["max_points"]
          and trows[8388608]["n_iso_classes_lower"]
          == geo23["bounds_f8388608_classes"]["lower"]
          and trows[8388608]["n_iso_classes_upper"]
          == geo23["bounds_f8388608_classes"]["upper"]
          and trows[16777216]["n_frobenius_classes"]
          == geo24["f16777216_frobenius_classes"]["n"]
          and trows[16777216]["t_values"]
          == geo24["summary"]["t24_values"]
          and trows[16777216]["n_27_line_orbits"]
          == geo24["summary"]["n_orbits_with_27_f16777216_lines"]
          and trows[16777216]["min_points"] == geo24["summary"]["min_points"]
          and trows[16777216]["max_points"] == geo24["summary"]["max_points"]
          and trows[16777216]["n_iso_classes_lower"]
          == geo24["bounds_f16777216_classes"]["lower"]
          and trows[16777216]["n_iso_classes_upper"]
          == geo24["isomorphism_closure"]["n_components"])
    check(checks, failures,
          "tower_invariants_and_aut_fields_consistent",
          all(trows[q]["invariants_complete"] is None
              and trows[q]["aut"] is None for q in QS if q >= 128)
          and all(trows[q]["invariants_complete"] is not None
                  for q in QS if q <= 64)
          and all(trows[q]["aut"] == v for q, v in
                  {2: 720, 4: 25920, 16: 25920, 32: 720,
                   64: 25920}.items())
          and all(trows[q]["aut"] is None for q in QS if q >= 128))

    sig = {}
    for q in QS:
        s = frozenset(frozenset(g) for g in parts[q])
        sig.setdefault(s, []).append(q)
    groups = sorted([sorted(v) for v in sig.values() if len(v) > 1])
    check(checks, failures,
          "tower_same_partition_groups_equals_recomputation_and_expected",
          groups == tower["same_partition_groups"] == EXPECTED_GROUPS
          and [2, 128, 2048, 8192, 131072, 524288, 8388608]
          in tower["same_partition_groups"],
          {"ours": groups, "claimed": tower["same_partition_groups"]})
    check(checks, failures,
          "tower_q8388608_partition_equals_q2_q128_and_f2_class_partition",
          parts[8388608] == parts[2] == parts[128]
          and parts[8388608] == normalize_groups(part23.values()),
          {"eq2": parts[8388608] == parts[2],
           "eq128": parts[8388608] == parts[128]})
    check(checks, failures,
          "tower_q16777216_partition_equals_recomputed_and_geo24",
          parts[16777216] == normalize_groups(part24.values()),
          {"equal": parts[16777216] == normalize_groups(part24.values())})
    n_equal_pairs = sum(1 for i, a in enumerate(QS) for b in QS[i + 1:]
                        if parts[a] == parts[b])
    check(checks, failures,
          "tower_no_other_equal_partition_pairs_total_26",
          n_equal_pairs == 26
          and len(tower["same_partition_groups"]) == 4,
          {"n_equal_pairs": n_equal_pairs})
    check(checks, failures,
          "tower_q8388608_new_group_member_only_adds_pairs_with_members",
          all(parts[8388608] == parts[x]
              for x in (2, 128, 2048, 8192, 131072, 524288))
          and all(parts[8388608] != parts[x]
                  for x in QS if x not in
                  (2, 128, 2048, 8192, 131072, 524288, 8388608)))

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
        "new_row_8388608": trows[8388608],
        "new_row_16777216": trows[16777216],
        "tower_t_values": {str(q): recomputed[q]["t_values"] for q in QS},
        "tower_min_max": {str(q): [recomputed[q]["min_points"],
                                   recomputed[q]["max_points"]]
                          for q in QS},
        "partition_sizes": {str(q): recomputed[q]["partition_sizes"]
                            for q in QS},
        "n_equal_partition_pairs": n_equal_pairs,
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
                or q2_rows[rep]["class"] != cls_f2[rep]
                or q2_rows[rep]["n_lines"] != ctype_k[1][cls_f2[rep]].count(1)):
            f2_bad.append({"rep": rep, "count": cnt,
                           "5_plus_2_t1": 5 + 2 * t1,
                           "stored_t1": pc[cls_f2[rep]]["t1"],
                           "literal_t1": t1})
    f2_hist = dict(Counter(f2_counts.values()))
    check(checks, failures,
          "q2_direct_15_point_counts_equal_5_plus_2_t1_all36",
          not f2_bad and all(v % 2 == 1 for v in f2_counts.values()),
          f2_bad[:8])
    info["small_q"] = {"2": {
        "source": "own direct evaluation at all 15 nonzero points of F2^4",
        "point_histogram": {str(k): v for k, v in sorted(f2_hist.items())},
        "all_36_match": not f2_bad,
    }}
    for q in QS:
        if q == 2:
            continue
        e = q.bit_length() - 1
        ok = not any(m["q"] == q for m in literal_rows_mismatch)
        info["small_q"][str(q)] = {
            "source": "literal g^%d over all 51840 W(E6) elements" % e,
            "k": e, "rows_checked": 36, "all_36_match": ok,
        }
    check(checks, failures,
          "small_q_sanity_all_fields_pass_literal_power_check",
          all(info["small_q"][str(q)]["all_36_match"] for q in QS))

    # ------------------------------------------------------------ verdict
    agreement = not failures
    info["frobenius_scope"] = {
        "definition": "The F_q-Frobenius class of a base-changed F2 form is "
                      "the W(E6) class of g^e (e=log_2 q); class(g^e) is "
                      "constant on each W(E6) class (verified literally for "
                      "e=1..24 over all 51840 elements).",
        "f8388608": "e=23 prime: 23 mod order is in {0,1,2,3,5,7,11}; "
                    "literal class(g^23)=class(g) for all 25 classes, with "
                    "g^7~g on C20 and g^11~g on C13,C24; hence the "
                    "F8388608 partition equals the F2 W(E6) class partition "
                    "(18 blocks) and equals the F128 partition.  F128 is "
                    "NOT a subfield of F8388608 (7 does not divide 23); the "
                    "equality is a class-map coincidence, not subfield "
                    "persistence.  No nontrivial subfield is available for "
                    "an isomorphism-closure improvement (23 prime), so the "
                    "upper bound is the trivial 36.",
        "f16777216": "e=24: 24 mod order is 0 for orders dividing 24 "
                     "(C1), 4 for orders 5 and 10 (power[4]), 6 for order 9 "
                     "(power[6]); literal class(g^24) maps C14->C11, "
                     "C15->C15, C25->C15 and all other 22 classes to C1.  "
                     "F16777216 contains F4,F8,F16,F64,F256,F4096; the "
                     "F16-isomorphism classes (22) and F64 closure "
                     "components (21) both persist, their transitive "
                     "closure is 19 components -> 3 <= N <= 19.  F256 is "
                     "also a subfield but its iso classes are not computed; "
                     "19 is a valid but possibly loose upper bound.",
    }
    info["scope_notes"] = [
        "N_Fq means the number of F_q-isomorphism classes among the 36 "
        "base-changed F2 forms only, not a census of all smooth cubic "
        "surfaces over F_q.",
        "Point counts and line counts at q=8388608 and q=16777216 are "
        "formula-based (#X(Fq)=q^2+1+q*Tr(Frob_q|NS), #lines(Fq)=#fixed "
        "lines of g^23 / g^24); no direct point enumeration at those q was "
        "done.  The formula machinery is checked by direct evaluation over "
        "PG(3,2) and against the stored geometry rows at q=4..16384 "
        "(literal g^e); in addition all 24 field geometries (q=2..2^24) "
        "were checked against literal g^e.",
        "F8388608 partition = F128 partition is a class-map fact: literal "
        "class(g^23)=class(g) on all 25 classes and literal "
        "class(g^7)=class(g) on the 18 classes occurring over F2; 7 does "
        "not divide 23, so F128 is NOT a subfield of F8388608.  Do not "
        "read the equality as subfield persistence.",
        "F8388608 upper bound 36 is trivial: F8388608 has only F2 as a "
        "subfield (23 is prime), so no previously computed closure can "
        "improve it.  18 is the Frobenius-class lower bound; the true N "
        "may lie anywhere in [18,36].",
        "F16777216 closure 19 = F4096 closure = transitive closure of "
        "F16- and F64-isomorphisms, recomputed here from the stored "
        "f16_isomorphism_classes_final.json and the F64 closure components "
        "(both persist because 4|24 and 6|24).  F256 (8|24) is also a "
        "subfield of F16777216 (but not of F4096); its isomorphism "
        "classes are not computed, so 19 is valid but may be loose.",
        "F16777216 partition (C1:30, C11:2, C15:4) is finer than the F4096 "
        "partition (C1:24, C11:2, C15:4, C3:6): the 6 F4096-C3 reps "
        "(F2 class C20, order 8) become C1 because 24 mod 8 = 0.  Hence "
        "F16777216 partition is NOT equal to F4096 partition, even though "
        "the F4096 isomorphism closure is used for the upper bound.",
        "The '27-line orbits' list is the list of F2 reps whose 27 lines "
        "are all defined over Fq (Frob class C1), not an orbit count of "
        "the group on the 27 lines.  F8388608 has 0; F16777216 has 30 "
        "(the F2 reps 66880..78091 listed in the JSON).",
        "F8388608 line formula c1+23c23 has 23*c23=0 because no class has "
        "a 23-cycle (orders are 1,2,3,4,5,6,8,9,10,12; 23 does not divide "
        "|W(E6)|=51840); the F16777216 formula includes 24*c24=0 because "
        "no class has order or cycle length 24 (24 does divide 51840).  "
        "Both were checked literally against the fixed lines of g^23 / "
        "g^24.",
        "F16777216 point histogram: t24 in {-2,2,7} comes from C11 (2 reps, "
        "trace -2), C15 (4 reps, trace 2) and C1 (30 reps, trace 7); "
        "C14 (order 9, 2 reps) maps to C11 and C25 (order 10, 2 reps) maps "
        "to C15, giving sizes 30/2/4.",
    ]
    concerns = []
    if not agreement:
        concerns.append("FAILURES present: see failures list.")
    concerns.append(
        "F8388608 partition = F128 partition is a class-map coincidence, "
        "not subfield persistence: 7 does not divide 23.  The F8388608 "
        "upper bound 36 is trivial (only F2 is a subfield).")
    concerns.append(
        "F16777216 upper bound 19 is conditional on previously stored "
        "F16/F64 isomorphism data (not re-proved here; closure recomputed "
        "from those partitions).  F256 is a subfield whose iso classes are "
        "not computed; 19 may be loose.")
    concerns.append(
        "F16777216 partition is NOT equal to F4096 partition (C3's 6 reps "
        "merge into C1): the equality is only that the F4096 closure is a "
        "valid F16777216 isomorphism closure.  Do not conflate the two "
        "partitions.")
    concerns.append(
        "No direct point counting at q=8388608 or q=16777216; counts are "
        "formula-based (q^2+1+q*t), validated at small q and against "
        "literal g^e for all 24 fields' stored rows.")
    concerns.append(
        "The 23*c23 term of the F8388608 line formula and the 24*c24 term "
        "of the F16777216 line formula are identically 0; harmless but "
        "redundant.  '27-line orbits' means F2 reps whose 27 lines are all "
        "Fq-rational, not group orbits.")

    result = {
        "verifier": "verify_f8388608_f16777216_geometry.py",
        "subject": "Round-31 F8388608/F16777216 base changes (K2980) and "
                   "24-field tower summary (K2977)",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "failures": failures,
        "checks": checks,
        "concerns": concerns,
        "info": info,
        "elapsed_seconds": round(time.time() - t_start, 1),
    }
    out_name = "verify_f8388608_f16777216_geometry.json"
    with open(os.path.join(OUT, out_name), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks: %d/%d passed; failures: %d"
          % (result["n_checks_passed"], result["n_checks"], len(failures)))
    for f in failures[:30]:
        print("FAIL", f)
    print("F8388608: classes=%d sizes=%s" % (len(part23), sizes23))
    print("  ==F128:", part23 == f128_part,
          "| class map==F128:",
          all(pred23[r]["class_f8388608"] == f128_map[r] for r in reps),
          "| g23 identity:", all(direct[23][c] == c for c in labels))
    print("  point hist:", point_hist23)
    print("  line hist:", line_hist23)
    print("  t23:", t23_values, "27-line reps:", orbits27_23)
    print("F16777216: classes=%d sizes=%s" % (len(part24), sizes24))
    print("  ==F4096:", part24 == f4096_part,
          "| closure:", len(closure24),
          "| inside:", not inside24,
          "| per-class comps:", ncomp24)
    print("  point hist:", point_hist24)
    print("  line hist:", line_hist24)
    print("  t24:", t24_values, "27-line reps:", len(orbits27_24))
    print("tower: rows=%d groups=%s" % (len(tower["rows"]), groups))
    print("  nFrob:", nf_list)
    print("  n27:", n27_list)
    print("elapsed:", result["elapsed_seconds"], "s")
    return result


if __name__ == "__main__":
    main()
