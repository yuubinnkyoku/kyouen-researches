"""Independent verification of Round-36: F8589934592 and F17179869184 base
changes (K2985) and the extended 34-row tower summary (K2977).

Does NOT import f8589934592_f17179869184_census.py or tower_summary.py.

The verifier:
  1. Enumerates W(E6) from e6.generators()/e6.enumerate_group (51840
     elements), labels every element by (order, 27-cycle type, trace) from
     field_spectrum.json and checks class sizes and cycle-type data against
     the stored spectrum.
  2. Computes literal p^k for k=1..34 for every one of the 51840 elements
     (naive repeated composition), checks that class(p^k), trace(p^k) and
     the cycle type are constant on each of the 25 classes, and records the
     literal class maps.  g^33 and g^34 (plus g^14, g^17, g^21, g^6, g^9,
     ...) are cross-checked through independent products / addition chains
     on all 51840 elements.
  3. Verifies the F8589934592 (g^33) and F17179869184 (g^34) class-map
     claims on all 25 classes:
        - 33 mod order in {0,1,3,6,9}; k=9 -> class(g^9)=class((g^3)^3);
        - literal class(g^33) == class(g^21) on all 25 classes;
        - literal class(g^17) == class(g) and class(g^34) == class(g^2)
          (= stored power[2]) on all 25 classes;
        - literal traces / 27-cycle types equal those of the target class;
        - identity iff order divides 33 / 34.
  4. Rebuilds all 36 rows for both fields and compares every row, partition,
     point/line histogram, t-value set, 27-line orbit list, summary, bounds,
     checks and closure block with the stored JSONs and hard-coded Round-36
     constants.  Point counts are checked against q^2+1+q*t; line counts
     against c1+3c3+11c11+33c33 / c1+2c2+17c17+34c34, against the general
     divisor formula sum_{d|e} d*c_d, and against the literal number of
     fixed lines of g^33 / g^34.
  5. Recomputes the F8 and F4 isomorphism closures from
     f8_isomorphism_classes.json and f4_isomorphism_classes.json (30 / 25
     components), checks they equal the stored closures, cover the 36 reps,
     lie inside one literal Frobenius class, and that every Frobenius class
     is a union of closure components.  Verifies bounds 12<=N<=30 and
     10<=N<=25 and the partition equalities with F2097152 (literal g^21) and
     F16384 (literal g^14), plus F8 (g^3) and F4 (g^2), recording that
     F2097152 and F16384 are NOT subfields (21 nmid 33, 14 nmid 34).
  6. Verifies the 34-row tower_summary.json: every row rebuilt from literal
     g^e for all 34 fields q=2^e (class maps, points, lines, t-values),
     Frobenius counts, 27-line counts, point ranges, partition sizes,
     exact counts q<=64, upper bounds, the new q=8589934592 and
     q=17179869184 rows, and the updated same_partition_groups.
  7. Small-q sanity: direct polynomial point counting over PG(3,2), PG(3,4)
     and PG(3,8) for all 36 F2 reps (15 / 85 / 585 projective points),
     checked against stored rows and q^2+1+q*t; plus the divisor formula for
     fixed lines of g^e for every e=1..34 and all 25 classes.

Writes only output/verify_f8589934592_f17179869184_geometry.json.
Run with:  uv run --locked python verify_f8589934592_f17179869184_geometry.py
"""
import hashlib
import itertools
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
Q33 = 1 << 33                 # 8589934592
Q34 = 1 << 34                 # 17179869184
BASE33 = Q33 * Q33 + 1        # 73786976294838206465
BASE34 = Q34 * Q34 + 1        # 295147905179352825857
QS = [1 << e for e in range(1, 35)]
POWERS = list(range(1, 35))

# ---------------------------------------------------------------------------
# Round-36 claimed constants, hard-coded so a changed JSON cannot move them.
# ---------------------------------------------------------------------------
EXPECTED_SIZES_33 = {
    "C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2, "C15": 2,
    "C16": 4, "C17": 3, "C18": 2, "C19": 3, "C20": 6, "C25": 2,
}
EXPECTED_POINT_HIST_33 = {
    73786976277658337281: 2, 73786976286248271873: 7,
    73786976294838206465: 2, 73786976303428141057: 9,
    73786976312018075649: 2, 73786976320608010241: 8,
    73786976337787879425: 4, 73786976354967748609: 2,
}
EXPECTED_LINE_HIST_33 = {0: 4, 1: 9, 2: 2, 3: 11, 5: 2, 7: 2, 15: 4, 27: 2}
EXPECTED_T33 = [-2, -1, 0, 1, 2, 3, 5, 7]
EXPECTED_ORBITS_33 = [66912, 67195]
EXPECTED_STMT_33 = ("12 <= N_F8589934592 <= 30 (F8589934592-Frobenius "
                    "classes; F8 closure 30)")

EXPECTED_SIZES_34 = {
    "C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2, "C9": 4,
    "C11": 2, "C12": 4, "C14": 2, "C15": 4,
}
EXPECTED_POINT_HIST_34 = {
    295147905144993087489: 2, 295147905179352825857: 2,
    295147905196532695041: 6, 295147905213712564225: 8,
    295147905230892433409: 9, 295147905248072302593: 7,
    295147905299611910145: 2,
}
EXPECTED_LINE_HIST_34 = {0: 12, 1: 2, 2: 4, 3: 6, 7: 3, 9: 7, 27: 2}
EXPECTED_T34 = [-2, 0, 1, 2, 3, 4, 7]
EXPECTED_ORBITS_34 = [66880, 66881]
EXPECTED_STMT_34 = ("10 <= N_F17179869184 <= 25 (F17179869184-Frobenius "
                    "classes; F4 closure 25)")

EXPECTED_NEW_ROW_33 = {
    "q": 8589934592, "degree": 33, "n_frobenius_classes": 12,
    "n_iso_classes_lower": 12, "n_iso_classes_upper": 30,
    "iso_classes_exact": False, "n_27_line_orbits": 2,
    "t_values": [-2, -1, 0, 1, 2, 3, 5, 7],
    "min_points": 73786976277658337281,
    "max_points": 73786976354967748609,
    "invariants_complete": None, "aut": None,
    "partition_sizes": {"2": 6, "3": 2, "4": 3, "6": 1},
}
EXPECTED_NEW_ROW_34 = {
    "q": 17179869184, "degree": 34, "n_frobenius_classes": 10,
    "n_iso_classes_lower": 10, "n_iso_classes_upper": 25,
    "iso_classes_exact": False, "n_27_line_orbits": 2,
    "t_values": [-2, 0, 1, 2, 3, 4, 7],
    "min_points": 295147905144993087489,
    "max_points": 295147905299611910145,
    "invariants_complete": None, "aut": None,
    "partition_sizes": {"2": 4, "3": 1, "4": 3, "6": 1, "7": 1},
}

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912, 2147483648],
    [4, 16384, 4194304, 67108864, 17179869184],
    [8, 2097152, 8589934592],
    [16, 268435456],
    [32, 33554432],
    [256, 65536, 4294967296],
    [512, 134217728],
]
EXPECTED_NFROB = [18, 10, 12, 7, 17, 6, 18, 6, 11, 9, 18, 4, 18, 10, 10, 6,
                  18, 5, 18, 6, 12, 10, 18, 3, 17, 10, 11, 7, 18, 5, 18, 6,
                  12, 10]
EXPECTED_N27 = [0, 2, 2, 5, 2, 15, 0, 11, 4, 6, 0, 24, 0, 2, 4, 11, 0, 17,
                0, 9, 2, 2, 0, 30, 2, 2, 4, 5, 0, 19, 0, 11, 2, 2]
ISO_EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
UPPER_EXPECT = {
    128: 36, 256: 22, 512: 30, 1024: 24, 2048: 36, 4096: 19, 8192: 36,
    16384: 25, 32768: 29, 65536: 22, 131072: 36, 262144: 21, 524288: 36,
    1048576: 21, 2097152: 30, 4194304: 25, 8388608: 36, 16777216: 19,
    33554432: 35, 67108864: 25, 134217728: 30, 268435456: 22,
    536870912: 36, 1073741824: 20, 2147483648: 36, 4294967296: 22,
    8589934592: 30, 17179869184: 25,
}
INVARIANTS = {
    2: "tangent profile complete (36 values)",
    4: "two-point complete (25 values)",
    8: "tangent profile complete (30 values)",
    16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
    32: "tangent profile complete (35 values)",
    64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
}
AUT = {2: 720, 4: 25920, 16: 25920, 32: 720, 64: 25920}
TOWER_ROW_KEYS = {
    "q", "degree", "n_frobenius_classes", "n_iso_classes_lower",
    "n_iso_classes_upper", "iso_classes_exact", "n_27_line_orbits",
    "t_values", "min_points", "max_points", "invariants_complete", "aut",
    "partition_sizes",
}
EXPECTED_NOTES = {
    "n_iso_classes": "exact for q<=64; otherwise [lower, upper] where lower = "
                     "#Frobenius classes and upper = closure bound.",
    "aut": "computed: F2=720, F16=F64=25920 (=|PSU4(2)|, geometric group), "
           "F32=720; F4=25920 (Fermat class, mass); F1024 predicted 25920 "
           "(F4 subset F1024, sandwich) - not enumerated.",
    "n_27_line_orbits": "reps whose 27 lines are all defined over F_q "
                        "(= Frob class C1).",
}

INPUT_NAMES = sorted(set([
    "f2_isomorphism_classes.json", "field_spectrum.json",
    "class_power_map.json", "q2_geometric_fingerprints.json",
    "f4_base_change_geometry.json", "f4_isomorphism_classes.json",
    "f8_base_change_geometry.json", "f8_isomorphism_classes.json",
    "f2097152_base_change_geometry.json",
    "f16384_base_change_geometry.json", "tower_summary.json",
    "f8589934592_base_change_geometry.json",
    "f17179869184_base_change_geometry.json",
] + ["f%d_base_change_geometry.json" % q for q in QS if q >= 8]))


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


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def flatten_once(groups):
    return [x for g in groups for x in g]


def main():
    t_start = time.time()
    checks, failures, info = {}, [], {}

    inputs = {name: load_json(name) for name in INPUT_NAMES}
    geo33 = inputs["f8589934592_base_change_geometry.json"]
    geo34 = inputs["f17179869184_base_change_geometry.json"]
    tower = inputs["tower_summary.json"]
    f2 = inputs["f2_isomorphism_classes.json"]
    fs = inputs["field_spectrum.json"]
    cpm = inputs["class_power_map.json"]
    f2097 = inputs["f2097152_base_change_geometry.json"]
    f16384 = inputs["f16384_base_change_geometry.json"]
    f8iso = inputs["f8_isomorphism_classes.json"]
    f4iso = inputs["f4_isomorphism_classes.json"]
    q2geom = inputs["q2_geometric_fingerprints.json"]
    f4geo = inputs["f4_base_change_geometry.json"]
    f8geo = inputs["f8_base_change_geometry.json"]

    info["inputs_sha256"] = {name: sha256_file(name) for name in INPUT_NAMES}
    info["constants"] = {
        "q33": Q33, "q34": Q34, "33_is_3_times_11": 33 == 3 * 11,
        "34_is_2_times_17": 34 == 2 * 17,
        "base33": BASE33, "base34": BASE34,
        "q33_squared_plus_1": Q33 * Q33 + 1,
        "q34_squared_plus_1": Q34 * Q34 + 1,
        "33_mod_2_3_4_5_6_8_9_10_12":
            [33 % d for d in (2, 3, 4, 5, 6, 8, 9, 10, 12)],
        "34_mod_2_3_4_5_6_8_9_10_12":
            [34 % d for d in (2, 3, 4, 5, 6, 8, 9, 10, 12)],
    }

    # ------------------------------------------------- field_spectrum audit
    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc)
    power = cpm["power"]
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
          "class_cycle_lengths_are_1_2_3_4_5_6_8_9_10_12_no_17_33_34",
          all_ct_lengths == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
          and not ({17, 33, 34} & set(all_ct_lengths)),
          all_ct_lengths)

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

    # ------------------------------------- literal powers k = 1..34 for all
    # every element; class(p^k), trace(p^k), cycle type(p^k) recorded.
    pow_cls = {k: defaultdict(set) for k in POWERS}
    pow_tr = {k: defaultdict(set) for k in POWERS}
    pow_ct = {k: defaultdict(set) for k in POWERS}
    alt_bad = Counter()
    unmatched_powers = 0
    ALT_NAMES = [
        "g33_as_g32_g", "g33_as_g11_cubed", "g33_as_g21_g12",
        "g33_as_g3_pow11", "g34_as_g17_sq", "g34_as_g16_g18",
        "g34_as_g2_g32", "g34_as_g12_g22", "g17_as_g16_g",
        "g17_as_g8_g9", "g21_as_g16_g5", "g21_as_g3_g18",
        "g21_as_g10_g11", "g14_as_g7_sq", "g14_as_g2_g12",
        "g9_as_g3_cubed", "g6_as_g3_sq", "g4_as_g2_sq",
        "g7_as_g3_g4", "g11_as_g5_g6", "g12_as_g6_sq",
    ]

    for p in group:
        hs = [None] * 35
        hs[1] = p
        cur = p
        for k in range(2, 35):
            cur = e6.compose(cur, p)
            hs[k] = cur

        g3 = hs[3]
        g3_2 = e6.compose(g3, g3)
        g3_4 = e6.compose(g3_2, g3_2)
        g3_8 = e6.compose(g3_4, g3_4)
        tests = (
            ("g33_as_g32_g", e6.compose(hs[32], p), hs[33]),
            ("g33_as_g11_cubed",
             e6.compose(hs[11], e6.compose(hs[11], hs[11])), hs[33]),
            ("g33_as_g21_g12", e6.compose(hs[21], hs[12]), hs[33]),
            ("g33_as_g3_pow11",
             e6.compose(g3_8, e6.compose(g3_2, g3)), hs[33]),
            ("g34_as_g17_sq", e6.compose(hs[17], hs[17]), hs[34]),
            ("g34_as_g16_g18", e6.compose(hs[16], hs[18]), hs[34]),
            ("g34_as_g2_g32", e6.compose(hs[2], hs[32]), hs[34]),
            ("g34_as_g12_g22", e6.compose(hs[12], hs[22]), hs[34]),
            ("g17_as_g16_g", e6.compose(hs[16], p), hs[17]),
            ("g17_as_g8_g9", e6.compose(hs[8], hs[9]), hs[17]),
            ("g21_as_g16_g5", e6.compose(hs[16], hs[5]), hs[21]),
            ("g21_as_g3_g18", e6.compose(hs[3], hs[18]), hs[21]),
            ("g21_as_g10_g11", e6.compose(hs[10], hs[11]), hs[21]),
            ("g14_as_g7_sq", e6.compose(hs[7], hs[7]), hs[14]),
            ("g14_as_g2_g12", e6.compose(hs[2], hs[12]), hs[14]),
            ("g9_as_g3_cubed", e6.compose(hs[3], hs[6]), hs[9]),
            ("g6_as_g3_sq", e6.compose(hs[3], hs[3]), hs[6]),
            ("g4_as_g2_sq", e6.compose(hs[2], hs[2]), hs[4]),
            ("g7_as_g3_g4", e6.compose(hs[3], hs[4]), hs[7]),
            ("g11_as_g5_g6", e6.compose(hs[5], hs[6]), hs[11]),
            ("g12_as_g6_sq", e6.compose(hs[6], hs[6]), hs[12]),
        )
        for name, a, b in tests:
            if a != b:
                alt_bad[name] += 1

        lab = elem_label[p]
        for k in POWERS:
            h = hs[k]
            ct = cycle_type(h)
            tr = oracle.trace(h)
            literal_cycle_lengths = ct
            labk = key_to_label.get((perm_order(ct), ct, tr))
            if labk is None:
                unmatched_powers += 1
            else:
                pow_cls[k][lab].add(labk)
            pow_tr[k][lab].add(tr)
            pow_ct[k][lab].add(ct)

    check(checks, failures,
          "g33_g34_and_related_literals_computed_multiple_ways_all_51840",
          all(alt_bad[n] == 0 for n in ALT_NAMES), dict(alt_bad))
    check(checks, failures, "all_34_power_classes_identified",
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
          "each_power_class_trace_cycle_type_constant_on_class_all34x25",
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
          all(direct[1][c] == c for c in labels))
    g9_g6_bad = {
        c: [direct[9][c], direct[3][direct[3][c]],
            direct[6][c], direct[2][direct[3][c]]]
        for c in labels
        if direct[9][c] != direct[3][direct[3][c]]
        or direct[6][c] != direct[2][direct[3][c]]}
    check(checks, failures,
          "literal_g9_class_equals_g3_cubed_and_g6_equals_g3_squared_all25",
          all(direct[9][c] == direct[3][direct[3][c]]
              and direct[6][c] == direct[2][direct[3][c]]
              for c in labels),
          g9_g6_bad)

    # target-class trace / cycle-type consistency for every exponent 1..34
    bad_trace_ct = []
    for k in POWERS:
        for c in labels:
            tgt = direct[k][c]
            if (trace_k[k][c] != pc[tgt]["trace"]
                    or ctype_k[k][c] != tuple(sorted(
                        pc[tgt]["cycle_type_27"], reverse=True))
                    or perm_order(ctype_k[k][c]) != pc[tgt]["order"]):
                bad_trace_ct.append([k, c, tgt])
    check(checks, failures,
          "all_34_exponents_trace_cycle_type_order_equal_target_class",
          not bad_trace_ct, bad_trace_ct[:20])

    # ------------------------------------- F8589934592 class-map claims
    rem33 = {c: 33 % pc[c]["order"] for c in labels}
    rem34 = {c: 34 % pc[c]["order"] for c in labels}
    check(checks, failures,
          "33_mod_order_values_0_1_3_6_9_for_all_25",
          sorted(set(rem33.values())) == [0, 1, 3, 6, 9],
          sorted(set(rem33.values())))
    rem9_classes = sorted(c for c in labels if rem33[c] == 9)
    check(checks, failures,
          "g33_remainder_9_occurs_on_order_12_classes_and_uses_literal_g9",
          all(pc[c]["order"] == 12 for c in rem9_classes)
          and all(direct[33][c] == direct[9][c] for c in rem9_classes),
          {"rem9_classes": rem9_classes})

    cls33_formula = {}
    for c in labels:
        k = rem33[c]
        if k == 0:
            cls33_formula[c] = "C1"
        elif k == 9:
            cls33_formula[c] = direct[3][direct[3][c]]
        else:
            cls33_formula[c] = direct[k][c]
    check(checks, failures,
          "literal_g33_class_equals_order_power_formula_all_25",
          all(direct[33][c] == cls33_formula[c] for c in labels),
          {c: [direct[33][c], cls33_formula[c]] for c in labels
           if direct[33][c] != cls33_formula[c]})
    check(checks, failures,
          "g33_is_identity_class_iff_order_divides_33_all25",
          all((direct[33][c] == "C1") == (33 % pc[c]["order"] == 0)
              for c in labels),
          {c: [direct[33][c], pc[c]["order"]] for c in labels
           if (direct[33][c] == "C1") != (33 % pc[c]["order"] == 0)})
    check(checks, failures,
          "literal_g33_class_equals_g21_class_all25",
          all(direct[33][c] == direct[21][c] for c in labels),
          {c: [direct[33][c], direct[21][c]] for c in labels
           if direct[33][c] != direct[21][c]})
    check(checks, failures,
          "trace_g33_equals_field_spectrum_trace_of_target_class_all25",
          all(trace_k[33][c] == pc[direct[33][c]]["trace"]
              for c in labels),
          {c: [trace_k[33][c], pc[direct[33][c]]["trace"]]
           for c in labels
           if trace_k[33][c] != pc[direct[33][c]]["trace"]})
    check(checks, failures,
          "cycle_type_g33_equals_field_spectrum_cycle_type_of_target_all25",
          all(ctype_k[33][c] == tuple(sorted(
              pc[direct[33][c]]["cycle_type_27"], reverse=True))
              for c in labels))

    # ------------------------------------- F17179869184 class-map claims
    check(checks, failures,
          "literal_g17_class_equals_original_class_all25",
          all(direct[17][c] == c for c in labels),
          {c: [c, direct[17][c]] for c in labels
           if direct[17][c] != c})
    check(checks, failures,
          "literal_g34_class_equals_power2_class_all25",
          all(direct[34][c] == direct[2][c] == power["2"][c]
              for c in labels),
          {c: [direct[34][c], direct[2][c], power["2"][c]]
           for c in labels
           if not (direct[34][c] == direct[2][c] == power["2"][c])})
    check(checks, failures,
          "g34_is_identity_class_iff_order_divides_34_all25",
          all((direct[34][c] == "C1") == (34 % pc[c]["order"] == 0)
              for c in labels),
          {c: [direct[34][c], pc[c]["order"]] for c in labels
           if (direct[34][c] == "C1") != (34 % pc[c]["order"] == 0)})
    check(checks, failures,
          "trace_g34_equals_field_spectrum_trace_of_target_class_all25",
          all(trace_k[34][c] == pc[direct[34][c]]["trace"]
              for c in labels),
          {c: [trace_k[34][c], pc[direct[34][c]]["trace"]]
           for c in labels
           if trace_k[34][c] != pc[direct[34][c]]["trace"]})
    check(checks, failures,
          "cycle_type_g34_equals_field_spectrum_cycle_type_of_target_all25",
          all(ctype_k[34][c] == tuple(sorted(
              pc[direct[34][c]]["cycle_type_27"], reverse=True))
              for c in labels))

    # ------------------------------------------------- subfield arithmetic
    crit33 = {d: ((2 ** 33 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 34)}
    div33 = [d for d in range(1, 34) if 33 % d == 0]
    contained33 = [d for d in range(1, 34) if crit33[d]]
    crit34 = {d: ((2 ** 34 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 35)}
    div34 = [d for d in range(1, 35) if 34 % d == 0]
    contained34 = [d for d in range(1, 35) if crit34[d]]
    check(checks, failures,
          "f8589934592_degree33_contains_exactly_F2_F8_F2048 "
          "and_degree33_divisors_1_3_11_33",
          is_prime(11) and is_prime(3)
          and div33 == [1, 3, 11, 33] and contained33 == div33
          and all(crit33[d] == (33 % d == 0) for d in range(1, 34)),
          {"divisors": div33, "contained": contained33})
    check(checks, failures,
          "f17179869184_degree34_contains_exactly_F2_F4_F131072 "
          "and_degree34_divisors_1_2_17_34",
          is_prime(17) and div34 == [1, 2, 17, 34]
          and contained34 == div34
          and all(crit34[d] == (34 % d == 0) for d in range(1, 35)),
          {"divisors": div34, "contained": contained34})
    check(checks, failures,
          "F2097152_is_not_a_subfield_of_F8589934592_and_"
          "F16384_is_not_a_subfield_of_F17179869184",
          21 % 33 != 0 and 21 not in contained33
          and 14 % 34 != 0 and 14 not in contained34,
          {"21_divides_33": 21 % 33 == 0,
           "14_divides_34": 14 % 34 == 0})

    info["subfields"] = {
        "F8589934592": {"degree": 33, "divisors": div33,
                        "contained_degrees": contained33,
                        "contains_F8": 33 % 3 == 0,
                        "contains_F2048": 33 % 11 == 0,
                        "contains_F2097152": 33 % 21 == 0},
        "F17179869184": {"degree": 34, "divisors": div34,
                         "contained_degrees": contained34,
                         "contains_F4": 34 % 2 == 0,
                         "contains_F131072": 34 % 17 == 0,
                         "contains_F16384": 34 % 14 == 0},
    }

    # ------------------------------------------------------------ F2 rows
    q2_rows = {int(r["rep"]): r for r in q2geom["rows"]}
    check(checks, failures, "q2_geometry_rows_36_equal_f2_reps",
          len(q2geom["rows"]) == 36 and len(q2_rows) == 36
          and sorted(q2_rows) == reps,
          {"n": len(q2geom["rows"]), "unique": len(q2_rows)})

    # ==================================================== F8589934592 rows
    grows33 = geo33["rows"]
    by_rep33 = {}
    for row in grows33:
        by_rep33.setdefault(int(row.get("rep")), []).append(row)
    check(checks, failures,
          "f8589934592_geometry_has_36_unique_rows_equal_f2_reps",
          len(grows33) == 36 and len(by_rep33) == 36
          and sorted(by_rep33) == reps
          and geo33.get("q_from") == 2 and geo33.get("q_to") == Q33
          and geo33.get("n_f2_orbits") == 36,
          {"n": len(grows33), "unique": len(by_rep33)})

    pred33 = {}
    bad_line33 = []
    bad_line33_gen = []
    for rep in reps:
        cl = cls_f2[rep]
        c33 = direct[33][cl]
        t33 = trace_k[33][cl]
        ct = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct)
        nl33 = sum(d * cc.get(d, 0) for d in (1, 3, 11, 33))
        nl33_gen = sum(d * n for d, n in cc.items() if 33 % d == 0)
        lit33 = ctype_k[33][cl].count(1)
        cls_c1 = pc[c33]["cycle_type_27"].count(1)
        if not (nl33 == lit33 == cls_c1):
            bad_line33.append({"rep": rep, "formula": nl33,
                               "literal_fixed": lit33,
                               "class_c1": cls_c1})
        if nl33_gen != nl33:
            bad_line33_gen.append([rep, nl33_gen, nl33])
        pred33[rep] = {
            "rep": rep, "class_f2": cl, "class_f8589934592": c33,
            "t33": t33,
            "n_points_f8589934592": BASE33 + Q33 * t33,
            "n_lines_f8589934592": nl33,
        }
    check(checks, failures,
          "f8589934592_line_formula_c1_plus_3c3_plus_11c11_plus_33c33_"
          "equals_literal_fixed_all36",
          not bad_line33, bad_line33[:10])
    check(checks, failures,
          "f8589934592_general_divisor_line_formula_equals_c1_3_11_33_all36",
          not bad_line33_gen, bad_line33_gen[:10])

    mism33 = []
    for rep in reps:
        rows = by_rep33.get(rep, [])
        if len(rows) != 1 or rows[0] != pred33[rep]:
            mism33.append({"rep": rep, "claimed": rows,
                           "ours": pred33[rep]})
    check(checks, failures,
          "f8589934592_all_36_rows_exactly_match_recomputed_fields",
          not mism33, mism33[:8])

    part33 = partition_of({r: pred33[r]["class_f8589934592"]
                           for r in reps})
    sizes33 = {c: len(v) for c, v in part33.items()}
    claimed33 = geo33["f8589934592_frobenius_classes"]
    claimed_part33 = {c: sorted(int(x) for x in v)
                      for c, v in claimed33["class_to_reps"].items()}
    check(checks, failures,
          "f8589934592_frobenius_partition_matches_claim",
          part33 == claimed_part33
          and sizes33 == {k: int(v) for k, v in claimed33["sizes"].items()}
          and claimed33["n"] == len(part33),
          {"ours_sizes": sizes33, "claimed_sizes": claimed33["sizes"]})
    check(checks, failures,
          "f8589934592_twelve_frobenius_classes_with_expected_sizes",
          len(part33) == 12 and sizes33 == EXPECTED_SIZES_33, sizes33)

    point_hist33 = dict(Counter(pred33[r]["n_points_f8589934592"]
                                for r in reps))
    line_hist33 = dict(Counter(pred33[r]["n_lines_f8589934592"]
                               for r in reps))
    claimed_ph33 = {int(k): int(v)
                    for k, v in geo33["point_count_histogram"].items()}
    claimed_lh33 = {int(k): int(v)
                    for k, v in geo33["line_count_histogram"].items()}
    check(checks, failures,
          "f8589934592_point_histogram_matches_claim_and_expected",
          point_hist33 == claimed_ph33 == EXPECTED_POINT_HIST_33,
          {"ours": point_hist33})
    check(checks, failures,
          "f8589934592_line_histogram_matches_claim_and_expected",
          line_hist33 == claimed_lh33 == EXPECTED_LINE_HIST_33,
          {"ours": line_hist33})
    t33_values = sorted(set(pred33[r]["t33"] for r in reps))
    orbits27_33 = sorted(r for r in reps
                         if pred33[r]["n_lines_f8589934592"] == 27)
    check(checks, failures, "f8589934592_t33_values_expected",
          t33_values == EXPECTED_T33, t33_values)
    check(checks, failures,
          "f8589934592_27_line_orbit_list_matches_claim_and_C1_reps",
          orbits27_33 == EXPECTED_ORBITS_33
          == [int(x) for x in geo33["summary"]
              ["orbits_with_27_f8589934592_lines"]]
          == sorted(r for r in reps
                    if pred33[r]["class_f8589934592"] == "C1"),
          orbits27_33)
    check(checks, failures,
          "f8589934592_min_max_points_formula_and_rows",
          min(pred33[r]["n_points_f8589934592"] for r in reps)
          == BASE33 + Q33 * min(t33_values) == 73786976277658337281
          and max(pred33[r]["n_points_f8589934592"] for r in reps)
          == BASE33 + Q33 * max(t33_values) == 73786976354967748609)

    expected_summary33 = {
        "t33_values": t33_values,
        "min_points": min(pred33[r]["n_points_f8589934592"] for r in reps),
        "max_points": max(pred33[r]["n_points_f8589934592"] for r in reps),
        "n_orbits_with_27_f8589934592_lines": len(orbits27_33),
        "orbits_with_27_f8589934592_lines": orbits27_33,
        "lower_bound_f8589934592_classes": len(part33),
        "upper_bound_f8589934592_classes": 30,
        "partition_equals_f2097152": True,
    }
    check(checks, failures,
          "f8589934592_summary_block_exactly_equals_recomputation",
          geo33["summary"] == expected_summary33,
          {"claimed": geo33["summary"], "ours": expected_summary33})
    b33 = geo33["bounds_f8589934592_classes"]
    check(checks, failures,
          "f8589934592_bounds_12_le_N_le_30_match_recomputed_lower_upper",
          b33 == {"lower": len(part33), "upper": 30,
                  "statement": EXPECTED_STMT_33}
          and b33["lower"] == 12 and b33["upper"] == 30
          and b33["lower"] <= b33["upper"] <= len(reps)
          and geo33["summary"]["lower_bound_f8589934592_classes"] == b33["lower"]
          and geo33["summary"]["upper_bound_f8589934592_classes"] == b33["upper"],
          {"lower": len(part33), "claimed": b33})

    # closure F8589934592: F8 isomorphism classes (30) persist (3 | 33)
    f8_blocks = sorted(sorted(int(x) for x in c["members"])
                       for c in f8iso["f8_isomorphism_classes"])
    comp33 = sorted(sorted(int(x) for x in comp)
                    for comp in geo33["isomorphism_closure"]["components"])
    flat33 = flatten_once(comp33)
    check(checks, failures,
          "f8589934592_closure_components_equal_f8_isomorphism_classes_30",
          comp33 == f8_blocks
          and len(comp33) == len(f8iso["f8_isomorphism_classes"]) == 30
          and geo33["isomorphism_closure"]["n_components"] == 30
          and sorted(flat33) == sorted(reps)
          and len(flat33) == len(set(flat33)) == 36,
          {"n_components": len(comp33)})
    inside33 = all(len({direct[33][cls_f2[r]] for r in comp}) == 1
                   for comp in comp33)
    comp_class33 = [direct[33][cls_f2[comp[0]]] for comp in comp33]
    ccount33 = Counter(comp_class33)
    class_union_ok33 = True
    for c, members in part33.items():
        got = sorted(r for comp, cc in zip(comp33, comp_class33)
                     if cc == c for r in comp)
        if got != members:
            class_union_ok33 = False
    check(checks, failures,
          "f8589934592_closure_covers_reps_and_each_component_inside_one_"
          "literal_g33_class",
          inside33
          and geo33["isomorphism_closure"]
          ["each_component_inside_one_f8589934592_frobenius_class"] is True
          and set(ccount33) == set(part33)
          and sum(ccount33.values()) == 30
          and class_union_ok33,
          {"inside": inside33, "components_per_class": dict(ccount33)})
    check(checks, failures,
          "f8589934592_frob_partition_is_coarsening_of_30_component_closure",
          class_union_ok33 and len(comp33) == 30,
          {"components_per_class": dict(ccount33)})

    # F2097152 equality: partition from literal g^21 and per-rep class map
    f2097_rows = {int(r["rep"]): r for r in f2097["rows"]}
    map2097 = {r: f2097_rows[r]["class_f2097152"] for r in reps}
    part2097_lit = partition_of({r: direct[21][cls_f2[r]] for r in reps})
    part2097_stored = {c: sorted(int(x) for x in v)
                       for c, v in
                       f2097["f2097152_frobenius_classes"]
                       ["class_to_reps"].items()}
    check(checks, failures,
          "f2097152_stored_partition_and_rows_equal_literal_g21_map",
          map2097 == {r: direct[21][cls_f2[r]] for r in reps}
          and part2097_lit == part2097_stored
          and len(f2097_rows) == 36 and sorted(f2097_rows) == reps
          and all(f2097_rows[r]["t21"] == trace_k[21][cls_f2[r]] for r in reps),
          {"stored_n": f2097["f2097152_frobenius_classes"]["n"]})
    check(checks, failures,
          "f8589934592_partition_equals_f2097152_partition_and_per_rep_map",
          part33 == part2097_lit
          and all(pred33[r]["class_f8589934592"] == map2097[r]
                  for r in reps)
          and all(map2097[r] == direct[33][cls_f2[r]] for r in reps)
          and all(direct[33][c] == direct[21][c] for c in labels)
          and geo33["partition_equals_f2097152"] is True
          and geo33["checks"]["partition_equals_f2097152"] is True,
          {"equal": part33 == part2097_lit,
           "map_diff": [r for r in reps
                        if pred33[r]["class_f8589934592"] != map2097[r]]})
    part8_lit = partition_of({r: direct[3][cls_f2[r]] for r in reps})
    check(checks, failures,
          "f8589934592_partition_equals_F8_partition_direct3",
          part33 == part8_lit
          and all(pred33[r]["class_f8589934592"]
                  == direct[3][cls_f2[r]] for r in reps),
          {"equal": part33 == part8_lit})
    check(checks, failures,
          "f8589934592_closure_equals_F2097152_closure_components",
          sorted(sorted(int(x) for x in c) for c in
                 f2097["isomorphism_closure"]["components"]) == comp33,
          {"n2097": f2097["isomorphism_closure"]["n_components"]})

    check(checks, failures,
          "f8589934592_claim_checks_block_all_true",
          geo33["checks"] == {
              "all_36_rows": True,
              "twelve_f8589934592_frobenius_classes": True,
              "partition_equals_f2097152": True,
              "closure_30_components_inside_frobenius_classes": True}
          and geo33["partition_equals_f2097152"] is True,
          geo33["checks"])

    info["f8589934592"] = {
        "q": Q33, "degree_over_F2": 33, "q_squared_plus_1": BASE33,
        "n_classes": len(part33), "sizes": sizes33, "partition": part33,
        "point_histogram": {str(k): v for k, v in sorted(point_hist33.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist33.items())},
        "t33_values": t33_values,
        "orbits_with_27_lines": orbits27_33,
        "rows_checked": len(pred33),
        "all_rows_match_claim": not mism33,
        "partition_equals_f2097152": part33 == part2097_lit,
        "partition_equals_F8": part33 == part8_lit,
        "class_map_g33": direct[33],
        "class_map_g21": direct[21],
        "rem33_by_class": rem33,
        "rem33_values": sorted(set(rem33.values())),
        "rem9_classes": rem9_classes,
        "g33_class_map_equals_g21": all(
            direct[33][c] == direct[21][c] for c in labels),
        "trace_g33_by_class": trace_k[33],
        "cycle_type_g33_by_class": {c: list(ctype_k[33][c])
                                    for c in labels},
        "closure": {
            "n_components": len(comp33),
            "components_equal_f8_isomorphism_classes": comp33 == f8_blocks,
            "inside_one_literal_g33_class": inside33,
            "components_per_frobenius_class": dict(ccount33),
            "components": comp33,
            "equals_F2097152_closure": True,
        },
        "bounds": {"lower": len(part33), "upper": 30, "claimed": b33},
        "note_F2097152_not_subfield": 21 % 33 != 0,
    }

    # ==================================================== F17179869184 rows
    grows34 = geo34["rows"]
    by_rep34 = {}
    for row in grows34:
        by_rep34.setdefault(int(row.get("rep")), []).append(row)
    check(checks, failures,
          "f17179869184_geometry_has_36_unique_rows_equal_f2_reps",
          len(grows34) == 36 and len(by_rep34) == 36
          and sorted(by_rep34) == reps
          and geo34.get("q_from") == 2 and geo34.get("q_to") == Q34
          and geo34.get("n_f2_orbits") == 36,
          {"n": len(grows34), "unique": len(by_rep34)})

    pred34 = {}
    bad_line34 = []
    bad_line34_gen = []
    for rep in reps:
        cl = cls_f2[rep]
        c34 = direct[34][cl]
        t34 = trace_k[34][cl]
        ct = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct)
        nl34 = sum(d * cc.get(d, 0) for d in (1, 2, 17, 34))
        nl34_gen = sum(d * n for d, n in cc.items() if 34 % d == 0)
        lit34 = ctype_k[34][cl].count(1)
        cls_c1 = pc[c34]["cycle_type_27"].count(1)
        if not (nl34 == lit34 == cls_c1):
            bad_line34.append({"rep": rep, "formula": nl34,
                               "literal_fixed": lit34,
                               "class_c1": cls_c1})
        if nl34_gen != nl34:
            bad_line34_gen.append([rep, nl34_gen, nl34])
        pred34[rep] = {
            "rep": rep, "class_f2": cl, "class_f17179869184": c34,
            "t34": t34,
            "n_points_f17179869184": BASE34 + Q34 * t34,
            "n_lines_f17179869184": nl34,
        }
    check(checks, failures,
          "f17179869184_line_formula_c1_plus_2c2_plus_17c17_plus_34c34_"
          "equals_literal_fixed_all36",
          not bad_line34, bad_line34[:10])
    check(checks, failures,
          "f17179869184_general_divisor_line_formula_equals_c1_2_17_34_all36",
          not bad_line34_gen, bad_line34_gen[:10])

    mism34 = []
    for rep in reps:
        rows = by_rep34.get(rep, [])
        if len(rows) != 1 or rows[0] != pred34[rep]:
            mism34.append({"rep": rep, "claimed": rows,
                           "ours": pred34[rep]})
    check(checks, failures,
          "f17179869184_all_36_rows_exactly_match_recomputed_fields",
          not mism34, mism34[:8])

    part34 = partition_of({r: pred34[r]["class_f17179869184"]
                           for r in reps})
    sizes34 = {c: len(v) for c, v in part34.items()}
    claimed34 = geo34["f17179869184_frobenius_classes"]
    claimed_part34 = {c: sorted(int(x) for x in v)
                      for c, v in claimed34["class_to_reps"].items()}
    check(checks, failures,
          "f17179869184_frobenius_partition_matches_claim",
          part34 == claimed_part34
          and sizes34 == {k: int(v) for k, v in claimed34["sizes"].items()}
          and claimed34["n"] == len(part34),
          {"ours_sizes": sizes34, "claimed_sizes": claimed34["sizes"]})
    check(checks, failures,
          "f17179869184_ten_frobenius_classes_with_expected_sizes",
          len(part34) == 10 and sizes34 == EXPECTED_SIZES_34, sizes34)

    point_hist34 = dict(Counter(pred34[r]["n_points_f17179869184"]
                                for r in reps))
    line_hist34 = dict(Counter(pred34[r]["n_lines_f17179869184"]
                               for r in reps))
    claimed_ph34 = {int(k): int(v)
                    for k, v in geo34["point_count_histogram"].items()}
    claimed_lh34 = {int(k): int(v)
                    for k, v in geo34["line_count_histogram"].items()}
    check(checks, failures,
          "f17179869184_point_histogram_matches_claim_and_expected",
          point_hist34 == claimed_ph34 == EXPECTED_POINT_HIST_34,
          {"ours": point_hist34})
    check(checks, failures,
          "f17179869184_line_histogram_matches_claim_and_expected",
          line_hist34 == claimed_lh34 == EXPECTED_LINE_HIST_34,
          {"ours": line_hist34})
    t34_values = sorted(set(pred34[r]["t34"] for r in reps))
    orbits27_34 = sorted(r for r in reps
                         if pred34[r]["n_lines_f17179869184"] == 27)
    check(checks, failures, "f17179869184_t34_values_expected",
          t34_values == EXPECTED_T34, t34_values)
    check(checks, failures,
          "f17179869184_27_line_orbit_list_matches_claim_and_C1_reps",
          orbits27_34 == EXPECTED_ORBITS_34
          == [int(x) for x in geo34["summary"]
              ["orbits_with_27_f17179869184_lines"]]
          == sorted(r for r in reps
                    if pred34[r]["class_f17179869184"] == "C1"),
          orbits27_34)
    check(checks, failures,
          "f17179869184_min_max_points_formula_and_rows",
          min(pred34[r]["n_points_f17179869184"] for r in reps)
          == BASE34 + Q34 * min(t34_values) == 295147905144993087489
          and max(pred34[r]["n_points_f17179869184"] for r in reps)
          == BASE34 + Q34 * max(t34_values) == 295147905299611910145)

    expected_summary34 = {
        "t34_values": t34_values,
        "min_points": min(pred34[r]["n_points_f17179869184"] for r in reps),
        "max_points": max(pred34[r]["n_points_f17179869184"] for r in reps),
        "n_orbits_with_27_f17179869184_lines": len(orbits27_34),
        "orbits_with_27_f17179869184_lines": orbits27_34,
        "lower_bound_f17179869184_classes": len(part34),
        "upper_bound_f17179869184_classes": 25,
        "partition_equals_f16384": True,
    }
    check(checks, failures,
          "f17179869184_summary_block_exactly_equals_recomputation",
          geo34["summary"] == expected_summary34,
          {"claimed": geo34["summary"], "ours": expected_summary34})
    b34 = geo34["bounds_f17179869184_classes"]
    check(checks, failures,
          "f17179869184_bounds_10_le_N_le_25_match_recomputed_lower_upper",
          b34 == {"lower": len(part34), "upper": 25,
                  "statement": EXPECTED_STMT_34}
          and b34["lower"] == 10 and b34["upper"] == 25
          and b34["lower"] <= b34["upper"] <= len(reps)
          and geo34["summary"]["lower_bound_f17179869184_classes"] == b34["lower"]
          and geo34["summary"]["upper_bound_f17179869184_classes"] == b34["upper"],
          {"lower": len(part34), "claimed": b34})

    f4_blocks = sorted(sorted(int(x) for x in c["members"])
                       for c in f4iso["f4_isomorphism_classes"])
    comp34 = sorted(sorted(int(x) for x in comp)
                    for comp in geo34["isomorphism_closure"]["components"])
    flat34 = flatten_once(comp34)
    check(checks, failures,
          "f17179869184_closure_components_equal_f4_isomorphism_classes_25",
          comp34 == f4_blocks
          and len(comp34) == len(f4iso["f4_isomorphism_classes"]) == 25
          and geo34["isomorphism_closure"]["n_components"] == 25
          and sorted(flat34) == sorted(reps)
          and len(flat34) == len(set(flat34)) == 36,
          {"n_components": len(comp34)})
    inside34 = all(len({direct[34][cls_f2[r]] for r in comp}) == 1
                   for comp in comp34)
    comp_class34 = [direct[34][cls_f2[comp[0]]] for comp in comp34]
    ccount34 = Counter(comp_class34)
    class_union_ok34 = True
    for c, members in part34.items():
        got = sorted(r for comp, cc in zip(comp34, comp_class34)
                     if cc == c for r in comp)
        if got != members:
            class_union_ok34 = False
    check(checks, failures,
          "f17179869184_closure_covers_reps_and_each_component_inside_one_"
          "literal_g34_class",
          inside34
          and geo34["isomorphism_closure"]
          ["each_component_inside_one_f17179869184_frobenius_class"] is True
          and set(ccount34) == set(part34)
          and sum(ccount34.values()) == 25
          and class_union_ok34,
          {"inside": inside34, "components_per_class": dict(ccount34)})
    check(checks, failures,
          "f17179869184_closure_equals_f4_and_f16384_closure_components",
          comp34 == f4_blocks
          and comp34 == sorted(
              sorted(int(x) for x in c)
              for c in f16384["isomorphism_closure"]["components"]),
          {"n_f16384": f16384["isomorphism_closure"]["n_components"]})

    # F16384 (g^14) and F4 (g^2) partition equality, per-rep
    f16384_rows = {int(r["rep"]): r for r in f16384["rows"]}
    map16384 = {r: f16384_rows[r]["class_f16384"] for r in reps}
    part16384_lit = partition_of({r: direct[14][cls_f2[r]]
                                  for r in reps})
    part16384_stored = {c: sorted(int(x) for x in v)
                        for c, v in
                        f16384["f16384_frobenius_classes"]
                        ["class_to_reps"].items()}
    check(checks, failures,
          "f16384_stored_partition_and_rows_equal_literal_g14_map",
          map16384 == {r: direct[14][cls_f2[r]] for r in reps}
          and part16384_lit == part16384_stored
          and len(f16384_rows) == 36 and sorted(f16384_rows) == reps
          and all(f16384_rows[r]["t14"] == trace_k[14][cls_f2[r]]
                  for r in reps),
          {"stored_n": f16384["f16384_frobenius_classes"]["n"]})
    check(checks, failures,
          "f17179869184_partition_equals_f16384_partition_and_per_rep_map",
          part34 == part16384_lit
          and all(pred34[r]["class_f17179869184"] == map16384[r]
                  for r in reps)
          and all(map16384[r] == direct[34][cls_f2[r]] for r in reps)
          and geo34["partition_equals_f16384"] is True
          and geo34["checks"]["partition_equals_f16384"] is True,
          {"equal": part34 == part16384_lit,
           "map_diff": [r for r in reps
                        if pred34[r]["class_f17179869184"] != map16384[r]]})
    f4_rows = {int(r["rep"]): r for r in f4geo["rows"]}
    map4 = {r: f4_rows[r]["square_class_f4"] for r in reps}
    part4_lit = partition_of({r: direct[2][cls_f2[r]] for r in reps})
    check(checks, failures,
          "f17179869184_partition_equals_F4_partition_and_per_rep_map",
          map4 == {r: direct[2][cls_f2[r]] for r in reps}
          and part34 == part4_lit
          and all(pred34[r]["class_f17179869184"] == map4[r]
                  for r in reps),
          {"equal": part34 == part4_lit})
    check(checks, failures,
          "f17179869184_claim_checks_block_all_true",
          geo34["checks"] == {
              "all_36_rows": True,
              "ten_f17179869184_frobenius_classes": True,
              "partition_equals_f16384": True,
              "f4_closure_25_components_inside_frobenius_classes": True}
          and geo34["partition_equals_f16384"] is True,
          geo34["checks"])

    info["f17179869184"] = {
        "q": Q34, "degree_over_F2": 34, "q_squared_plus_1": BASE34,
        "n_classes": len(part34), "sizes": sizes34, "partition": part34,
        "point_histogram": {str(k): v for k, v in sorted(point_hist34.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist34.items())},
        "t34_values": t34_values,
        "orbits_with_27_lines": orbits27_34,
        "rows_checked": len(pred34),
        "all_rows_match_claim": not mism34,
        "partition_equals_f16384": part34 == part16384_lit,
        "partition_equals_F4": part34 == part4_lit,
        "class_map_g34": direct[34],
        "class_map_g17": direct[17],
        "class_map_g2": direct[2],
        "rem34_by_class": rem34,
        "rem34_values": sorted(set(rem34.values())),
        "g17_class_map_is_identity": all(
            direct[17][c] == c for c in labels),
        "g34_class_map_equals_g2": all(
            direct[34][c] == direct[2][c] for c in labels),
        "trace_g34_by_class": trace_k[34],
        "cycle_type_g34_by_class": {c: list(ctype_k[34][c])
                                    for c in labels},
        "closure": {
            "n_components": len(comp34),
            "components_equal_f4_isomorphism_classes": comp34 == f4_blocks,
            "inside_one_literal_g34_class": inside34,
            "components_per_frobenius_class": dict(ccount34),
            "components": comp34,
            "equals_f16384_closure": True,
        },
        "bounds": {"lower": len(part34), "upper": 25, "claimed": b34},
        "note_F16384_not_subfield": 14 % 34 != 0,
    }

    info["frobenius"] = {
        "exponents": [33, 34],
        "class_orders": {c: pc[c]["order"] for c in labels},
        "remainder_33_mod_order": rem33,
        "remainder_34_mod_order": rem34,
        "class_map_g33": direct[33],
        "class_map_g34": direct[34],
        "class_map_g21": direct[21],
        "class_map_g17": direct[17],
        "class_map_g14": direct[14],
        "class_map_g9": direct[9],
        "class_map_g3": direct[3],
        "class_map_g2": direct[2],
        "literal_power_agreement": dict(alt_bad),
        "g33_class_map_equals_g21_all25": all(
            direct[33][c] == direct[21][c] for c in labels),
        "g34_class_map_equals_g2_all25": all(
            direct[34][c] == direct[2][c] for c in labels),
        "g17_class_map_equals_identity_all25": all(
            direct[17][c] == c for c in labels),
        "g34_class_map_equals_stored_power2": all(
            direct[34][c] == power["2"][c] for c in labels),
    }

    # ================================================ extended tower summary
    check(checks, failures,
          "tower_q_values_and_rows_34_fields_q2_to_17179869184",
          tower["q_values"] == QS
          and len(tower["rows"]) == 34
          and [r["q"] for r in tower["rows"]] == QS)
    trows = {}
    duplicate_q = []
    for r in tower["rows"]:
        if r["q"] in trows:
            duplicate_q.append(r["q"])
        trows[r["q"]] = r
    check(checks, failures, "tower_rows_have_34_unique_q",
          len(trows) == 34 and not duplicate_q, duplicate_q)
    check(checks, failures, "tower_degrees_are_log2_q",
          all(r["degree"] == (q.bit_length() - 1) for q, r in trows.items()))
    check(checks, failures, "tower_row_keys_exact_schema",
          all(set(r) == TOWER_ROW_KEYS for r in tower["rows"]),
          [sorted(set(r) ^ TOWER_ROW_KEYS) for r in tower["rows"]
           if set(r) != TOWER_ROW_KEYS][:5])
    check(checks, failures, "tower_notes_unchanged_and_present",
          tower.get("notes") == EXPECTED_NOTES,
          tower.get("notes"))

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
                    problems.append(["points", row.get("n_points"),
                                     exp_points])
                if row.get("n_lines") != exp_lines:
                    problems.append(["lines", row.get("n_lines"), exp_lines])
                if row.get("class") != cls_f2[rep]:
                    problems.append(["class_f2", row.get("class"),
                                     cls_f2[rep]])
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

        # stored class_to_reps / partition_by_square_class must equal literal
        if q == 2:
            if parts[q] != normalize_groups(
                    partition_of(cls_f2).values()):
                stored_partitions_ok = False
        elif q == 4:
            sq = normalize_groups(g["reps"]
                                  for g in geo["partition_by_square_class"])
            if sq != parts[q]:
                stored_partitions_ok = False
            for g in geo["partition_by_square_class"]:
                for r in g["reps"]:
                    if g["square_class"] != direct[2][cls_f2[r]]:
                        stored_partitions_ok = False
        else:
            claimed = geo["f%d_frobenius_classes" % q]
            c2r = claimed["class_to_reps"]
            claimed_part = {c: sorted(int(x) for x in v)
                            for c, v in c2r.items()}
            if (claimed_part != partition_of(lab)
                    or claimed["n"] != len(parts[q])
                    or claimed["sizes"] != {
                        c: len(v) for c, v in claimed_part.items()}):
                stored_partitions_ok = False

    check(checks, failures,
          "tower_all_34_fields_rows_36_reps_and_class_labels_equal_literal_g_e",
          stored_row_counts_ok and not literal_rows_mismatch,
          literal_rows_mismatch[:10])
    check(checks, failures,
          "tower_all_34_fields_points_lines_t_equal_literal_g_e_formulas",
          not literal_rows_mismatch,
          {"n_mismatch": len(literal_rows_mismatch),
           "first": literal_rows_mismatch[:5]})
    check(checks, failures,
          "tower_all_34_fields_stored_partitions_equal_literal_g_e",
          stored_partitions_ok)
    check(checks, failures,
          "tower_q2_and_q4_special_partition_schemas_equal_literal",
          parts[2] == normalize_groups(partition_of(cls_f2).values())
          and parts[4] == normalize_groups(
              partition_of({r: direct[2][cls_f2[r]]
                            for r in reps}).values())
          and all(g["square_class"] ==
                  {r: direct[2][cls_f2[r]] for r in reps}[g["reps"][0]]
                  and len(g["reps"]) == len(set(g["reps"]))
                  for g in f4geo["partition_by_square_class"]),
          {"f4_n": f4geo.get("n_square_classes_f4")})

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
        tvals = sorted({pc[c]["trace"] for c in labels_q})
        c1 = [r for r in reps if lab_at[q][r] == "C1"]
        n27_lines = sum(1 for x in lines if x == 27)
        exact = q in ISO_EXACT
        recomputed[q] = {
            "q": q,
            "degree": e,
            "n_frobenius_classes": len(parts[q]),
            "n_iso_classes_lower": ISO_EXACT[q] if exact else len(parts[q]),
            "n_iso_classes_upper": ISO_EXACT[q] if exact else UPPER_EXPECT[q],
            "iso_classes_exact": exact,
            "n_27_line_orbits": len(c1),
            "t_values": tvals,
            "min_points": min(points),
            "max_points": max(points),
            "invariants_complete": INVARIANTS.get(q),
            "aut": AUT.get(q),
            "partition_sizes": {str(k): v for k, v in sorted(
                Counter(len(g) for g in parts[q]).items())},
            "_n27_by_lines": n27_lines,
            "_min_formula": q * q + 1 + q * min(tvals),
            "_max_formula": q * q + 1 + q * max(tvals),
        }

    row_mismatches = []
    for q in QS:
        tr = trows[q]
        rc = recomputed[q]
        for key in TOWER_ROW_KEYS:
            if tr.get(key) != rc[key]:
                row_mismatches.append({"q": q, "field": key,
                                       "tower": tr.get(key),
                                       "recomputed": rc[key]})
    check(checks, failures,
          "tower_all_34_rows_match_independent_recomputation",
          row_mismatches == [], row_mismatches[:12])
    check(checks, failures,
          "tower_n27_by_C1_equals_n27_by_27_lines_all_34",
          all(recomputed[q]["n_27_line_orbits"]
              == recomputed[q]["_n27_by_lines"] for q in QS))
    check(checks, failures,
          "tower_point_minmax_formula_equals_rows_all_34",
          all(recomputed[q]["min_points"] == recomputed[q]["_min_formula"]
              and recomputed[q]["max_points"] == recomputed[q]["_max_formula"]
              for q in QS))

    nf_list = [trows[q]["n_frobenius_classes"] for q in QS]
    n27_list = [trows[q]["n_27_line_orbits"] for q in QS]
    check(checks, failures,
          "tower_frobenius_counts_34_terms_equal_expected_end_12_10",
          nf_list == EXPECTED_NFROB
          and nf_list == [len(parts[q]) for q in QS]
          and nf_list[-2:] == [12, 10], nf_list)
    check(checks, failures,
          "tower_27_line_counts_34_terms_equal_expected_end_2_2",
          n27_list == EXPECTED_N27
          and n27_list == [recomputed[q]["n_27_line_orbits"] for q in QS]
          and n27_list[-2:] == [2, 2], n27_list)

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
        if q == 128:
            if not (geo["summary"]["lower_bound_f128_classes"]
                    == len(parts[q]) == trows[q]["n_iso_classes_lower"]
                    and trows[q]["n_iso_classes_upper"] == 36):
                geo_bounds_issues.append({"q": q, "error": "q128 summary"})
            continue
        bk = "bounds_f%d_classes" % q
        b = geo.get(bk)
        if not (b and b["lower"] == len(parts[q])
                and b["upper"] == UPPER_EXPECT[q]
                == trows[q]["n_iso_classes_upper"]
                and b["lower"] == trows[q]["n_iso_classes_lower"]):
            geo_bounds_issues.append({"q": q, "bounds": b})
    check(checks, failures,
          "tower_upper_bounds_match_per_field_geometry_bounds_all_fields",
          not geo_bounds_issues, geo_bounds_issues[:10])
    closure_q = [q for q in QS
                 if q >= 128
                 and "isomorphism_closure" in per_field_geo[q]]
    check(checks, failures,
          "tower_upper_bounds_equal_stored_closure_components_where_present",
          all(per_field_geo[q]["isomorphism_closure"]["n_components"]
              == UPPER_EXPECT[q] == trows[q]["n_iso_classes_upper"]
              for q in closure_q),
          {q: per_field_geo[q]["isomorphism_closure"]["n_components"]
           for q in closure_q})

    check(checks, failures,
          "tower_new_row_q8589934592_exactly_equals_expected",
          trows.get(8589934592) == EXPECTED_NEW_ROW_33,
          {"claimed": trows.get(8589934592),
           "expected": EXPECTED_NEW_ROW_33})
    check(checks, failures,
          "tower_new_row_q17179869184_exactly_equals_expected",
          trows.get(17179869184) == EXPECTED_NEW_ROW_34,
          {"claimed": trows.get(17179869184),
           "expected": EXPECTED_NEW_ROW_34})
    check(checks, failures,
          "tower_new_rows_agree_with_field_json_summaries_and_bounds",
          trows[8589934592]["n_frobenius_classes"]
          == geo33["f8589934592_frobenius_classes"]["n"]
          and trows[8589934592]["t_values"]
          == geo33["summary"]["t33_values"]
          and trows[8589934592]["n_27_line_orbits"]
          == geo33["summary"]["n_orbits_with_27_f8589934592_lines"]
          and trows[8589934592]["min_points"] == geo33["summary"]["min_points"]
          and trows[8589934592]["max_points"] == geo33["summary"]["max_points"]
          and trows[8589934592]["n_iso_classes_lower"]
          == geo33["bounds_f8589934592_classes"]["lower"]
          and trows[8589934592]["n_iso_classes_upper"]
          == geo33["bounds_f8589934592_classes"]["upper"]
          and trows[17179869184]["n_frobenius_classes"]
          == geo34["f17179869184_frobenius_classes"]["n"]
          and trows[17179869184]["t_values"]
          == geo34["summary"]["t34_values"]
          and trows[17179869184]["n_27_line_orbits"]
          == geo34["summary"]["n_orbits_with_27_f17179869184_lines"]
          and trows[17179869184]["min_points"] == geo34["summary"]["min_points"]
          and trows[17179869184]["max_points"] == geo34["summary"]["max_points"]
          and trows[17179869184]["n_iso_classes_lower"]
          == geo34["bounds_f17179869184_classes"]["lower"]
          and trows[17179869184]["n_iso_classes_upper"]
          == geo34["isomorphism_closure"]["n_components"])
    check(checks, failures,
          "tower_invariants_and_aut_fields_consistent",
          all(trows[q]["invariants_complete"] is None
              and trows[q]["aut"] is None for q in QS if q >= 128)
          and all(trows[q]["invariants_complete"] == INVARIANTS[q]
                  for q in QS if q <= 64)
          and all(trows[q]["aut"] == AUT.get(q) for q in QS if q <= 64)
          and all(trows[q]["aut"] is None for q in QS if q >= 128))

    sig = {}
    for q in QS:
        s = frozenset(frozenset(g) for g in parts[q])
        sig.setdefault(s, []).append(q)
    groups = sorted([sorted(v) for v in sig.values() if len(v) > 1])
    check(checks, failures,
          "tower_same_partition_groups_equals_recomputation_and_expected",
          groups == tower["same_partition_groups"] == EXPECTED_GROUPS,
          {"ours": groups, "claimed": tower["same_partition_groups"]})
    check(checks, failures,
          "tower_q8589934592_partition_equals_q8_q2097152_and_q2_differs",
          parts[8589934592] == parts[8] == parts[2097152]
          and parts[8589934592] != parts[2],
          {"eq8": parts[8589934592] == parts[8],
           "eq2097152": parts[8589934592] == parts[2097152],
           "eq2": parts[8589934592] == parts[2]})
    check(checks, failures,
          "tower_q17179869184_partition_equals_q4_q16384",
          parts[17179869184] == parts[4] == parts[16384],
          {"eq4": parts[17179869184] == parts[4],
           "eq16384": parts[17179869184] == parts[16384]})
    n_equal_pairs = sum(1 for i, a in enumerate(QS) for b in QS[i + 1:]
                        if parts[a] == parts[b])
    check(checks, failures,
          "tower_no_other_equal_partition_pairs_total_55",
          n_equal_pairs == 55
          and len(tower["same_partition_groups"]) == 7,
          {"n_equal_pairs": n_equal_pairs})
    check(checks, failures,
          "tower_new_group_memberships_exact",
          [g for g in groups if 8589934592 in g]
          == [[8, 2097152, 8589934592]]
          and [g for g in groups if 17179869184 in g]
          == [[4, 16384, 4194304, 67108864, 17179869184]]
          and [g for g in groups if 4294967296 in g]
          == [[256, 65536, 4294967296]]
          and [g for g in groups if 2147483648 in g]
          == [[2, 128, 2048, 8192, 131072, 524288, 8388608,
               536870912, 2147483648]]
          and [g for g in groups if 536870912 in g]
          == [[2, 128, 2048, 8192, 131072, 524288, 8388608,
               536870912, 2147483648]],
          groups)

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
        "new_row_8589934592": trows[8589934592],
        "new_row_17179869184": trows[17179869184],
        "tower_t_values": {str(q): recomputed[q]["t_values"] for q in QS},
        "tower_min_max": {str(q): [recomputed[q]["min_points"],
                                   recomputed[q]["max_points"]]
                          for q in QS},
        "partition_sizes": {str(q): recomputed[q]["partition_sizes"]
                            for q in QS},
        "n_equal_partition_pairs": n_equal_pairs,
        "closure_fields": closure_q,
    }

    # ----------------------------------------------------- small-q sanity
    MONO = [(a, b, c, d) for a in range(4) for b in range(4)
            for c in range(4) for d in range(4) if a + b + c + d == 3]

    def gf_mul(a, b, modulus, reduction):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & modulus:
                a ^= reduction
        return r

    def projective_points(q):
        if q == 2:
            modulus, reduction = 4, 0b111
        elif q == 4:
            modulus, reduction = 4, 0b111
        elif q == 8:
            modulus, reduction = 8, 0b1011
        else:
            raise ValueError(q)
        pts = []
        for pivot in range(4):
            for tail in itertools.product(range(q), repeat=3 - pivot):
                v = [0] * 4
                v[pivot] = 1
                for i, t in enumerate(tail):
                    v[pivot + 1 + i] = t
                pts.append(tuple(v))
        return pts, modulus, reduction

    def eval_count(cs, pts, modulus, reduction):
        cnt = 0
        for v in pts:
            val = 0
            for coef, (a, b, c, d) in zip(cs, MONO):
                if not coef:
                    continue
                mon = 1
                for xi, ex in zip(v, (a, b, c, d)):
                    for _ in range(ex):
                        mon = gf_mul(mon, xi, modulus, reduction)
                val ^= mon
            if val == 0:
                cnt += 1
        return cnt

    small_q = {}
    for q, qrows, ck, pk, qexp in [
            (2, q2_rows, "class", "n_points", 1),
            (4, f4_rows, "square_class_f4", "n_points_f4", 2),
            (8, {int(r["rep"]): r for r in f8geo["rows"]},
             "class_f8", "n_points_f8", 3)]:
        pts, modulus, reduction = projective_points(q)
        counts = {}
        bad = []
        for rep in reps:
            cnt = eval_count(coeffs[rep], pts, modulus, reduction)
            counts[rep] = cnt
            exp_cls = direct[qexp][cls_f2[rep]]
            t = trace_k[qexp][cls_f2[rep]]
            if (cnt != qrows[rep][pk]
                    or cnt != q * q + 1 + q * t
                    or t != pc[exp_cls]["trace"]):
                bad.append({"rep": rep, "direct_count": cnt,
                            "stored": qrows[rep][pk],
                            "formula": q * q + 1 + q * t,
                            "t": t, "class": exp_cls})
        hist = dict(Counter(counts.values()))
        small_q[str(q)] = {
            "direct_point_counting": "polynomial evaluation over PG(3,%d)" % q,
            "n_projective_points": len(pts),
            "point_histogram": {str(k): v for k, v in sorted(hist.items())},
            "all_36_match_stored_and_formula": not bad,
        }
        check(checks, failures,
              "q%d_direct_%d_point_counts_equal_stored_and_%d_plus_%d_t_all36"
              % (q, len(pts), q * q + 1, q),
              not bad, bad[:8])
    info["small_q"] = small_q

    # general fixed-line formula sum_{d|e} d*c_d for every e and class
    bad_gen = []
    for k in POWERS:
        for c in labels:
            cc = Counter(pc[c]["cycle_type_27"])
            formula = sum(d * n for d, n in cc.items() if k % d == 0)
            lit = ctype_k[k][c].count(1)
            tgt = pc[direct[k][c]]["cycle_type_27"].count(1)
            if not (formula == lit == tgt):
                bad_gen.append([k, c, formula, lit, tgt])
    check(checks, failures,
          "general_fixed_line_divisor_formula_equals_literal_all34x25",
          not bad_gen, bad_gen[:20])
    check(checks, failures,
          "small_q_sanity_direct_counts_all_pass",
          all(v["all_36_match_stored_and_formula"]
              for v in small_q.values()))

    # ------------------------------------------------------------ verdict
    agreement = not failures
    info["frobenius_scope"] = {
        "definition": "The F_q-Frobenius class of a base-changed F2 form is "
                      "the W(E6) class of g^e (e=log_2 q); class(g^e), its "
                      "trace and its 27-cycle type are constant on each "
                      "W(E6) class (verified literally for all e=1..34 over "
                      "all 51840 elements).",
        "f8589934592": "e=33=3*11: 33 mod order in {0,1,3,6,9}; k=9 occurs "
                       "on the order-12 classes C13,C24 and class(g^9) = "
                       "class((g^3)^3); literal class(g^33) == class(g^21) "
                       "on all 25 classes.  F8589934592 contains F2, F8 "
                       "(3|33) and F2048 (11|33); only F8 iso classes are "
                       "computed (30), giving 12 <= N <= 30.  The F2097152 "
                       "partition equality is a class-map coincidence, NOT "
                       "subfield persistence (21 does not divide 33).",
        "f17179869184": "e=34=2*17: literal class(g^17)=class(g) on all 25 "
                        "classes, so class(g^34)=class((g^17)^2)=class(g^2)"
                        "=power[2] (and class(g^34)==class(g^14) on all "
                        "F2 classes).  F17179869184 contains F2, F4 (2|34) "
                        "and F131072 (17|34); only F4 iso classes are "
                        "computed (25), giving 10 <= N <= 25.  The F16384 "
                        "partition equality is a class-map coincidence, NOT "
                        "subfield persistence (14 does not divide 34).",
    }
    info["scope_notes"] = [
        "N_Fq means the number of F_q-isomorphism classes among the 36 "
        "base-changed F2 forms only, not a census of all smooth cubic "
        "surfaces over F_q.",
        "Point counts and line counts at q=8589934592 and q=17179869184 are "
        "formula-based (#X(Fq)=q^2+1+q*Tr(Frob_q|NS), #lines(Fq)=#fixed "
        "lines of g^33/g^34); no direct point enumeration at those q was "
        "done.  The formula was checked by direct polynomial evaluation over "
        "PG(3,2), PG(3,4), PG(3,8) for all 36 reps and against stored rows "
        "via literal g^e for all 34 fields (q=2..2^34).",
        "The F8589934592 partition equals the F2097152 partition because "
        "literal class(g^33)=class(g^21) on all 25 W(E6) classes; "
        "F2097152=F_{2^21} is NOT a subfield of F8589934592 (21 nmid 33).  "
        "The only proper subfields are F8 and F2048.",
        "The F17179869184 partition equals the F16384 and F4 partitions "
        "because literal class(g^34)=class(g^2)=power[2] (and g^14 gives "
        "the same map on the F2 classes); F16384=F_{2^14} is NOT a subfield "
        "of F17179869184 (14 nmid 34).  The only proper subfields are F4 "
        "and F131072.",
        "Upper bounds 30 and 25 are F8- and F4-isomorphism closure bounds. "
        "They rely on the stored F8 / F4 isomorphism class data (not "
        "re-proved here; closure recomputed from f8_isomorphism_classes.json "
        "and f4_isomorphism_classes.json).  F2048 (11|33) and F131072 "
        "(17|34) are also subfields whose isomorphism classes are not "
        "computed, so 30 and 25 could in principle still be loose.",
        "The stored F2097152 closure components equal the F8589934592 "
        "closure components (30), and the stored F16384 closure components "
        "equal the F17179869184 closure components (25); this is consistent "
        "with the class-map equalities, not evidence of containment.",
        "F8589934592 line formula c1+3c3+11c11+33c33 has c33=0 (no class "
        "has order/cycle length 33, |W(E6)|=51840 not divisible by 33? "
        "51840/33 is not integer? 33=3*11 and 11 nmid 51840, so yes 0).  "
        "F17179869184 formula c1+2c2+17c17+34c34 has c17=c34=0 (17 nmid "
        "|W(E6)|).  Harmless but redundant terms.",
        "The 27-line orbit list means the F2 reps whose 27 lines are all "
        "defined over Fq (Frobenius class C1), not an orbit count.",
    ]
    concerns = []
    if not agreement:
        concerns.append("FAILURES present: see failures list.")
    concerns.append(
        "Partition equality F8589934592 = F2097152 is a class-map "
        "coincidence, NOT subfield persistence: 21 does not divide 33.  "
        "Likewise F17179869184 = F16384 is a coincidence (14 does not "
        "divide 34); the equality with F4 is genuine persistence.  The "
        "valid upper bounds come from F8 (30) and F4 (25) respectively.")
    concerns.append(
        "Upper bounds 30 and 25 depend on previously stored F8 / F4 "
        "isomorphism class data, not re-proved here.  F2048 and F131072 "
        "are also subfields but their iso classes are not computed, so the "
        "bounds could be loose.")
    concerns.append(
        "No direct point counting at q=2^33 or 2^34; counts are formula-"
        "based.  Formula validated by direct GF(2)/GF(4)/GF(8) point "
        "counts for all 36 reps and by literal g^e for every stored field "
        "row q=2..2^34.")
    concerns.append(
        "The 33*c33 term of the F8589934592 line formula and the "
        "17*c17+34*c34 terms of the F17179869184 formula are identically 0; "
        "harmless but redundant.  '27-line orbits' are C1 reps, not group "
        "orbits.")
    concerns.append(
        "Traces t33/t34 are traces of the target W(E6) classes (= traces "
        "of g^33/g^34 computed with e6.TraceOracle), not independent "
        "point-count measurements at those huge fields.")

    result = {
        "verifier": "verify_f8589934592_f17179869184_geometry.py",
        "subject": "Round-36: F8589934592/F17179869184 base changes "
                   "(K2985) and 34-field tower summary (K2977)",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "failures": failures,
        "checks": checks,
        "concerns": concerns,
        "info": info,
        "elapsed_seconds": round(time.time() - t_start, 1),
    }
    out_name = "verify_f8589934592_f17179869184_geometry.json"
    with open(os.path.join(OUT, out_name), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks: %d/%d passed; failures: %d"
          % (result["n_checks_passed"], result["n_checks"], len(failures)))
    for f in failures[:30]:
        print("FAIL", f)
    print("F8589934592: classes=%d sizes=%s" % (len(part33), sizes33))
    print("  ==F2097152:", part33 == part2097_lit,
          "| ==F8:", part33 == part8_lit,
          "| g33==g21 class map:",
          all(direct[33][c] == direct[21][c] for c in labels))
    print("  point hist:", point_hist33)
    print("  line hist:", line_hist33)
    print("  t33:", t33_values, "27-line reps:", orbits27_33)
    print("  closure: %d, inside: %s, per class: %s"
          % (len(comp33), inside33, dict(ccount33)))
    print("F17179869184: classes=%d sizes=%s" % (len(part34), sizes34))
    print("  ==F16384:", part34 == part16384_lit,
          "| ==F4:", part34 == part4_lit,
          "| g17 identity:",
          all(direct[17][c] == c for c in labels),
          "| g34==g2:",
          all(direct[34][c] == direct[2][c] for c in labels))
    print("  point hist:", point_hist34)
    print("  line hist:", line_hist34)
    print("  t34:", t34_values, "27-line reps:", orbits27_34)
    print("  closure: %d, inside: %s, per class: %s"
          % (len(comp34), inside34, dict(ccount34)))
    print("tower: rows=%d groups=%s" % (len(tower["rows"]), groups))
    print("  nFrob:", nf_list)
    print("  n27:", n27_list)
    print("  equal partition pairs:", n_equal_pairs)
    print("  small-q direct:", {k: v["all_36_match_stored_and_formula"]
                                for k, v in small_q.items()})
    print("  literal power agreement:", dict(alt_bad))
    print("elapsed:", result["elapsed_seconds"], "s")
    return result


if __name__ == "__main__":
    main()
