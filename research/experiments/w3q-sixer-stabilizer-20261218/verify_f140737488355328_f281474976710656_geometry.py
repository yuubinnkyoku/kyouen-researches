"""Independent verification of Round-44: F140737488355328 and F281474976710656
base changes (K2993), and the extended 48-field tower summary (K2977).

Verifies, without importing f140737488355328_f281474976710656_census.py or
tower_summary.py:
  output/f140737488355328_base_change_geometry.json,
  output/f281474976710656_base_change_geometry.json,
  output/tower_summary.json (48 rows).

Method
------
1. Enumerate W(E6) from e6.generators()/e6.enumerate_group() (51840
   permutations of the 27 lines) and label EVERY element by the independent
   signature (order, exact trace from e6.TraceOracle, 27-line cycle type)
   from field_spectrum.json.  Check the 25 signatures are unique and the
   literal class sizes equal field_spectrum.json's `size`.
2. For every one of the 51840 elements compute literal g^1,...,g^48 by
   repeated composition (no power-map lookup) and check that the class of
   g^k depends only on the class of g for every k=1..48.  Check literal
   traces, orders and cycle types of g^7, g^8, g^24, g^47, g^48 (and
   g^1..g^6) against the target class on all 25 classes.
3. Verify the residue/class-map claims literally:
     g^47: 47 mod order in {0,1,2,3,5,7,11}; k=0 -> C1; k=7,11 -> class(g);
           k=5 -> power[5], k=3 -> power[3], k=2 -> power[2]; k=1 -> c.
     g^48: 48 mod order in {0,3,8}; k=0 -> C1; k=3 -> power[3];
           k=8 -> class(g^8) = power[2][power[4][c]].
4. Rebuild all 36 rows, partitions, point/line histograms, t-value sets,
   27-line orbit lists and bounds for both fields and compare against the
   stored JSONs and hard-coded Round-44 constants.  F140737488355328's
   partition is compared with literal g^7 and stored F128; F281474976710656's
   with literal g^24 and stored F16777216.  The F16/F64/F4096/F16777216
   isomorphism closures are rebuilt from the prior-round artifacts, their
   union (19 = F4096 closure = join(F16,F64)) checked to lie inside the
   F281474976710656 Frobenius classes, giving 3 <= N <= 19.  F256/F65536 are
   also subfields of F_{2^48}; their stored closure data (just the 22 F16
   classes) is inspected to see whether it can refine 19.
5. Rebuild all 48 tower_summary rows from the literal class maps g^e
   (q = 2^e, e = 1..48), comparing every field: q, degree, #Frobenius
   classes, exact/bounded iso counts, #27-line orbits, t-values, point range,
   partition sizes, metadata; for every non-exact field check its stored
   bounds/closure block against the literal Frobenius partition; recompute
   same_partition_groups and the two updated groups.
6. Subfield checks: for every divisor pair m | n among 1..48 the F_{2^n}
   Frobenius partition must coarsen the F_{2^m} partition; check the declared
   subfields of F_{2^47} and F_{2^48}; verify F128 is NOT a subfield of
   F_{2^47} while F16777216 IS a subfield of F_{2^48}.
7. Small-q sanity: direct evaluation of the 36 stored F2 cubic forms at all
   15 nonzero points of F2^4, 85 points of P^3(F4) and 585 points of
   P^3(F8), checking q^2+1+q*t against the stored q=2/F4/F8 geometry rows.

Writes only output/verify_f140737488355328_f281474976710656_geometry.json.
Run:  uv run --locked python -B verify_f140737488355328_f281474976710656_geometry.py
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
Q47 = 140737488355328        # 2^47
Q48 = 281474976710656        # 2^48
BASE47 = Q47 * Q47 + 1
BASE48 = Q48 * Q48 + 1
QS = [2 ** e for e in range(1, 49)]   # 48 values, q=2^e, e=1..48
QSET = set(QS)

# ---------------------------------------------------------------- Round-44
# hard-coded claims (so a changed JSON cannot move the target).
EXPECTED_SIZES_47 = {
    "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4, "C14": 2,
    "C15": 2, "C16": 1, "C17": 1, "C18": 2, "C19": 1, "C20": 6,
    "C21": 1, "C22": 2, "C23": 2, "C24": 2, "C25": 2,
}
EXPECTED_POINT_HIST_47 = {
    19807040628565802923409276929: 1,
    19807040628565943660897632257: 3,
    19807040628566084398385987585: 8,
    19807040628566225135874342913: 11,
    19807040628566365873362698241: 9,
    19807040628566506610851053569: 2,
    19807040628566647348339408897: 1,
    19807040628566788085827764225: 1,
}
EXPECTED_LINE_HIST_47 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_T47 = [-2, -1, 0, 1, 2, 3, 4, 5]
EXPECTED_ORBITS_27_47 = []
EXPECTED_MIN_POINTS_47 = 19807040628565802923409276929
EXPECTED_MAX_POINTS_47 = 19807040628566788085827764225
STMT47 = ("18 <= N_F140737488355328 <= 36 (F140737488355328-Frobenius "
          "classes; trivial upper bound \u2014 F140737488355328 has only F2 "
          "as subfield of our fields)")

EXPECTED_SIZES_48 = {"C1": 30, "C11": 2, "C15": 4}
EXPECTED_POINT_HIST_48 = {
    79228162514263774643590529025: 2,
    79228162514264900543497371649: 4,
    79228162514266307918380924929: 30,
}
EXPECTED_LINE_HIST_48 = {0: 2, 2: 4, 27: 30}
EXPECTED_T48 = [-2, 2, 7]
EXPECTED_ORBITS_27_48 = [
    66880, 66881, 66882, 66891, 66904, 66912, 66913, 66920, 66921,
    67144, 67145, 67176, 67194, 67195, 67920, 67928, 68105, 68109,
    68121, 68125, 68169, 68173, 68185, 68189, 69968, 69969, 70178,
    70179, 70192, 78091,
]
EXPECTED_MIN_POINTS_48 = 79228162514263774643590529025
EXPECTED_MAX_POINTS_48 = 79228162514266307918380924929
STMT48 = ("3 <= N_F281474976710656 <= 19 (F281474976710656-Frobenius "
          "classes; F4096 closure 19)")
CLOSURE48 = ("union of F16-, F64-, F4096-, F16777216-isomorphism "
             "closures (= F4096 closure 19); F256/F65536 iso not stored")
EXPECTED_CLOSURE_48_SIZES = {"1": 13, "2": 4, "7": 1, "8": 1}
EXPECTED_CLOSURE_48_COMPONENTS = [
    [66880, 66881, 66882, 66891, 67144, 67145, 69968, 69969],
    [66912, 66913, 66920, 66921, 67176, 67194, 67195],
    [68105, 68109], [68121, 68125], [68169, 68173], [68185, 68189],
    [66904], [67920], [67928], [69936], [70162], [70178], [70179],
    [70192], [70193], [72226], [73248], [73250], [78091],
]

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648, 137438953472, 2199023255552, 8796093022208,
     140737488355328],
    [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
     70368744177664],
    [8, 2097152, 8589934592, 549755813888],
    [16, 268435456, 17592186044416],
    [32, 33554432, 34359738368],
    [64, 4398046511104],
    [256, 65536, 4294967296],
    [512, 134217728],
    [16777216, 281474976710656],
]
ISO_EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
BOUNDS = {
    128: (18, 36), 256: (6, 22), 512: (11, 30), 1024: (9, 24),
    2048: (18, 36), 4096: (4, 19), 8192: (18, 36), 16384: (10, 25),
    32768: (10, 29), 65536: (6, 22), 131072: (18, 36), 262144: (5, 21),
    524288: (18, 36), 1048576: (6, 21), 2097152: (12, 30),
    4194304: (10, 25), 8388608: (18, 36), 16777216: (3, 19),
    33554432: (17, 35), 67108864: (10, 25), 134217728: (11, 30),
    268435456: (7, 22), 536870912: (18, 36), 1073741824: (5, 20),
    2147483648: (18, 36), 4294967296: (6, 22),
    8589934592: (12, 30), 17179869184: (10, 25),
    34359738368: (17, 35), 68719476736: (3, 19),
    137438953472: (18, 36), 274877906944: (10, 25),
    549755813888: (12, 30), 1099511627776: (5, 21),
    2199023255552: (18, 36), 4398046511104: (6, 21),
    8796093022208: (18, 36), 17592186044416: (7, 25),
    35184372088832: (9, 29), 70368744177664: (10, 25),
    140737488355328: (18, 36), 281474976710656: (3, 19),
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

INPUT_FIELDS = [
    "f2_isomorphism_classes.json", "field_spectrum.json",
    "class_power_map.json", "q2_geometric_fingerprints.json",
    "f4_base_change_geometry.json", "f128_base_change_geometry.json",
    "f16_isomorphism_classes_final.json", "f64_base_change_geometry.json",
    "f4096_base_change_geometry.json", "f16777216_base_change_geometry.json",
    "f256_base_change_geometry.json", "f65536_base_change_geometry.json",
    "f140737488355328_base_change_geometry.json",
    "f281474976710656_base_change_geometry.json", "tower_summary.json",
] + ["f%d_base_change_geometry.json" % q for q in QS if q >= 8]


def load_json(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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


def order_of_ct(ct):
    o = 1
    for x in ct:
        o = o * x // gcd(o, x)
    return o


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def normalize_blocks(blocks):
    return sorted([sorted(int(x) for x in b) for b in blocks],
                  key=lambda v: (-len(v), v))


def blocks_from_lit(lit_map_k, iso):
    by = defaultdict(list)
    for o in iso["orbits"]:
        by[lit_map_k[o["class"]]].append(o["rep"])
    return {k: sorted(v) for k, v in by.items()}


def int_hist(d):
    return {int(k): int(v) for k, v in d.items()}


def main():
    t0 = time.time()
    checks, failures, info = {}, [], {}

    def check(name, ok, detail=None):
        checks[name] = bool(ok)
        if not ok:
            failures.append({"check": name,
                             "detail": (detail if isinstance(detail, str)
                                        else str(detail))[:3000]})

    # ------------------------------------------------------------ load
    iso = load_json("f2_isomorphism_classes.json")
    fs = load_json("field_spectrum.json")
    pm = load_json("class_power_map.json")
    q2_geo = load_json("q2_geometric_fingerprints.json")
    f4_geo = load_json("f4_base_change_geometry.json")
    f128_geo = load_json("f128_base_change_geometry.json")
    f16_final = load_json("f16_isomorphism_classes_final.json")
    f64_geo = load_json("f64_base_change_geometry.json")
    f4096_geo = load_json("f4096_base_change_geometry.json")
    f16777216_geo = load_json("f16777216_base_change_geometry.json")
    f256_geo = load_json("f256_base_change_geometry.json")
    f65536_geo = load_json("f65536_base_change_geometry.json")
    g47 = load_json("f140737488355328_base_change_geometry.json")
    g48 = load_json("f281474976710656_base_change_geometry.json")
    tower = load_json("tower_summary.json")
    field_geo = {q: load_json("f%d_base_change_geometry.json" % q)
                 for q in QS if q >= 8}

    input_names = ["f140737488355328_f281474976710656_census.py",
                   "tower_summary.py"] + INPUT_FIELDS
    info["inputs_sha256"] = {}
    for name in input_names:
        path = (os.path.join(HERE, name) if name.endswith(".py")
                else os.path.join(OUT, name))
        if os.path.exists(path):
            info["inputs_sha256"][name] = sha256_file(path)
    check("all_input_files_present_for_hashing",
          len(info["inputs_sha256"]) == len(set(input_names)),
          [n for n in input_names if n not in info["inputs_sha256"]])

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    label_to_idx = {l: i for i, l in enumerate(labels)}
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    coeffs = {int(o["rep"]): list(o["rep_coefficients"])
              for o in iso["orbits"]}
    NREPS = len(reps)
    NCLS = len(labels)
    orders = {l: pc[l]["order"] for l in labels}

    # --------------------------------------------- field / subfield claims
    check("f140737488355328_is_2pow47_and_47_prime",
          Q47 == 2 ** 47 and is_prime(47), (Q47, is_prime(47)))
    check("f281474976710656_is_2pow48", Q48 == 2 ** 48, Q48)

    def subfields_in_tower(Q):
        eQ = Q.bit_length() - 1
        assert Q == 2 ** eQ
        return sorted(q for q in QS
                      if q < Q and eQ % (q.bit_length() - 1) == 0)

    sub47 = subfields_in_tower(Q47)
    sub48 = subfields_in_tower(Q48)
    check("f47_proper_subfields_among_tower_only_F2",
          sub47 == [2], sub47)
    claimed48 = [4, 8, 16, 64, 256, 4096, 65536, 16777216]
    check("f48_proper_subfields_exactly_F2_plus_claimed_list",
          sub48 == [2] + claimed48, sub48)
    check("f48_contains_claimed_subfields",
          all(48 % (q.bit_length() - 1) == 0 for q in claimed48), None)
    check("f128_is_not_a_subfield_of_f47_7_does_not_divide_47",
          7 not in sub47 and 47 % 7 != 0, {"47_mod_7": 47 % 7})
    check("f16777216_is_subfield_of_f48_24_divides_48",
          16777216 in sub48 and 48 % 24 == 0, 48 % 24)
    check("f256_and_f65536_are_subfields_of_f48",
          256 in sub48 and 65536 in sub48
          and 48 % 8 == 0 and 48 % 16 == 0,
          {"256": 48 % 8, "65536": 48 % 16})

    f2_present = sorted(set(cls_f2.values()), key=lambda s: int(s[1:]))
    f2_expected_present = sorted(
        [l for l in labels if pc[l].get("P_at_2", 0) > 0],
        key=lambda s: int(s[1:]))
    check("f2_36_orbits_and_present_classes_match_P_at_2_positive",
          NREPS == 36 and len(set(reps)) == 36
          and f2_present == f2_expected_present
          and len(f2_present) == 18,
          {"n_reps": NREPS, "n_present": len(f2_present)})
    check("field_spectrum_25_classes_sizes_sum_51840",
          NCLS == 25 and sum(pc[l]["size"] for l in labels) == 51840,
          sum(pc[l]["size"] for l in labels))

    # ---------------------------------------- independent W(E6) action
    gens = e6.generators()
    G = e6.enumerate_group(gens)
    elements = list(G.keys())
    nG = len(elements)
    srg_ok, _ = e6.srg_check()
    check("w_e6_group_order_51840_from_6_reflections",
          nG == 51840 and len(gens) == 6 and srg_ok,
          {"order": nG, "n_generators": len(gens), "srg_ok": srg_ok})
    oracle = e6.TraceOracle()
    den = oracle.denom

    sig_to_idx = {}
    for l in labels:
        key = (pc[l]["order"], pc[l]["trace"],
               tuple(sorted(pc[l]["cycle_type_27"], reverse=True)))
        if key in sig_to_idx:
            check("class_signature_collision_%s" % l, False, key)
        sig_to_idx[key] = label_to_idx[l]
    check("25_class_signatures_order_trace_cycletype_unique",
          len(sig_to_idx) == 25, len(sig_to_idx))

    def signature(perm):
        ct = cycle_type(perm)
        num = oracle.trace_num(perm)
        if num % den:
            raise ValueError("non-integral trace")
        return (order_of_ct(ct), num // den, ct)

    elem_label_idx = [-1] * nG
    by_label_idx = defaultdict(list)
    unlabeled = []
    for i, p in enumerate(elements):
        key = signature(p)
        li = sig_to_idx.get(key)
        if li is None:
            unlabeled.append({"i": i, "order": key[0], "trace": key[1],
                              "cycle_type": list(key[2])})
        else:
            elem_label_idx[i] = li
            by_label_idx[li].append(i)
    counts = Counter(elem_label_idx[i] for i in range(nG)
                     if elem_label_idx[i] >= 0)
    check("every_51840_element_labeled_by_signature_no_unknown",
          not unlabeled, unlabeled[:5])
    check("literal_class_sizes_equal_field_spectrum_sizes",
          all(counts[label_to_idx[l]] == pc[l]["size"] for l in labels)
          and sum(counts.values()) == 51840,
          {l: [counts[label_to_idx[l]], pc[l]["size"]] for l in labels
           if counts[label_to_idx[l]] != pc[l]["size"]})
    check("every_class_has_representative",
          all(by_label_idx[label_to_idx[l]] for l in labels), None)
    rep_element_index = {l: by_label_idx[label_to_idx[l]][0] for l in labels}
    perm_to_index = {p: i for i, p in enumerate(elements)}

    # -------------------- literal g^1..g^48 over ALL 51840 elements
    powers = {k: [-1] * nG for k in range(1, 49)}
    for i, p in enumerate(elements):
        powers[1][i] = elem_label_idx[i]
        cur = p
        for k in range(2, 49):
            cur = e6.compose(cur, p)
            powers[k][i] = elem_label_idx[perm_to_index[cur]]
    check("literal_powers_g1_to_g48_all_51840_stay_in_25_classes",
          all(0 <= powers[k][i] for k in range(1, 49)
              for i in range(nG)), None)

    lit_idx = {k: [powers[k][rep_element_index[l]] for l in labels]
               for k in range(1, 49)}
    const_bad = []
    for k in range(1, 49):
        row = powers[k]
        lk = lit_idx[k]
        for i in range(nG):
            if row[i] != lk[elem_label_idx[i]]:
                const_bad.append({"k": k, "i": i})
                if len(const_bad) >= 5:
                    break
        if len(const_bad) >= 5:
            break
    check("literal_power_class_map_constant_on_all_51840_elements_k1_48",
          not const_bad, const_bad)
    lit_map = {k: {labels[a]: labels[lit_idx[k][a]] for a in range(NCLS)}
               for k in range(1, 49)}

    check("stored_class_power_map_k1_to_6_equals_literal",
          all(pm["power"][str(k)] == lit_map[k] for k in range(1, 7)),
          [k for k in range(1, 7) if pm["power"][str(k)] != lit_map[k]])
    check("g_order_identity_for_all_25_classes",
          all(lit_map[orders[l]][l] == "C1" for l in labels),
          {l: lit_map[orders[l]][l] for l in labels
           if lit_map[orders[l]][l] != "C1"})
    check("g8_class_map_equals_power2_of_power4_all25",
          all(lit_map[8][l] == pm["power"]["2"][pm["power"]["4"][l]]
              for l in labels),
          {l: [lit_map[8][l], pm["power"]["2"][pm["power"]["4"][l]]]
           for l in labels
           if lit_map[8][l] != pm["power"]["2"][pm["power"]["4"][l]]})

    # --------------------- literal g^k table for the 25 classes
    rep_keys = (1, 2, 3, 4, 5, 6, 7, 8, 24, 47, 48)
    literal_table = {}
    for l in labels:
        p = elements[rep_element_index[l]]
        row = {"class": l, "order": pc[l]["order"],
               "trace": pc[l]["trace"],
               "cycle_type": list(pc[l]["cycle_type_27"])}
        cur = p
        for k in range(1, 49):
            if k > 1:
                cur = e6.compose(cur, p)
            if k in rep_keys:
                ct = cycle_type(cur)
                tr = oracle.trace_num(cur) // den
                row["g%d" % k] = {
                    "class": lit_map[k][l],
                    "order": order_of_ct(ct),
                    "trace": tr,
                    "cycle_type": list(ct),
                    "fixed_lines": ct.count(1),
                }
        literal_table[l] = row

    bad_trace = []
    for l in labels:
        for k in rep_keys:
            got = literal_table[l]["g%d" % k]
            target = lit_map[k][l]
            if (got["class"] != target
                    or got["trace"] != pc[target]["trace"]
                    or got["order"] != pc[target]["order"]
                    or tuple(got["cycle_type"])
                    != tuple(sorted(pc[target]["cycle_type_27"],
                                    reverse=True))
                    or got["fixed_lines"]
                    != pc[target]["cycle_type_27"].count(1)):
                bad_trace.append({"class": l, "k": k, "got": got,
                                  "target": target})
    check("literal_gk_traces_orders_cycletypes_equal_target_class_all_rep_keys",
          not bad_trace, bad_trace[:5])

    # --------------------- order / residue / class-map claim checks
    mods47 = sorted({47 % orders[l] for l in labels})
    mods48 = sorted({48 % orders[l] for l in labels})
    check("47_mod_order_values_are_0_1_2_3_5_7_11",
          mods47 == [0, 1, 2, 3, 5, 7, 11], mods47)
    check("48_mod_order_values_are_0_3_8", mods48 == [0, 3, 8], mods48)
    by_order_mod47 = {d: [47 % d] for d in sorted(set(orders.values()))}
    by_order_mod48 = {d: [48 % d] for d in sorted(set(orders.values()))}
    check("47_mod_order_by_order_matches_census_docstring",
          by_order_mod47 == {1: [0], 2: [1], 3: [2], 4: [3], 5: [2],
                             6: [5], 8: [7], 9: [2], 10: [7], 12: [11]},
          by_order_mod47)
    check("48_mod_order_by_order_matches_census_docstring",
          by_order_mod48 == {1: [0], 2: [0], 3: [0], 4: [0], 5: [3],
                             6: [0], 8: [0], 9: [3], 10: [8], 12: [0]},
          by_order_mod48)

    check("g47_equals_g_k_with_k_47_mod_order_all25",
          all(lit_map[47][l]
              == ("C1" if 47 % orders[l] == 0
                  else lit_map[47 % orders[l]][l]) for l in labels), None)
    check("g48_equals_g_k_with_k_48_mod_order_all25",
          all(lit_map[48][l]
              == ("C1" if 48 % orders[l] == 0
                  else lit_map[48 % orders[l]][l]) for l in labels), None)

    def formula47(l):
        d = orders[l]
        k = 47 % d
        if k == 0:
            return "C1"
        if k in (7, 11):
            return l
        return pm["power"][str(k)][l]

    def formula48(l):
        d = orders[l]
        k = 48 % d
        if k == 0:
            return "C1"
        if k == 8:
            return pm["power"]["2"][pm["power"]["4"][l]]
        return pm["power"][str(k)][l]

    bad_formula47 = {l: [lit_map[47][l], formula47(l)] for l in labels
                     if lit_map[47][l] != formula47(l)}
    bad_formula48 = {l: [lit_map[48][l], formula48(l)] for l in labels
                     if lit_map[48][l] != formula48(l)}
    check("literal_g47_equals_census_k_rule_formula_all25",
          not bad_formula47, bad_formula47)
    check("literal_g48_equals_census_k_rule_formula_all25",
          not bad_formula48, bad_formula48)

    k7_11_classes = sorted(l for l in labels
                           if 47 % orders[l] in (7, 11))
    check("g47_k_in_7_11_equals_class_g_all25",
          all(lit_map[47][l] == l for l in k7_11_classes),
          {l: lit_map[47][l] for l in k7_11_classes
           if lit_map[47][l] != l})
    k5_classes = sorted(l for l in labels if 47 % orders[l] == 5)
    check("g47_k5_equals_power5_all25",
          bool(k5_classes)
          and all(lit_map[47][l] == pm["power"]["5"][l]
                  for l in k5_classes),
          {l: lit_map[47][l] for l in k5_classes})
    k3_classes_47 = sorted(l for l in labels if 47 % orders[l] == 3)
    check("g47_k3_equals_power3_all25",
          bool(k3_classes_47)
          and all(lit_map[47][l] == pm["power"]["3"][l]
                  for l in k3_classes_47),
          {l: lit_map[47][l] for l in k3_classes_47})
    k2_classes_47 = sorted(l for l in labels if 47 % orders[l] == 2)
    check("g47_k2_equals_power2_all25",
          bool(k2_classes_47)
          and all(lit_map[47][l] == pm["power"]["2"][l]
                  for l in k2_classes_47),
          {l: lit_map[47][l] for l in k2_classes_47})
    check("g47_identity_class_iff_order_divides_47_all25",
          all((lit_map[47][l] == "C1") == (47 % orders[l] == 0)
              for l in labels), None)
    check("g48_identity_class_iff_order_divides_48_all25",
          all((lit_map[48][l] == "C1") == (48 % orders[l] == 0)
              for l in labels), None)

    k3_classes_48 = sorted(l for l in labels if 48 % orders[l] == 3)
    check("g48_k3_equals_power3_all25",
          bool(k3_classes_48)
          and all(lit_map[48][l] == pm["power"]["3"][l]
                  for l in k3_classes_48),
          {l: lit_map[48][l] for l in k3_classes_48})
    k8_classes_48 = sorted(l for l in labels if 48 % orders[l] == 8)
    check("g48_k8_equals_power2_power4_all25",
          bool(k8_classes_48)
          and all(lit_map[48][l]
                  == pm["power"]["2"][pm["power"]["4"][l]]
                  for l in k8_classes_48),
          {l: lit_map[48][l] for l in k8_classes_48})

    # partition-relevant literal class-map coincidences
    check("literal_g47_class_map_equals_literal_g7_class_map_all25",
          all(lit_map[47][l] == lit_map[7][l] for l in labels),
          {l: [lit_map[47][l], lit_map[7][l]] for l in labels
           if lit_map[47][l] != lit_map[7][l]})
    check("literal_g48_class_map_equals_literal_g24_class_map_all25",
          all(lit_map[48][l] == lit_map[24][l] for l in labels),
          {l: [lit_map[48][l], lit_map[24][l]] for l in labels
           if lit_map[48][l] != lit_map[24][l]})
    check("literal_g47_class_map_is_identity_on_all_25_classes",
          all(lit_map[47][l] == l for l in labels),
          {l: lit_map[47][l] for l in labels if lit_map[47][l] != l})
    check("literal_g7_class_map_is_identity_on_all_25_classes",
          all(lit_map[7][l] == l for l in labels),
          {l: lit_map[7][l] for l in labels if lit_map[7][l] != l})

    # small helpers for line counts
    def literal_fixed_lines(l, k):
        return literal_table[l]["g%d" % k]["fixed_lines"]

    def divisors_of(e):
        return [d for d in range(1, e + 1) if e % d == 0]

    # =================================================== F140737488355328
    part47 = blocks_from_lit(lit_map[47], iso)
    check("f47_stored_partition_equals_literal_g47_partition",
          {k: sorted(v) for k, v in
           g47["f140737488355328_frobenius_classes"]
           ["class_to_reps"].items()} == part47, None)
    sizes47 = {k: len(v) for k, v in sorted(
        part47.items(), key=lambda kv: int(kv[0][1:]))}
    check("f47_18_frobenius_classes", len(part47) == 18, len(part47))
    check("f47_frobenius_class_sizes_equal_claim",
          sizes47 == EXPECTED_SIZES_47, sizes47)
    check("f47_stored_frobenius_block_equals_recomputed",
          g47["f140737488355328_frobenius_classes"]["n"] == len(part47)
          and g47["f140737488355328_frobenius_classes"]["sizes"] == sizes47
          and g47["f140737488355328_frobenius_classes"]["class_to_reps"]
          == part47, g47["f140737488355328_frobenius_classes"])

    # F128 partition = literal g^7 partition
    f128_partition = {k: sorted(v) for k, v in
                      f128_geo["f128_frobenius_classes"]
                      ["class_to_reps"].items()}
    g7_partition = blocks_from_lit(lit_map[7], iso)
    check("f128_stored_partition_equals_literal_g7_partition",
          f128_partition == g7_partition, None)
    check("f47_partition_equals_f128_partition_claim",
          part47 == f128_partition, None)
    check("f47_partition_equals_literal_g7_partition",
          part47 == g7_partition, None)
    f2_class_partition = blocks_from_lit(lit_map[1], iso)
    check("f47_partition_equals_q2_W_E6_class_partition",
          part47 == f2_class_partition, None)
    check("f128_partition_equals_q2_W_E6_class_partition",
          f128_partition == f2_class_partition, None)
    check("f47_partition_equals_f128_flag_true",
          g47["partition_equals_f128"] is True, g47["partition_equals_f128"])

    rows47 = []
    line_formula_bad47 = []
    for rep in reps:
        l = cls_f2[rep]
        c47 = lit_map[47][l]
        t = pc[c47]["trace"]
        npts = BASE47 + Q47 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_decl = cc.get(1, 0) + 47 * cc.get(47, 0)
        nl_gen = sum(d * cc.get(d, 0) for d in divisors_of(47))
        nl_lit = literal_fixed_lines(l, 47)
        if not (nl_decl == nl_gen == nl_lit):
            line_formula_bad47.append({"rep": rep, "class": l,
                                       "decl": nl_decl, "general": nl_gen,
                                       "literal": nl_lit})
        rows47.append({
            "rep": rep, "class_f2": l,
            "class_f140737488355328": c47, "t47": t,
            "n_points_f140737488355328": npts,
            "n_lines_f140737488355328": nl_decl,
        })
    check("f47_line_formula_c1_plus_47_c47_equals_literal_fixed_lines_all36",
          not line_formula_bad47, line_formula_bad47[:5])
    line47_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = cc.get(1, 0) + 47 * cc.get(47, 0)
        if nl != literal_fixed_lines(l, 47):
            line47_all_bad.append({"class": l, "formula": nl,
                                   "literal": literal_fixed_lines(l, 47)})
    check("f47_line_formula_equals_literal_fixed_lines_all25_classes",
          not line47_all_bad, line47_all_bad[:5])
    check("f47_rebuilt_rows_equal_stored_rows",
          rows47 == g47["rows"],
          [i for i, (a, b) in enumerate(zip(rows47, g47["rows"]))
           if a != b][:5])
    check("f47_row_count_36", len(rows47) == 36 == len(g47["rows"]),
          len(rows47))
    check("f47_stored_rows_have_claimed_class_mapping",
          all(r["class_f140737488355328"]
              == formula47(r["class_f2"]) for r in g47["rows"]), None)

    point_hist47 = dict(Counter(r["n_points_f140737488355328"]
                                for r in rows47))
    line_hist47 = dict(Counter(r["n_lines_f140737488355328"]
                               for r in rows47))
    check("f47_point_histogram_equals_claim",
          point_hist47 == EXPECTED_POINT_HIST_47, point_hist47)
    check("f47_line_histogram_equals_claim",
          line_hist47 == EXPECTED_LINE_HIST_47, line_hist47)
    check("f47_stored_point_histogram_equals_recomputed",
          int_hist(g47["point_count_histogram"]) == point_hist47,
          g47["point_count_histogram"])
    check("f47_stored_line_histogram_equals_recomputed",
          int_hist(g47["line_count_histogram"]) == line_hist47,
          g47["line_count_histogram"])
    check("f47_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f140737488355328"]
              == Q47 * Q47 + 1 + Q47 * r["t47"] for r in rows47)
          and all(r["n_points_f140737488355328"] > 0 for r in rows47), None)
    check("f47_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f140737488355328"] <= 27
              for r in rows47), None)

    orbits27_47 = sorted(r["rep"] for r in rows47
                         if r["n_lines_f140737488355328"] == 27)
    reps_C1_47 = sorted(rep for rep in reps
                        if lit_map[47][cls_f2[rep]] == "C1")
    check("f47_no_27_line_orbits_equals_claim",
          orbits27_47 == EXPECTED_ORBITS_27_47 == [], orbits27_47)
    check("f47_27_line_orbits_equal_reps_of_frobenius_class_C1_and_none",
          orbits27_47 == reps_C1_47 and not reps_C1_47, reps_C1_47)
    tvals47 = sorted({r["t47"] for r in rows47})
    check("f47_t47_values_equal_claim", tvals47 == EXPECTED_T47, tvals47)

    summary47 = {
        "t47_values": tvals47,
        "min_points": min(r["n_points_f140737488355328"] for r in rows47),
        "max_points": max(r["n_points_f140737488355328"] for r in rows47),
        "n_orbits_with_27_f140737488355328_lines":
            sum(1 for r in rows47
                if r["n_lines_f140737488355328"] == 27),
        "orbits_with_27_f140737488355328_lines": orbits27_47,
        "lower_bound_f140737488355328_classes": len(part47),
        "upper_bound_f140737488355328_classes": 36,
    }
    check("f47_min_max_points_equal_claim",
          summary47["min_points"] == EXPECTED_MIN_POINTS_47
          and summary47["max_points"] == EXPECTED_MAX_POINTS_47
          and g47["summary"].get("min_points") == EXPECTED_MIN_POINTS_47
          and g47["summary"].get("max_points") == EXPECTED_MAX_POINTS_47,
          [summary47["min_points"], summary47["max_points"]])
    check("f47_summary_block_equals_recomputed",
          g47["summary"] == summary47, g47["summary"])
    f47_checks = {
        "all_36_rows": len(rows47) == 36,
        "eighteen_f140737488355328_frobenius_classes": len(part47) == 18,
        "partition_equals_f128": part47 == f128_partition,
    }
    check("f47_checks_block_equals_recomputed",
          g47["checks"] == f47_checks, g47["checks"])
    check("f47_bounds_block_equals_claim",
          g47["bounds_f140737488355328_classes"]
          == {"lower": 18, "upper": 36, "statement": STMT47},
          g47["bounds_f140737488355328_classes"])
    check("f47_bounds_valid_18_le_N_le_36", 18 == len(part47) <= 36, None)
    check("f47_header_fields_and_keys_correct",
          g47["q_from"] == 2 and g47["q_to"] == Q47
          and g47["n_f2_orbits"] == 36
          and isinstance(g47["source"], str) and bool(g47["source"])
          and sorted(g47) == sorted([
              "bounds_f140737488355328_classes", "checks",
              "f140737488355328_frobenius_classes", "line_count_histogram",
              "n_f2_orbits", "partition_equals_f128", "point_count_histogram",
              "q_from", "q_to", "rows", "source", "summary"]),
          sorted(g47))

    info["f140737488355328"] = {
        "degree": 47, "q": Q47,
        "n_frobenius_classes": len(part47),
        "frobenius_class_sizes": sizes47,
        "frobenius_class_to_reps": part47,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist47.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist47.items())},
        "t47_values": tvals47,
        "min_points": summary47["min_points"],
        "max_points": summary47["max_points"],
        "orbits_with_27_lines": orbits27_47,
        "partition_equals_f128": part47 == f128_partition,
        "partition_equals_literal_g7": part47 == g7_partition,
        "partition_equals_q2_class_partition":
            part47 == f2_class_partition,
        "class_map_g47_is_identity_all25":
            all(lit_map[47][l] == l for l in labels),
        "class_map_g7_is_identity_all25":
            all(lit_map[7][l] == l for l in labels),
        "bounds": [18, 36],
        "rows_equal_stored": rows47 == g47["rows"],
    }

    # =================================================== F281474976710656
    part48 = blocks_from_lit(lit_map[48], iso)
    sizes48 = {k: len(v) for k, v in sorted(
        part48.items(), key=lambda kv: int(kv[0][1:]))}
    check("f48_3_frobenius_classes", len(part48) == 3, len(part48))
    check("f48_frobenius_class_sizes_equal_claim_C1_30_C11_2_C15_4",
          sizes48 == EXPECTED_SIZES_48, sizes48)
    check("f48_stored_frobenius_block_equals_recomputed",
          g48["f281474976710656_frobenius_classes"]["n"] == len(part48)
          and g48["f281474976710656_frobenius_classes"]["sizes"] == sizes48
          and g48["f281474976710656_frobenius_classes"]["class_to_reps"]
          == part48, g48["f281474976710656_frobenius_classes"])

    # F16777216 partition = literal g^24 partition
    f16777216_partition = {k: sorted(v) for k, v in
                           f16777216_geo["f16777216_frobenius_classes"]
                           ["class_to_reps"].items()}
    g24_partition = blocks_from_lit(lit_map[24], iso)
    check("f16777216_stored_partition_equals_literal_g24_partition",
          f16777216_partition == g24_partition, None)
    check("f48_partition_equals_f16777216_partition_claim",
          part48 == f16777216_partition, None)
    check("f48_partition_equals_literal_g24_partition",
          part48 == g24_partition, None)

    rows48 = []
    line_formula_bad48 = []
    for rep in reps:
        l = cls_f2[rep]
        c48 = lit_map[48][l]
        t = pc[c48]["trace"]
        npts = BASE48 + Q48 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_decl = sum(d * cc.get(d, 0)
                      for d in (1, 2, 3, 4, 6, 8, 12, 16, 24, 48))
        nl_gen = sum(d * cc.get(d, 0) for d in divisors_of(48))
        nl_lit = literal_fixed_lines(l, 48)
        if not (nl_decl == nl_gen == nl_lit):
            line_formula_bad48.append({"rep": rep, "class": l,
                                       "decl": nl_decl, "general": nl_gen,
                                       "literal": nl_lit})
        rows48.append({
            "rep": rep, "class_f2": l,
            "class_f281474976710656": c48, "t48": t,
            "n_points_f281474976710656": npts,
            "n_lines_f281474976710656": nl_decl,
        })
    check("f48_line_formula_equals_literal_fixed_lines_all36",
          not line_formula_bad48, line_formula_bad48[:5])
    line48_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0)
                 for d in (1, 2, 3, 4, 6, 8, 12, 16, 24, 48))
        if nl != literal_fixed_lines(l, 48):
            line48_all_bad.append({"class": l, "formula": nl,
                                   "literal": literal_fixed_lines(l, 48)})
    check("f48_line_formula_equals_literal_fixed_lines_all25_classes",
          not line48_all_bad, line48_all_bad[:5])
    check("f48_no_cycle_length_48_possible_in_27_lines",
          all(48 not in Counter(pc[l]["cycle_type_27"]) for l in labels)
          and all(sum(pc[l]["cycle_type_27"]) == 27 for l in labels), None)
    check("f48_rebuilt_rows_equal_stored_rows",
          rows48 == g48["rows"],
          [i for i, (a, b) in enumerate(zip(rows48, g48["rows"]))
           if a != b][:5])
    check("f48_row_count_36", len(rows48) == 36 == len(g48["rows"]),
          len(rows48))
    check("f48_stored_rows_have_claimed_class_mapping",
          all(r["class_f281474976710656"]
              == formula48(r["class_f2"]) for r in g48["rows"]), None)

    point_hist48 = dict(Counter(r["n_points_f281474976710656"]
                                for r in rows48))
    line_hist48 = dict(Counter(r["n_lines_f281474976710656"]
                               for r in rows48))
    check("f48_point_histogram_equals_claim",
          point_hist48 == EXPECTED_POINT_HIST_48, point_hist48)
    check("f48_line_histogram_equals_claim",
          line_hist48 == EXPECTED_LINE_HIST_48, line_hist48)
    check("f48_stored_point_histogram_equals_recomputed",
          int_hist(g48["point_count_histogram"]) == point_hist48,
          g48["point_count_histogram"])
    check("f48_stored_line_histogram_equals_recomputed",
          int_hist(g48["line_count_histogram"]) == line_hist48,
          g48["line_count_histogram"])
    check("f48_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f281474976710656"]
              == Q48 * Q48 + 1 + Q48 * r["t48"] for r in rows48)
          and all(r["n_points_f281474976710656"] > 0 for r in rows48), None)
    check("f48_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f281474976710656"] <= 27
              for r in rows48), None)
    check("f48_line_counts_by_frobenius_class_0_2_27",
          {lab: sorted({r["n_lines_f281474976710656"] for r in rows48
                        if r["class_f281474976710656"] == lab})
           for lab in sorted(part48)} == {"C1": [27], "C11": [0],
                                          "C15": [2]},
          {lab: sorted({r["n_lines_f281474976710656"] for r in rows48
                        if r["class_f281474976710656"] == lab})
           for lab in sorted(part48)})

    orbits27_48 = sorted(r["rep"] for r in rows48
                         if r["n_lines_f281474976710656"] == 27)
    reps_C1_48 = sorted(rep for rep in reps
                        if lit_map[48][cls_f2[rep]] == "C1")
    check("f48_27_line_orbits_equal_claim",
          orbits27_48 == EXPECTED_ORBITS_27_48, orbits27_48)
    check("f48_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_48 == reps_C1_48 == part48.get("C1"),
          {"n_lines": len(orbits27_48), "C1": len(reps_C1_48)})
    tvals48 = sorted({r["t48"] for r in rows48})
    check("f48_t48_values_equal_claim", tvals48 == EXPECTED_T48, tvals48)

    summary48 = {
        "t48_values": tvals48,
        "min_points": min(r["n_points_f281474976710656"] for r in rows48),
        "max_points": max(r["n_points_f281474976710656"] for r in rows48),
        "n_orbits_with_27_f281474976710656_lines":
            sum(1 for r in rows48
                if r["n_lines_f281474976710656"] == 27),
        "orbits_with_27_f281474976710656_lines": orbits27_48,
        "lower_bound_f281474976710656_classes": len(part48),
        "upper_bound_f281474976710656_classes": 19,
    }
    check("f48_min_max_points_equal_claim",
          summary48["min_points"] == EXPECTED_MIN_POINTS_48
          and summary48["max_points"] == EXPECTED_MAX_POINTS_48
          and g48["summary"].get("min_points") == EXPECTED_MIN_POINTS_48
          and g48["summary"].get("max_points") == EXPECTED_MAX_POINTS_48,
          [summary48["min_points"], summary48["max_points"]])
    check("f48_summary_block_equals_recomputed",
          g48["summary"] == summary48, g48["summary"])

    # -------------------- F48 isomorphism closure / bounds soundness
    f16_blocks = normalize_blocks(f16_final["isomorphism_classes"])
    flat16 = [x for b in f16_blocks for x in b]
    check("f16_iso_classes_22_cover_36_reps_once",
          len(f16_blocks) == 22
          and f16_final.get("n_f16_isomorphism_classes") == 22
          and sorted(flat16) == reps and len(flat16) == len(set(flat16)),
          {"n_components": len(f16_blocks), "n_flat": len(flat16)})
    check("each_f16_iso_class_inside_one_f16_frobenius_class",
          all(len({lit_map[4][cls_f2[r]] for r in b}) == 1
              for b in f16_blocks), None)

    c64 = normalize_blocks(f64_geo["isomorphism_closure"]["components"])
    c4096 = normalize_blocks(f4096_geo["isomorphism_closure"]["components"])
    c16m = normalize_blocks(f16777216_geo["isomorphism_closure"]["components"])
    for qq, blocks, ee in ((64, c64, 6), (4096, c4096, 12),
                           (16777216, c16m, 24)):
        flat = [x for b in blocks for x in b]
        check("q%d_closure_%d_components_partition_reps" % (qq, len(blocks)),
              sorted(flat) == reps and len(flat) == len(set(flat)), None)
        check("q%d_closure_components_inside_one_frobenius_class" % qq,
              all(len({lit_map[ee][cls_f2[r]] for r in b}) == 1
                  for b in blocks), None)
    check("q64_closure_21_components", len(c64) == 21, len(c64))
    check("q4096_closure_19_components", len(c4096) == 19, len(c4096))
    check("q16777216_closure_19_components", len(c16m) == 19, len(c16m))
    check("q16777216_closure_equals_q4096_closure", c16m == c4096, None)

    parent = list(range(NREPS))
    rep_idx = {r: i for i, r in enumerate(reps)}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    def join_closures(block_lists):
        for i in range(NREPS):
            parent[i] = i
        for blocks in block_lists:
            for b in blocks:
                for x in b[1:]:
                    union(rep_idx[b[0]], rep_idx[x])
        by = defaultdict(list)
        for r in reps:
            by[find(rep_idx[r])].append(r)
        return normalize_blocks(by.values())

    join_f16_f64 = join_closures([f16_blocks, c64])
    join_all = join_closures([f16_blocks, c64, c4096, c16m])
    check("join_of_F16_and_F64_iso_closures_is_19",
          len(join_f16_f64) == 19, len(join_f16_f64))
    check("join_of_F16_F64_F4096_F16777216_closures_equals_F4096_closure_19",
          join_all == c4096 and join_all == join_f16_f64
          and len(join_all) == 19, len(join_all))
    join_bad = []
    for b in c4096:
        if len({lit_map[48][cls_f2[r]] for r in b}) != 1:
            join_bad.append(b)
    check("each_closure_component_inside_one_f48_frobenius_class",
          not join_bad, join_bad[:3])

    union_bad = []
    for lab in labels:
        part = set(rep for rep in reps
                   if lit_map[48][cls_f2[rep]] == lab)
        got = set()
        for b in c4096:
            if lit_map[48][cls_f2[b[0]]] == lab:
                got.update(b)
        if got != part:
            union_bad.append({"class": lab, "part": sorted(part),
                              "got": sorted(got)})
    check("every_f48_frobenius_class_is_union_of_closure_components",
          not union_bad, union_bad[:3])
    closure48 = g48["isomorphism_closure"]
    check("f48_stored_closure_components_equal_F4096_closure",
          normalize_blocks(closure48["components"]) == c4096, None)
    check("f48_stored_closure_components_equal_claim",
          normalize_blocks(closure48["components"])
          == normalize_blocks(EXPECTED_CLOSURE_48_COMPONENTS), None)
    check("f48_stored_closure_metadata_correct",
          closure48["n_components"] == 19
          and closure48[
              "each_component_inside_one_f281474976710656_frobenius_class"]
          is True
          and closure48["closure_of"] == CLOSURE48,
          {k: v for k, v in closure48.items() if k != "components"})
    check("f48_closure_component_sizes_match_claim_pattern",
          {str(k): v for k, v in sorted(Counter(
              len(b) for b in c4096).items())}
          == EXPECTED_CLOSURE_48_SIZES,
          {str(k): v for k, v in sorted(Counter(
              len(b) for b in c4096).items())})
    check("f48_closure_19_upper_bound_sound_given_subfield_F16_F64",
          48 % 4 == 0 and 48 % 6 == 0 and 48 % 8 == 0
          and 48 % 16 == 0 and 48 % 24 == 0
          and 3 == len(part48) <= len(c4096) == 19
          and not join_bad and not union_bad, None)

    # F256 / F65536 closure data: do they refine 19?
    f256_bounds = f256_geo["bounds_f256_classes"]
    f65536_closure = normalize_blocks(
        f65536_geo["isomorphism_closure"]["components"])
    check("f256_stored_info_uses_F16_closure_22_no_own_iso",
          "isomorphism_closure" not in f256_geo
          and f256_bounds["upper"] == 22
          and f256_bounds["lower"] == 6
          and "F16" in f256_bounds["note"]
          and "F16" in f256_bounds["statement"], f256_bounds)
    check("f65536_stored_closure_equals_F16_closure_22",
          f65536_closure == f16_blocks
          and f65536_geo["isomorphism_closure"]["n_components"] == 22
          and f65536_geo["bounds_f65536_classes"]["upper"] == 22,
          f65536_geo["isomorphism_closure"]["closure_of"])
    join_with_256_65536 = join_closures(
        [f16_blocks, c64, c4096, c16m, f65536_closure])
    check("adding_stored_F256_F65536_closure_data_does_not_change_19",
          join_with_256_65536 == c4096, len(join_with_256_65536))
    check("F256_and_F65536_are_proper_subfields_of_F48_which_could_refine_upper_bound",
          Q48 % 8 == 0 and Q48 % 16 == 0
          and 256 in sub48 and 65536 in sub48, None)

    f48_checks = {
        "all_36_rows": len(rows48) == 36,
        "three_f281474976710656_frobenius_classes": len(part48) == 3,
        "closure_19_components_inside_frobenius_classes":
            not join_bad and not union_bad,
    }
    check("f48_checks_block_equals_recomputed",
          g48["checks"] == f48_checks, g48["checks"])
    check("f48_bounds_block_equals_claim",
          g48["bounds_f281474976710656_classes"]
          == {"lower": 3, "upper": 19, "statement": STMT48},
          g48["bounds_f281474976710656_classes"])
    check("f48_bounds_valid_3_le_N_le_19", 3 == len(part48) <= len(c4096) == 19,
          None)
    check("f48_header_fields_and_keys_correct",
          g48["q_from"] == 2 and g48["q_to"] == Q48
          and g48["n_f2_orbits"] == 36
          and isinstance(g48["source"], str) and bool(g48["source"])
          and sorted(g48) == sorted([
              "bounds_f281474976710656_classes", "checks",
              "f281474976710656_frobenius_classes", "isomorphism_closure",
              "line_count_histogram", "n_f2_orbits", "point_count_histogram",
              "q_from", "q_to", "rows", "source", "summary"]),
          sorted(g48))

    info["f281474976710656"] = {
        "degree": 48, "q": Q48,
        "n_frobenius_classes": len(part48),
        "frobenius_class_sizes": sizes48,
        "frobenius_class_to_reps": part48,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist48.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist48.items())},
        "t48_values": tvals48,
        "min_points": summary48["min_points"],
        "max_points": summary48["max_points"],
        "orbits_with_27_lines": orbits27_48,
        "partition_equals_f16777216": part48 == f16777216_partition,
        "partition_equals_literal_g24": part48 == g24_partition,
        "closure": {
            "n_components": len(c4096),
            "components": c4096,
            "component_sizes": {str(k): v for k, v in sorted(Counter(
                len(b) for b in c4096).items())},
            "closure_of": closure48["closure_of"],
            "join_F16_F64": len(join_f16_f64),
            "join_all": len(join_all),
            "each_component_inside_one_f48_frobenius_class": not join_bad,
            "every_f48_frobenius_class_is_union_of_components": not union_bad,
            "f256_f65536_stored_closure": {
                "F256_bounds": f256_bounds,
                "F65536_n_components": len(f65536_closure),
                "F65536_closure_equals_F16_closure": f65536_closure == f16_blocks,
                "join_with_stored_F256_F65536": len(join_with_256_65536),
                "actual_F256_F65536_iso_enumerated": False,
                "could_actual_F256_F65536_F4096_isos_lower_upper_bound": True,
            },
            "F4096_specific_iso_enumerated": False,
        },
        "bounds": [3, 19],
        "rows_equal_stored": rows48 == g48["rows"],
    }

    # =================================================== tower_summary
    parts_by_e = {e: blocks_from_lit(lit_map[e], iso)
                  for e in range(1, 49)}
    check("tower_q_values_48_rows_all_powers_2_to_2pow48",
          tower["q_values"] == QS and len(tower["rows"]) == 48
          and all(q == 2 ** (q.bit_length() - 1) for q in QS), None)

    # per-field stored partitions agree with literal g^e for all 48 fields
    partition_mismatch = []
    for q in QS:
        e = q.bit_length() - 1
        if q == 2:
            stored = blocks_from_lit(lit_map[1], iso)
        elif q == 4:
            stored = {r["square_class"]: sorted(r["reps"])
                      for r in f4_geo["partition_by_square_class"]}
            sq_bad = [r["rep"] for r in f4_geo["partition_by_square_class"]
                      for rep in r["reps"]
                      if r["square_class"] != lit_map[2][cls_f2[rep]]]
            if sq_bad:
                partition_mismatch.append({"q": q, "square_class_bad":
                                           sq_bad[:5]})
        else:
            stored = {k: sorted(v) for k, v in
                      field_geo[q]["f%d_frobenius_classes" % q]
                      ["class_to_reps"].items()}
        if stored != parts_by_e[e]:
            partition_mismatch.append({"q": q, "e": e})
    check("all_48_stored_per_field_partitions_equal_literal_g_e",
          not partition_mismatch, partition_mismatch)

    # bound / closure consistency for all non-exact fields
    bound_issues = []
    geo_bounds = {}
    for q in QS:
        e = q.bit_length() - 1
        nf = len(parts_by_e[e])
        if q in ISO_EXACT:
            if q in BOUNDS:
                bound_issues.append({"q": q, "exact_but_in_BOUNDS": True})
            continue
        if q == 128:
            sm = field_geo[128]["summary"]
            lower_geo = sm.get("lower_bound_f128_classes")
            if lower_geo != nf or lower_geo != BOUNDS[128][0]:
                bound_issues.append({"q": q, "geo_lower": lower_geo,
                                     "nf": nf})
            if BOUNDS[128] != (18, 36):
                bound_issues.append({"q": q, "bounds": BOUNDS[128]})
            continue
        d = field_geo[q]
        bk = [k for k in d if k.startswith("bounds_f%d_classes" % q)]
        if len(bk) != 1:
            bound_issues.append({"q": q, "bounds_keys": bk})
            continue
        b = d[bk[0]]
        geo_bounds[q] = (b["lower"], b["upper"])
        if b["lower"] != nf or b["lower"] != BOUNDS[q][0]:
            bound_issues.append({"q": q, "lower": b["lower"], "nf": nf})
        if b["upper"] != BOUNDS[q][1]:
            bound_issues.append({"q": q, "upper": b["upper"],
                                 "BOUNDS": BOUNDS[q]})
        if "isomorphism_closure" in d:
            cl = d["isomorphism_closure"]
            if cl["n_components"] != b["upper"]:
                bound_issues.append({"q": q, "closure_n":
                                     cl["n_components"],
                                     "upper": b["upper"]})
            bl = normalize_blocks(cl["components"])
            flat = [x for c in bl for x in c]
            if sorted(flat) != reps or len(flat) != len(set(flat)):
                bound_issues.append({"q": q, "closure_not_partition": True})
            for c in bl:
                if len({lit_map[e][cls_f2[r]] for r in c}) != 1:
                    bound_issues.append({"q": q, "split_component": c})
                    break
            for lab in labels:
                part = set(rep for rep in reps
                           if lit_map[e][cls_f2[rep]] == lab)
                got = set()
                for c in bl:
                    if lit_map[e][cls_f2[c[0]]] == lab:
                        got.update(c)
                if got != part:
                    bound_issues.append({"q": q, "not_union": lab})
                    break
        elif q == 256:
            if b["upper"] != 22 or "F16" not in b.get("note", ""):
                bound_issues.append({"q": q, "f256_upper_note_bad": b})
        # Other non-exact fields without a stored closure list (e.g. 512,
        # 67108864, 134217728, 549755813888) have prior-round upper bounds
        # inherited from exact/known subfield iso counts and not stored as
        # component lists; only lower/upper vs BOUNDS is checked here.
    check("all_non_exact_bounds_consistent_with_literal_frob_and_closures",
          not bound_issues, bound_issues[:8])
    check("geo_bounds_include_new_fields_140737488355328_and_281474976710656",
          geo_bounds.get(Q47) == (18, 36)
          and geo_bounds.get(Q48) == (3, 19),
          {Q47: geo_bounds.get(Q47), Q48: geo_bounds.get(Q48)})

    expected_rows = []
    nfrob_list, n27_list, tvals_list = [], [], []
    n27_equiv_bad = []
    for q in QS:
        e = q.bit_length() - 1
        parts = parts_by_e[e]
        nf = len(parts)
        sizes = Counter(len(v) for v in parts.values())
        n27 = sum(1 for rep in reps
                  if lit_map[e][cls_f2[rep]] == "C1")
        n27_fixed = sum(
            1 for rep in reps
            if pc[lit_map[e][cls_f2[rep]]]["cycle_type_27"].count(1) == 27)
        if n27 != n27_fixed:
            n27_equiv_bad.append({"q": q, "C1_reps": n27,
                                  "fixed_line_reps": n27_fixed})
        tvals = sorted({pc[lit_map[e][cls_f2[rep]]]["trace"]
                        for rep in reps})
        if q in ISO_EXACT:
            lo = hi = ISO_EXACT[q]
            exact = True
        else:
            lo, hi = nf, BOUNDS[q][1]
            exact = False
        row = {
            "q": q, "degree": e,
            "n_frobenius_classes": nf,
            "n_iso_classes_lower": lo,
            "n_iso_classes_upper": hi,
            "iso_classes_exact": exact,
            "n_27_line_orbits": n27,
            "t_values": tvals,
            "min_points": q * q + 1 + q * min(tvals),
            "max_points": q * q + 1 + q * max(tvals),
            "invariants_complete": INVARIANTS.get(q),
            "aut": AUT.get(q),
            "partition_sizes": {str(k): v for k, v in sorted(sizes.items())},
        }
        expected_rows.append(row)
        nfrob_list.append(nf)
        n27_list.append(n27)
        tvals_list.append(tvals)

    row_mismatch = [i for i, (a, b) in enumerate(
        zip(expected_rows, tower["rows"])) if a != b]
    check("all_48_tower_rows_equal_independent_rebuild",
          not row_mismatch and len(tower["rows"]) == 48,
          [{"i": i, "q": expected_rows[i]["q"],
            "expected": expected_rows[i],
            "stored": tower["rows"][i]} for i in row_mismatch[:5]])
    check("tower_degrees_1_to_48_in_order",
          [r["degree"] for r in tower["rows"]] == list(range(1, 49)), None)
    check("tower_n27_C1_reps_equivalent_to_27_fixed_lines_all_48",
          not n27_equiv_bad, n27_equiv_bad)

    idx47 = QS.index(Q47)
    idx48 = QS.index(Q48)
    new47 = tower["rows"][idx47]
    new48 = tower["rows"][idx48]
    check("tower_new_row_140737488355328_exact",
          new47 == expected_rows[idx47]
          and new47["degree"] == 47
          and new47["n_frobenius_classes"] == 18
          and new47["n_iso_classes_lower"] == 18
          and new47["n_iso_classes_upper"] == 36
          and new47["iso_classes_exact"] is False
          and new47["n_27_line_orbits"] == 0
          and new47["t_values"] == EXPECTED_T47
          and new47["min_points"] == EXPECTED_MIN_POINTS_47
          and new47["max_points"] == EXPECTED_MAX_POINTS_47
          and new47["invariants_complete"] is None
          and new47["aut"] is None
          and new47["partition_sizes"] == {"1": 7, "2": 8, "3": 1,
                                           "4": 1, "6": 1},
          new47)
    check("tower_new_row_281474976710656_exact",
          new48 == expected_rows[idx48]
          and new48["degree"] == 48
          and new48["n_frobenius_classes"] == 3
          and new48["n_iso_classes_lower"] == 3
          and new48["n_iso_classes_upper"] == 19
          and new48["iso_classes_exact"] is False
          and new48["n_27_line_orbits"] == 30
          and new48["t_values"] == EXPECTED_T48
          and new48["min_points"] == EXPECTED_MIN_POINTS_48
          and new48["max_points"] == EXPECTED_MAX_POINTS_48
          and new48["invariants_complete"] is None
          and new48["aut"] is None
          and new48["partition_sizes"] == {"2": 1, "30": 1, "4": 1},
          new48)

    # same partition groups
    sig = {}
    for q in QS:
        e = q.bit_length() - 1
        s = frozenset(frozenset(m) for m in parts_by_e[e].values())
        sig.setdefault(s, []).append(q)
    groups = sorted([sorted(v) for v in sig.values() if len(v) > 1])
    check("tower_same_partition_groups_equal_claim",
          groups == EXPECTED_GROUPS, groups)
    check("tower_stored_same_partition_groups_equal_recomputed",
          tower["same_partition_groups"] == groups,
          tower["same_partition_groups"])
    flat_groups = sorted(x for g in groups for x in g)
    check("tower_non_singleton_groups_cover_correct_fields",
          flat_groups == sorted(set(flat_groups))
          and set(flat_groups) <= set(QS), groups)
    check("tower_140737488355328_joins_claimed_group",
          [g for g in groups if Q47 in g]
          == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
               2147483648, 137438953472, 2199023255552, 8796093022208,
               140737488355328]], None)
    check("tower_281474976710656_joins_claimed_group",
          [g for g in groups if Q48 in g]
          == [[16777216, 281474976710656]],
          [g for g in groups if Q48 in g])
    pair_count = sum(1 for i in range(48) for j in range(i + 1, 48)
                     if parts_by_e[QS[i].bit_length() - 1]
                     == parts_by_e[QS[j].bit_length() - 1])
    check("tower_equal_partition_pair_count_matches_groups",
          pair_count == sum(len(g) * (len(g) - 1) // 2 for g in groups),
          pair_count)

    # subfield partition coarsening for every divisor pair m | n
    divisor_pairs = [(m, n) for m in range(1, 49) for n in range(1, 49)
                     if m < n and n % m == 0]
    coarsen_bad = []
    for m, n in divisor_pairs:
        for block in parts_by_e[m].values():
            labs = {lit_map[n][cls_f2[r]] for r in block}
            if len(labs) != 1:
                coarsen_bad.append({"m": m, "n": n,
                                    "block": sorted(block)})
                break
        if coarsen_bad:
            break
    check("all_divisor_pairs_m_divides_n_have_finer_partition_at_m",
          not coarsen_bad, {"pairs": len(divisor_pairs),
                            "bad": coarsen_bad[:2]})
    check("f47_subfield_upper_bound_only_trivial_F2_iso36",
          sub47 == [2] and ISO_EXACT[2] == 36
          and BOUNDS[Q47] == (18, 36), sub47)
    check("f48_subfields_F256_F65536_actual_iso_not_enumerated",
          "isomorphism_closure" not in f256_geo
          and "F256 is a subfield but its iso classes are not computed"
          in f65536_geo["isomorphism_closure"]["closure_of"], None)

    info["tower_summary"] = {
        "n_rows": len(expected_rows),
        "n_frobenius_classes": nfrob_list,
        "n_27_line_orbits": n27_list,
        "t_values_last_two": {str(Q47): tvals_list[idx47],
                              str(Q48): tvals_list[idx48]},
        "same_partition_groups": groups,
        "row_mismatches": row_mismatch,
        "geo_bounds": {str(k): list(v) for k, v in geo_bounds.items()},
        "new_rows": {str(Q47): new47, str(Q48): new48},
        "new_group_memberships": {
            str(Q47): [g for g in groups if Q47 in g],
            str(Q48): [g for g in groups if Q48 in g],
        },
        "stored_partitions_equal_literal_for_all_q":
            not partition_mismatch,
        "subfield_divisor_pairs_checked": len(divisor_pairs),
    }

    # =================================================== small-q sanity
    MONO = [(a, b, c, d) for a in range(4) for b in range(4)
            for c in range(4) for d in range(4) if a + b + c + d == 3]

    def gf_mul_raw(a, b, mod, deg):
        res = 0
        while b:
            if b & 1:
                res ^= a
            b >>= 1
            a <<= 1
            if a & (1 << deg):
                a ^= mod
        return res

    def gf_tables(q):
        if q == 2:
            return [[a & b for b in range(2)] for a in range(2)]
        deg = q.bit_length() - 1
        mod = 0b111 if q == 4 else 0b1011     # x^2+x+1, x^3+x+1
        return [[gf_mul_raw(a, b, mod, deg) for b in range(q)]
                for a in range(q)]

    def gf_powtab(mul, q):
        pt = [[1] * 4 for _ in range(q)]
        for x in range(q):
            for k in range(1, 4):
                pt[x][k] = mul[pt[x][k - 1]][x]
        return pt

    def projective_points(q):
        pts = []
        for i in range(4):
            for vals in itertools.product(range(q), repeat=3 - i):
                p = [0, 0, 0, 0]
                p[i] = 1
                p[i + 1:] = list(vals)
                pts.append(tuple(p))
        return pts

    def direct_point_counts(q):
        mul = gf_tables(q)
        pt = gf_powtab(mul, q)
        pts = projective_points(q)
        nz = {r: [i for i, co in enumerate(coeffs[r]) if co]
              for r in reps}
        zeros = {r: 0 for r in reps}
        for x in pts:
            vals = [
                mul[mul[pt[x[0]][a]][pt[x[1]][b]]]
                [mul[pt[x[2]][c]][pt[x[3]][d]]]
                for (a, b, c, d) in MONO]
            for r in reps:
                s = 0
                for i in nz[r]:
                    s ^= vals[i]
                if s == 0:
                    zeros[r] += 1
        return zeros

    check("f2_rep_coefficients_present_for_36_reps_len20",
          sorted(coeffs) == reps
          and all(len(coeffs[r]) == 20 for r in reps),
          {r: len(coeffs.get(r, [])) for r in reps
           if len(coeffs.get(r, [])) != 20})
    q2_rows = {int(r["rep"]): r for r in q2_geo["rows"]}
    f4_rows = {int(r["rep"]): r for r in f4_geo["rows"]}
    f8_rows = {int(r["rep"]): r for r in field_geo[8]["rows"]}
    small_rows = {
        2: (q2_rows, "n_points", "n_lines", "class"),
        4: (f4_rows, "n_points_f4", "n_lines_f4", "square_class_f4"),
        8: (f8_rows, "n_points_f8", "n_lines_f8", "class_f8"),
    }
    small_q = {}
    small_counts = {}
    all_small_ok = True
    for q, e in ((2, 1), (4, 2), (8, 3)):
        t_direct = time.time()
        counts = direct_point_counts(q)
        small_counts[q] = counts
        rm, pk, lk, ck = small_rows[q]
        bad = []
        for rep in reps:
            l = cls_f2[rep]
            c = lit_map[e][l]
            tr = pc[c]["trace"]
            expected = q * q + 1 + q * tr
            stored_pts = rm[rep][pk]
            stored_lines = rm[rep][lk]
            lit_lines = pc[c]["cycle_type_27"].count(1)
            if (counts[rep] != expected
                    or stored_pts != counts[rep]
                    or rm[rep][ck] != c
                    or stored_lines != lit_lines):
                bad.append({"rep": rep, "direct": counts[rep],
                            "formula": expected,
                            "stored_points": stored_pts,
                            "stored_class": rm[rep][ck],
                            "expected_class": c,
                            "stored_lines": stored_lines,
                            "literal_fixed_lines": lit_lines})
        all_ok = not bad
        all_small_ok = all_small_ok and all_ok
        small_q[str(q)] = {
            "q": q, "log2_q": e,
            "method": "direct evaluation of the 36 stored F2 cubic forms "
                      "at all projective points of F_q^4",
            "projective_points_enumerated":
                (q ** 4 - 1) // (q - 1),
            "direct_point_histogram": {
                str(k): v for k, v in sorted(
                    Counter(counts.values()).items())},
            "all_36_equal_q2_plus_1_plus_q_t_and_stored_rows": all_ok,
            "bad": bad[:6],
            "seconds": round(time.time() - t_direct, 3),
        }
    check("small_q_direct_F2_F4_F8_point_and_line_counts_match_all36",
          all_small_ok, {q: small_q[q]["bad"] for q in small_q
                         if small_q[q]["bad"]})
    check("small_q_F2_counts_all_odd",
          all(v % 2 == 1 for v in small_counts[2].values()), None)

    info["small_q"] = {
        "2": small_q["2"],
        "4": small_q["4"],
        "8": small_q["8"],
        "method": "literal g^e partitions checked against every stored "
                  "per-field partition (all 48 fields); direct F2/F4/F8 "
                  "point counts from stored cubic forms",
    }

    # ------------------------------------------------------ concerns / verdict
    concerns = [
        "F140737488355328 bounds 18 <= N <= 36: the lower bound is the "
        "literal number of Frobenius classes (g^47 on the 36 F2 classes); "
        "the upper bound 36 is the trivial F2-only bound because 47 is "
        "prime and F2 is the only proper subfield of F_{2^47} among the "
        "tower fields.  Literal g^47 (and also literal g^7) acts as the "
        "IDENTITY on all 25 W(E6) classes, so the F140737488355328 "
        "Frobenius partition equals the q=2 W(E6)-class partition and "
        "hence the F128 partition.  F128=F_{2^7} is NOT a subfield of "
        "F_{2^47} (7 does not divide 47), so this equality is a class-map "
        "coincidence and gives no stronger upper bound.",
        "F281474976710656 upper bound 19: the stored 'F4096 closure' is the "
        "transitive closure of F16- and F64-isomorphisms (F16, F64 are "
        "subfields of F4096 and of F_{2^48}); it is NOT an enumeration of "
        "F4096-specific isomorphisms, and no actual F4096/F256/F65536 "
        "isomorphism search is stored.  The bound is nevertheless sound: "
        "the 19 components cover the 36 reps, each lies inside one "
        "F_{2^48}-Frobenius class, and 19 is the join of the F16 (22) and "
        "F64 (21) iso closures.  Since F256=F_{2^8} and F65536=F_{2^16} "
        "are also subfields of F_{2^48} (8 | 48, 16 | 48), any genuine "
        "F256/F65536 isomorphisms beyond the F16/F64-generated ones (or "
        "any F4096-specific isomorphisms) would MERGE some of the 19 "
        "components and could lower the upper bound below 19.  The stored "
        "F256/F65536 closure data is only the 22-component F16 closure, "
        "so it leaves 19 unchanged.  19 is valid, not proved tight.",
        "F281474976710656 partition equals F16777216's: F16777216=F_{2^24} "
        "IS a subfield of F_{2^48} (24 | 48), and literal g^48 and g^24 "
        "class maps agree on all 25 classes (also g^48 = (g^24)^2); the "
        "equality was checked literally, not assumed from subfield "
        "inclusion.  F140737488355328's equality with F128 is NOT a "
        "subfield phenomenon (see above).",
        "48 mod order is {0,3,8}: k=0 -> C1 for orders 1,2,3,4,6,8,12; "
        "k=3 -> power[3] for orders 5,9; k=8 -> power[2][power[4][c]] for "
        "order 10.  The non-obvious k=7,11 -> class(g) claim for 47 is "
        "literally true on all 25 classes (e.g. g^7 ~ g for order 8/10 "
        "and g^11=g^{-1} ~ g for order 12); verified by explicit traces, "
        "orders and cycle types, not inferred.",
        "Line counts: for F140737488355328 the displayed formula reduces "
        "to c1 because no 27-line cycle length is divisible by 47 (max "
        "cycle length 27), so there are no 27-line orbits; for "
        "F281474976710656 the formula sums d*c_d over cycle lengths d | 48 "
        "(1,2,3,4,6,8,12,16,24; d=48 impossible).  Both formulas were "
        "checked against literal fixed-line counts of g^47/g^48 on all 25 "
        "classes and all 36 reps; the 30 orbits with 27 F_{2^48}-lines "
        "are exactly the reps in Frobenius class C1.",
        "q=2..64 exact isomorphism-class counts, invariants_complete/aut "
        "metadata and the older closure bounds are prior-round results; "
        "this verifier checks them against the stored artifacts/row values, "
        "checks stored closure blocks against literal Frobenius partitions, "
        "and does direct F2/F4/F8 point counts, but does not redo those "
        "classifications.  The F48 upper bound 19 rests on the prior-round "
        "F16/F64 isomorphism-class artifacts, not re-derived from the "
        "cubic forms here.",
    ]

    elapsed = time.time() - t0
    agreement = not failures
    out = {
        "verifier": os.path.basename(__file__),
        "subject": "Round-44 independent verification: F140737488355328 "
                   "and F281474976710656 base changes (K2993), 48-field "
                   "tower_summary (K2977)",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "checks": checks,
        "failures": failures,
        "concerns": concerns,
        "elapsed_seconds": round(elapsed, 3),
        "info": info,
    }
    out_path = os.path.join(
        OUT, "verify_f140737488355328_f281474976710656_geometry.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("agreement:", agreement, "checks:", len(checks),
          "passed:", sum(1 for v in checks.values() if v),
          "elapsed:", round(elapsed, 2))
    if failures:
        for f in failures[:12]:
            print("FAIL:", f["check"], f["detail"][:500])
    print("F140737488355328 sizes:", info["f140737488355328"]
          ["frobenius_class_sizes"])
    print("F140737488355328 orbits:", info["f140737488355328"]
          ["orbits_with_27_lines"])
    print("F281474976710656 sizes:", info["f281474976710656"]
          ["frobenius_class_sizes"])
    print("F281474976710656 orbits:", info["f281474976710656"]
          ["orbits_with_27_lines"])
    print("closure join:", info["f281474976710656"]["closure"]
          ["join_F16_F64"], info["f281474976710656"]["closure"]["join_all"])
    print("tower groups:", info["tower_summary"]["same_partition_groups"])
    print("timings:", {"total": round(elapsed, 2)})
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
