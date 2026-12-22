"""Independent verification of Round-38: F137438953472 and F274877906944 base changes.

Verifies, without importing f137438953472_f274877906944_census.py or
tower_summary.py:
  output/f137438953472_base_change_geometry.json (K2987),
  output/f274877906944_base_change_geometry.json (K2987),
  output/tower_summary.json (K2977, 38 rows).

Method
------
1. Enumerate W(E6) from e6.generators()/e6.enumerate_group() (51840
   permutations of the 27 lines) and label EVERY element by the independent
   signature (order, exact trace from e6.TraceOracle, 27-line cycle type)
   from field_spectrum.json.  Check the 25 signatures are unique and the
   literal class sizes equal field_spectrum.json's `size`.
2. For every one of the 51840 elements compute literal g^1,...,g^38 by
   repeated composition (no power-map lookup) and check that the class of
   g^k depends only on the class of g for every k=1..38.  Check literal
   traces, orders and cycle types of g^19, g^37, g^38 against the target
   class on all 25 classes, the literal square (g^19)^2 = g^38, and all
   class-map claims:
       g^37: 37 mod order in {0,1,2,5,7}; k=0 -> C1, k=7 -> g (C25),
           k=5 -> power[5] (C20), k=2 -> power[2] (C15), k=1 -> c;
           identity iff order divides 37.
       g^38: g^19 ~ g; literal g^38 = power[2][c] = literal g^2 class =
           literal g^14 class; identity iff order divides 38.
3. Rebuild all 36 rows, partitions, point/line histograms, t-value sets,
   27-line orbit lists and bounds for both fields and compare against the
   stored JSONs and hard-coded Round-38 constants.  F137438953472 partition
   is compared with literal g^7 and stored F128/F2; F274877906944 partition
   with literal g^14, literal g^2 and stored F16384/F4.  The F4 isomorphism
   closure (25 components) is rebuilt from f4_isomorphism_classes.json and
   checked to lie inside F274877906944 Frobenius classes, giving
   10 <= N_F274877906944 <= 25; F137438953472 has only the trivial 18..36.
4. Rebuild all 38 tower_summary rows from the literal class maps g^e
   (q = 2^e, e = 1..38), comparing every field: q, degree, #Frobenius
   classes, exact/bounded iso counts, #27-line orbits, t-values, point range,
   partition sizes, metadata; for every non-exact field check its stored
   bounds/closure block against the literal Frobenius partition; recompute
   same_partition_groups and the two updated groups.
5. Small-q sanity: direct evaluation of the 36 stored F2 cubic forms at all
   15 nonzero points of F2^4, 85 points of P^3(F4) and 585 points of
   P^3(F8), checking q^2+1+q*t against the stored q=2/F4/F8 geometry rows;
   and compare literal g^e partitions with every stored per-field partition
   for all 38 fields.

Writes only output/verify_f137438953472_f274877906944_geometry.json.
Run:  uv run --locked python -B verify_f137438953472_f274877906944_geometry.py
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
Q37 = 137438953472             # 2^37
Q38 = 274877906944             # 2^38
BASE37 = Q37 * Q37 + 1         # 18889465931203702947841
BASE38 = Q38 * Q38 + 1         # 75557863725364567605249
QS = [2 ** e for e in range(1, 39)]   # 38 values, q=2^e, e=1..38

# Round-38 claimed constants, hard-coded so a changed JSON cannot move them.
EXPECTED_SIZES_37 = {
    "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4, "C14": 2,
    "C15": 2, "C16": 1, "C17": 1, "C18": 2, "C19": 1, "C20": 6,
    "C21": 1, "C22": 2, "C23": 2, "C24": 2, "C25": 2,
}
EXPECTED_POINT_HIST_37 = {
    18889465931203702947841: 1, 18889465931341141901313: 3,
    18889465931478580854785: 8, 18889465931616019808257: 11,
    18889465931753458761729: 9, 18889465931890897715201: 2,
    18889465932028336668673: 1, 18889465932165775622145: 1,
}
EXPECTED_LINE_HIST_37 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_T37 = [-2, -1, 0, 1, 2, 3, 4, 5]
EXPECTED_MIN_POINTS_37 = 18889465931203702947841
EXPECTED_MAX_POINTS_37 = 18889465932165775622145
EXPECTED_ORBITS_37 = []
STMT37 = ("18 <= N_F137438953472 <= 36 (F137438953472-Frobenius classes; "
          "trivial upper bound \u2014 F137438953472 has only F2 as subfield "
          "of our fields)")

EXPECTED_SIZES_38 = {
    "C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2, "C9": 4, "C11": 2,
    "C12": 4, "C14": 2, "C15": 4,
}
EXPECTED_POINT_HIST_38 = {
    75557863725364567605249: 2, 75557863725914323419137: 2,
    75557863726189201326081: 6, 75557863726464079233025: 8,
    75557863726738957139969: 9, 75557863727013835046913: 7,
    75557863727838468767745: 2,
}
EXPECTED_LINE_HIST_38 = {0: 12, 1: 2, 2: 4, 3: 6, 7: 3, 9: 7, 27: 2}
EXPECTED_T38 = [-2, 0, 1, 2, 3, 4, 7]
EXPECTED_MIN_POINTS_38 = 75557863725364567605249
EXPECTED_MAX_POINTS_38 = 75557863727838468767745
EXPECTED_ORBITS_38 = [66880, 66881]
EXPECTED_CLOSURE_SIZES_38 = {"1": 16, "2": 8, "4": 1}
STMT38 = ("10 <= N_F274877906944 <= 25 (F274877906944-Frobenius classes; "
          "F4 closure 25)")
CLOSURE38 = ("F4-isomorphisms (25 classes; persist since F4 subset "
             "F274877906944); F524288 iso classes are not computed")

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648, 137438953472],
    [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
    [8, 2097152, 8589934592],
    [16, 268435456],
    [32, 33554432, 34359738368],
    [256, 65536, 4294967296],
    [512, 134217728],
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
    "class_power_map.json", "f4_isomorphism_classes.json",
    "f4_base_change_geometry.json", "q2_geometric_fingerprints.json",
    "f137438953472_base_change_geometry.json",
    "f274877906944_base_change_geometry.json", "tower_summary.json",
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
    f4_iso = load_json("f4_isomorphism_classes.json")
    f4_geo = load_json("f4_base_change_geometry.json")
    q2_geo = load_json("q2_geometric_fingerprints.json")
    g37 = load_json("f137438953472_base_change_geometry.json")
    g38 = load_json("f274877906944_base_change_geometry.json")
    tower = load_json("tower_summary.json")
    f128_geo = load_json("f128_base_change_geometry.json")
    f16384_geo = load_json("f16384_base_change_geometry.json")
    field_geo = {q: load_json("f%d_base_change_geometry.json" % q)
                 for q in QS if q >= 8}

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    label_to_idx = {l: i for i, l in enumerate(labels)}
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    coeffs = {int(o["rep"]): list(o["rep_coefficients"])
              for o in iso["orbits"]}
    NREPS = len(reps)
    NCLS = len(labels)

    input_names = ["f137438953472_f274877906944_census.py",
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

    # ------------------------------------------------- field arithmetic claims
    check("f137438953472_is_2_to_37_and_37_prime",
          Q37 == 2 ** 37 and is_prime(37), Q37)
    check("f274877906944_is_2_to_38", Q38 == 2 ** 38, Q38)
    sub37 = [q for q in QS if q < Q37 and 37 % (q.bit_length() - 1) == 0]
    sub38 = [q for q in QS if q < Q38 and 38 % (q.bit_length() - 1) == 0]
    check("f137438953472_proper_subfields_among_our_fields_only_F2",
          sub37 == [2], sub37)
    check("f274877906944_proper_subfields_F2_F4_F524288",
          sub38 == [2, 4, 524288], sub38)
    check("f274877906944_contains_F4_and_F524288",
          Q38 % 4 == 0 and 38 % 2 == 0 and 38 % 19 == 0
          and 524288 == 2 ** 19, {"38_mod_2": 38 % 2, "38_mod_19": 38 % 19})

    f2_present = sorted(set(cls_f2.values()), key=lambda s: int(s[1:]))
    f2_expected_present = sorted(
        [l for l in labels if pc[l].get("P_at_2", 0) > 0],
        key=lambda s: int(s[1:]))
    check("f2_36_orbits_and_present_classes_match_P_at_2_positive",
          NREPS == 36 and len(set(reps)) == 36
          and f2_present == f2_expected_present
          and len(f2_present) == 18,
          {"n_reps": len(reps), "n_present": len(f2_present),
           "present": f2_present, "expected": f2_expected_present})
    check("field_spectrum_25_classes_sizes_sum_51840",
          NCLS == 25 and sum(pc[l]["size"] for l in labels) == 51840,
          sum(pc[l]["size"] for l in labels))
    orders = {l: pc[l]["order"] for l in labels}
    check("no_class_order_divisible_by_37_or_19",
          all(orders[l] % 37 and orders[l] % 19 for l in labels),
          {l: orders[l] for l in labels
           if orders[l] % 37 == 0 or orders[l] % 19 == 0})

    # ---------------------------------------- independent W(E6) action
    gens = e6.generators()
    G = e6.enumerate_group(gens)
    elements = list(G.keys())
    nG = len(elements)
    srg_ok, srg_rep = e6.srg_check()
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
          all(by_label_idx[label_to_idx[l]] for l in labels),
          [l for l in labels if not by_label_idx[label_to_idx[l]]])
    rep_element_index = {l: by_label_idx[label_to_idx[l]][0] for l in labels}
    perm_to_index = {p: i for i, p in enumerate(elements)}

    # -------------------- literal g^1..g^38 over ALL 51840 elements
    powers = {k: [-1] * nG for k in range(1, 39)}
    for i, p in enumerate(elements):
        powers[1][i] = elem_label_idx[i]
        cur = p
        for k in range(2, 39):
            cur = e6.compose(cur, p)
            powers[k][i] = elem_label_idx[perm_to_index[cur]]
    check("literal_powers_g1_to_g38_all_51840_stay_in_25_classes",
          all(0 <= powers[k][i] for k in range(1, 39)
              for i in range(nG)), None)

    lit_idx = {k: [powers[k][rep_element_index[l]] for l in labels]
               for k in range(1, 39)}
    const_bad = []
    for k in range(1, 39):
        row = powers[k]
        lk = lit_idx[k]
        for i in range(nG):
            if row[i] != lk[elem_label_idx[i]]:
                const_bad.append({"k": k, "i": i})
                if len(const_bad) >= 5:
                    break
        if len(const_bad) >= 5:
            break
    check("literal_power_class_map_constant_on_all_51840_elements_k1_38",
          not const_bad, const_bad)
    lit_map = {k: {labels[a]: labels[lit_idx[k][a]] for a in range(NCLS)}
               for k in range(1, 39)}

    check("stored_class_power_map_k1_to_6_equals_literal",
          all(pm["power"][str(k)] == lit_map[k] for k in range(1, 7)),
          [k for k in range(1, 7) if pm["power"][str(k)] != lit_map[k]])
    check("g_order_identity_for_all_25_classes",
          all(lit_map[pc[l]["order"]][l] == "C1" for l in labels),
          {l: lit_map[pc[l]["order"]][l] for l in labels
           if lit_map[pc[l]["order"]][l] != "C1"})

    # --------------------- literal g^k table for the 25 classes
    rep_keys = (1, 2, 5, 7, 14, 19, 37, 38)
    literal_table = {}
    for l in labels:
        p = elements[rep_element_index[l]]
        row = {"class": l, "order": pc[l]["order"],
               "trace": pc[l]["trace"],
               "cycle_type": list(pc[l]["cycle_type_27"])}
        cur = p
        for k in range(1, 39):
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
                                    reverse=True))):
                bad_trace.append({"class": l, "k": k, "got": got,
                                  "target": target})
    check("literal_gk_traces_orders_cycletypes_equal_target_class_k_in_rep_keys",
          not bad_trace, bad_trace[:5])

    # --------------------- order / residue / class-map claim checks
    mods37 = sorted({37 % orders[l] for l in labels})
    mods38 = sorted({38 % orders[l] for l in labels})
    check("37_mod_order_values_are_0_1_2_5_7",
          mods37 == [0, 1, 2, 5, 7], mods37)
    check("38_mod_order_values_are_0_2_3_6_8",
          mods38 == [0, 2, 3, 6, 8], mods38)
    by_order_mod37 = defaultdict(set)
    for l in labels:
        by_order_mod37[orders[l]].add(37 % orders[l])
    check("37_mod_order_by_order_matches_census_docstring",
          {d: sorted(v) for d, v in by_order_mod37.items()}
          == {1: [0], 2: [1], 3: [1], 4: [1], 5: [2], 6: [1],
              8: [5], 9: [1], 10: [7], 12: [1]},
          {d: sorted(v) for d, v in by_order_mod37.items()})

    check("g37_equals_g_k_with_k_37_mod_order_all25",
          all(lit_map[37][l]
              == ("C1" if 37 % orders[l] == 0
                  else lit_map[37 % orders[l]][l]) for l in labels),
          {l: [lit_map[37][l], lit_map[37 % orders[l]][l]]
           for l in labels if 37 % orders[l] != 0
           and lit_map[37][l] != lit_map[37 % orders[l]][l]})
    check("g38_equals_g_k_with_k_38_mod_order_all25",
          all(lit_map[38][l]
              == ("C1" if 38 % orders[l] == 0
                  else lit_map[38 % orders[l]][l]) for l in labels),
          {l: [lit_map[38][l], lit_map[38 % orders[l]][l]]
           for l in labels if 38 % orders[l] != 0
           and lit_map[38][l] != lit_map[38 % orders[l]][l]})

    def formula37(l):
        d = orders[l]
        k = 37 % d
        if k == 0:
            return "C1"
        if k == 7:
            return l
        return pm["power"][str(k)][l]

    bad_formula37 = {l: [lit_map[37][l], formula37(l)] for l in labels
                     if lit_map[37][l] != formula37(l)}
    check("literal_g37_equals_census_k_rule_formula_all25",
          not bad_formula37, bad_formula37)
    check("literal_g37_class_map_is_identity_on_all_25_classes",
          all(lit_map[37][l] == l for l in labels),
          {l: lit_map[37][l] for l in labels if lit_map[37][l] != l})
    rem7 = sorted(l for l in labels if 37 % orders[l] == 7)
    check("rem7_classes_are_C25_and_literal_g7_equals_g",
          rem7 == ["C25"] and all(lit_map[7][l] == l for l in rem7), rem7)
    rem5 = sorted(l for l in labels if 37 % orders[l] == 5)
    check("rem5_classes_are_C20_and_literal_g37_equals_power5",
          rem5 == ["C20"]
          and all(lit_map[37][l] == pm["power"]["5"][l] == l
                  for l in rem5), rem5)
    rem2 = sorted(l for l in labels if 37 % orders[l] == 2)
    check("rem2_classes_are_C15_and_literal_g37_equals_power2",
          rem2 == ["C15"]
          and all(lit_map[37][l] == pm["power"]["2"][l] == l
                  for l in rem2), rem2)
    check("g37_identity_class_iff_order_divides_37_all25",
          all((lit_map[37][l] == "C1") == (37 % orders[l] == 0)
              for l in labels))

    check("literal_g19_class_equals_class_g_all25",
          all(lit_map[19][l] == l for l in labels),
          {l: lit_map[19][l] for l in labels if lit_map[19][l] != l})
    check("literal_g38_class_equals_power2_of_literal_g19_all25",
          all(lit_map[38][l] == pm["power"]["2"][lit_map[19][l]]
              for l in labels),
          {l: [lit_map[38][l], pm["power"]["2"][lit_map[19][l]]]
           for l in labels
           if lit_map[38][l] != pm["power"]["2"][lit_map[19][l]]})
    check("literal_g38_class_equals_stored_power2_all25",
          all(lit_map[38][l] == pm["power"]["2"][l] for l in labels),
          {l: [lit_map[38][l], pm["power"]["2"][l]] for l in labels
           if lit_map[38][l] != pm["power"]["2"][l]})
    check("literal_g38_class_equals_literal_g14_and_g2_all25",
          all(lit_map[38][l] == lit_map[14][l] == lit_map[2][l]
              for l in labels),
          {l: [lit_map[38][l], lit_map[14][l], lit_map[2][l]]
           for l in labels
           if not (lit_map[38][l] == lit_map[14][l] == lit_map[2][l])})
    check("g38_identity_class_iff_order_divides_38_all25",
          all((lit_map[38][l] == "C1") == (38 % orders[l] == 0)
              for l in labels))

    square_bad = []
    for l in labels:
        p = elements[rep_element_index[l]]
        p19 = p
        for _ in range(2, 20):
            p19 = e6.compose(p19, p)
        sq = e6.compose(p19, p19)
        ct = cycle_type(sq)
        tr = oracle.trace_num(sq) // den
        target = lit_map[38][l]
        if (lit_map[19][l] != literal_table[l]["g19"]["class"]
                or order_of_ct(ct) != pc[target]["order"]
                or tr != pc[target]["trace"]
                or ct != tuple(sorted(pc[target]["cycle_type_27"],
                                      reverse=True))):
            square_bad.append({"class": l, "target": target})
    check("literal_square_of_g19_equals_g38_trace_cycletype_all25",
          not square_bad, square_bad[:5])

    # =================================================== F137438953472
    rows37 = []
    row37_bad = []
    divisors37 = (1, 37)
    for rep in reps:
        l = cls_f2[rep]
        c37 = lit_map[37][l]
        t = pc[c37]["trace"]
        npts = BASE37 + Q37 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_formula = sum(d * cc.get(d, 0) for d in divisors37)
        nl_lit = literal_table[l]["g37"]["cycle_type"].count(1)
        if nl_lit != nl_formula:
            row37_bad.append({"rep": rep, "literal_fixed_lines": nl_lit,
                              "formula": nl_formula})
        rows37.append({
            "rep": rep, "class_f2": l, "class_f137438953472": c37,
            "t37": t, "n_points_f137438953472": npts,
            "n_lines_f137438953472": nl_formula,
        })
    check("f137_line_formula_c1_37c37_equals_literal_fixed_lines",
          not row37_bad, row37_bad[:5])
    line37_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors37)
        fixed = literal_table[l]["g37"]["cycle_type"].count(1)
        if nl != fixed:
            line37_all_bad.append({"class": l, "formula": nl,
                                   "fixed": fixed})
    check("f137_line_formula_equals_literal_fixed_lines_all_25_classes",
          not line37_all_bad, line37_all_bad[:5])
    check("f137_rebuilt_rows_equal_stored_rows",
          rows37 == g37["rows"],
          [i for i, (a, b) in enumerate(zip(rows37, g37["rows"]))
           if a != b][:5])
    check("f137_row_count_36", len(rows37) == 36 == len(g37["rows"]),
          len(rows37))

    by37 = defaultdict(list)
    for r in rows37:
        by37[r["class_f137438953472"]].append(r["rep"])
    sizes37 = {k: len(v) for k, v in sorted(
        by37.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps37 = {k: sorted(v) for k, v in sorted(
        by37.items(), key=lambda kv: int(kv[0][1:]))}
    check("f137_18_frobenius_classes", len(by37) == 18, len(by37))
    check("f137_frobenius_class_sizes_equal_claim",
          sizes37 == EXPECTED_SIZES_37, sizes37)
    check("f137_stored_frobenius_block_equals_recomputed",
          g37["f137438953472_frobenius_classes"]["n"] == len(by37)
          and g37["f137438953472_frobenius_classes"]["sizes"] == sizes37
          and g37["f137438953472_frobenius_classes"]["class_to_reps"]
          == class_to_reps37,
          g37["f137438953472_frobenius_classes"])

    point_hist37 = dict(Counter(r["n_points_f137438953472"]
                                for r in rows37))
    line_hist37 = dict(Counter(r["n_lines_f137438953472"]
                               for r in rows37))
    check("f137_point_histogram_equals_claim",
          point_hist37 == EXPECTED_POINT_HIST_37, point_hist37)
    check("f137_line_histogram_equals_claim",
          line_hist37 == EXPECTED_LINE_HIST_37, line_hist37)
    check("f137_stored_point_histogram_equals_recomputed",
          int_hist(g37["point_count_histogram"]) == point_hist37,
          g37["point_count_histogram"])
    check("f137_stored_line_histogram_equals_recomputed",
          int_hist(g37["line_count_histogram"]) == line_hist37,
          g37["line_count_histogram"])
    check("f137_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f137438953472"]
              == Q37 * Q37 + 1 + Q37 * r["t37"] for r in rows37)
          and all(r["n_points_f137438953472"] > 0 for r in rows37), None)
    check("f137_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f137438953472"] <= 27 for r in rows37), None)

    orbits27_37 = sorted(r["rep"] for r in rows37
                         if r["n_lines_f137438953472"] == 27)
    reps_C1_37 = sorted(rep for rep in reps
                        if lit_map[37][cls_f2[rep]] == "C1")
    check("f137_27_line_orbits_equal_claim_none",
          orbits27_37 == EXPECTED_ORBITS_37 == [],
          orbits27_37)
    check("f137_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_37 == reps_C1_37 and "C1" not in by37,
          {"n_lines": orbits27_37, "C1": reps_C1_37})
    tvals37 = sorted({r["t37"] for r in rows37})
    check("f137_t37_values_equal_claim", tvals37 == EXPECTED_T37, tvals37)

    parts37 = {k: sorted(v) for k, v in by37.items()}
    f128_stored = {k: sorted(v) for k, v in
                   f128_geo["f128_frobenius_classes"]
                   ["class_to_reps"].items()}
    g7_parts = blocks_from_lit(lit_map[7], iso)
    g1_parts = blocks_from_lit(lit_map[1], iso)
    check("f137_partition_equals_f128_stored_partition",
          parts37 == f128_stored,
          {k: [parts37.get(k), f128_stored.get(k)]
           for k in set(parts37) | set(f128_stored)
           if parts37.get(k) != f128_stored.get(k)})
    check("f137_partition_equals_literal_g7_partition",
          parts37 == g7_parts,
          {k: [parts37.get(k), g7_parts.get(k)]
           for k in set(parts37) | set(g7_parts)
           if parts37.get(k) != g7_parts.get(k)})
    check("f128_stored_partition_equals_literal_g7_partition",
          f128_stored == g7_parts, None)
    check("f137_partition_equals_f2_class_partition_literal_g1",
          parts37 == g1_parts and g1_parts == blocks_from_lit(lit_map[1], iso),
          None)
    check("f137_partition_equals_f128_flag_is_true",
          g37["partition_equals_f128"] is True)
    check("f137_frobenius_class_sizes_equal_f2_rep_counts",
          sizes37 == {k: len(v) for k, v in g1_parts.items()
                      if k in by37}
          and all(lit_map[37][l] == l
                  for l in set(cls_f2[r] for r in reps)),
          sizes37)

    summary37 = {
        "t37_values": tvals37,
        "min_points": min(r["n_points_f137438953472"] for r in rows37),
        "max_points": max(r["n_points_f137438953472"] for r in rows37),
        "n_orbits_with_27_f137438953472_lines":
            sum(1 for r in rows37 if r["n_lines_f137438953472"] == 27),
        "orbits_with_27_f137438953472_lines": orbits27_37,
        "lower_bound_f137438953472_classes": len(by37),
        "upper_bound_f137438953472_classes": 36,
    }
    check("f137_min_max_points_equal_claim",
          summary37["min_points"] == EXPECTED_MIN_POINTS_37
          and summary37["max_points"] == EXPECTED_MAX_POINTS_37
          and g37["summary"].get("min_points") == EXPECTED_MIN_POINTS_37
          and g37["summary"].get("max_points") == EXPECTED_MAX_POINTS_37,
          [summary37["min_points"], summary37["max_points"]])
    check("f137_summary_block_equals_recomputed",
          g37["summary"] == summary37, g37["summary"])
    g37_checks = {
        "all_36_rows": len(rows37) == 36,
        "eighteen_f137438953472_frobenius_classes": len(by37) == 18,
        "partition_equals_f128": parts37 == f128_stored,
    }
    check("f137_checks_block_equals_recomputed",
          g37["checks"] == g37_checks, g37["checks"])
    check("f137_bounds_block_equals_claim",
          g37["bounds_f137438953472_classes"]
          == {"lower": 18, "upper": 36, "statement": STMT37},
          g37["bounds_f137438953472_classes"])
    check("f137_bounds_valid_18_le_N_le_36",
          18 == len(by37) <= 36, None)
    check("f137_header_fields_and_keys_correct",
          g37["q_from"] == 2 and g37["q_to"] == Q37
          and g37["n_f2_orbits"] == 36
          and "isomorphism_closure" not in g37
          and sorted(g37) == sorted([
              "bounds_f137438953472_classes", "checks",
              "f137438953472_frobenius_classes", "line_count_histogram",
              "n_f2_orbits", "partition_equals_f128",
              "point_count_histogram", "q_from", "q_to", "rows", "source",
              "summary"]),
          sorted(g37))

    info["f137438953472"] = {
        "degree": 37, "q": Q37,
        "n_frobenius_classes": len(by37),
        "frobenius_class_sizes": sizes37,
        "frobenius_class_to_reps": class_to_reps37,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist37.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist37.items())},
        "t37_values": tvals37,
        "min_points": summary37["min_points"],
        "max_points": summary37["max_points"],
        "orbits_with_27_lines": orbits27_37,
        "partition_equals_f128": parts37 == f128_stored,
        "partition_equals_literal_g7": parts37 == g7_parts,
        "partition_equals_f2_literal_g1": parts37 == g1_parts,
        "bounds": [18, 36],
        "rows_equal_stored": rows37 == g37["rows"],
    }

    # =================================================== F274877906944
    # F4 isomorphism closure (25 stored classes; verified as a partition)
    f4_blocks = normalize_blocks(
        [c["members"] for c in f4_iso["f4_isomorphism_classes"]])
    flat_f4 = [x for b in f4_blocks for x in b]
    check("f4_iso_classes_25_cover_36_reps_once",
          len(f4_blocks) == 25
          and f4_iso.get("n_f4_isomorphism_classes") == 25
          and len(f4_iso["f4_isomorphism_classes"]) == 25
          and sorted(flat_f4) == reps
          and len(flat_f4) == len(set(flat_f4)),
          {"n_components": len(f4_blocks), "n_flat": len(flat_f4)})
    f4_partition_stored = {e["square_class"]: sorted(e["reps"])
                           for e in f4_geo["partition_by_square_class"]}
    g2_parts = blocks_from_lit(lit_map[2], iso)
    check("f4_stored_partition_equals_literal_g2_partition",
          f4_partition_stored == g2_parts,
          {k: [f4_partition_stored.get(k), g2_parts.get(k)]
           for k in set(f4_partition_stored) | set(g2_parts)
           if f4_partition_stored.get(k) != g2_parts.get(k)})
    check("f4_partition_square_class_labels_equal_literal_g2_class",
          all(e["square_class"] == lit_map[2][cls_f2[rep]]
              for e in f4_geo["partition_by_square_class"]
              for rep in e["reps"]), None)
    check("each_f4_iso_class_inside_one_f4_frobenius_class",
          all(len({lit_map[2][cls_f2[r]] for r in b}) == 1
              for b in f4_blocks), None)

    rows38 = []
    row38_bad = []
    divisors38 = (1, 2, 19, 38)
    for rep in reps:
        l = cls_f2[rep]
        c38 = lit_map[38][l]
        t = pc[c38]["trace"]
        npts = BASE38 + Q38 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_formula = sum(d * cc.get(d, 0) for d in divisors38)
        nl_lit = literal_table[l]["g38"]["cycle_type"].count(1)
        if nl_lit != nl_formula:
            row38_bad.append({"rep": rep, "literal_fixed_lines": nl_lit,
                              "formula": nl_formula})
        rows38.append({
            "rep": rep, "class_f2": l, "class_f274877906944": c38,
            "t38": t, "n_points_f274877906944": npts,
            "n_lines_f274877906944": nl_formula,
        })
    check("f274_line_formula_c1_2c2_19c19_38c38_equals_literal_fixed_lines",
          not row38_bad, row38_bad[:5])
    line38_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors38)
        fixed = literal_table[l]["g38"]["cycle_type"].count(1)
        if nl != fixed:
            line38_all_bad.append({"class": l, "formula": nl,
                                   "fixed": fixed})
    check("f274_line_formula_equals_literal_fixed_lines_all_25_classes",
          not line38_all_bad, line38_all_bad[:5])
    check("f274_rebuilt_rows_equal_stored_rows",
          rows38 == g38["rows"],
          [i for i, (a, b) in enumerate(zip(rows38, g38["rows"]))
           if a != b][:5])
    check("f274_row_count_36", len(rows38) == 36 == len(g38["rows"]),
          len(rows38))

    by38 = defaultdict(list)
    for r in rows38:
        by38[r["class_f274877906944"]].append(r["rep"])
    sizes38 = {k: len(v) for k, v in sorted(
        by38.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps38 = {k: sorted(v) for k, v in sorted(
        by38.items(), key=lambda kv: int(kv[0][1:]))}
    check("f274_10_frobenius_classes", len(by38) == 10, len(by38))
    check("f274_frobenius_class_sizes_equal_claim",
          sizes38 == EXPECTED_SIZES_38, sizes38)
    check("f274_stored_frobenius_block_equals_recomputed",
          g38["f274877906944_frobenius_classes"]["n"] == len(by38)
          and g38["f274877906944_frobenius_classes"]["sizes"] == sizes38
          and g38["f274877906944_frobenius_classes"]["class_to_reps"]
          == class_to_reps38,
          g38["f274877906944_frobenius_classes"])

    point_hist38 = dict(Counter(r["n_points_f274877906944"]
                                for r in rows38))
    line_hist38 = dict(Counter(r["n_lines_f274877906944"]
                               for r in rows38))
    check("f274_point_histogram_equals_claim",
          point_hist38 == EXPECTED_POINT_HIST_38, point_hist38)
    check("f274_line_histogram_equals_claim",
          line_hist38 == EXPECTED_LINE_HIST_38, line_hist38)
    check("f274_stored_point_histogram_equals_recomputed",
          int_hist(g38["point_count_histogram"]) == point_hist38,
          g38["point_count_histogram"])
    check("f274_stored_line_histogram_equals_recomputed",
          int_hist(g38["line_count_histogram"]) == line_hist38,
          g38["line_count_histogram"])
    check("f274_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f274877906944"]
              == Q38 * Q38 + 1 + Q38 * r["t38"] for r in rows38)
          and all(r["n_points_f274877906944"] > 0 for r in rows38), None)
    check("f274_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f274877906944"] <= 27 for r in rows38), None)

    orbits27_38 = sorted(r["rep"] for r in rows38
                         if r["n_lines_f274877906944"] == 27)
    reps_C1_38 = sorted(rep for rep in reps
                        if lit_map[38][cls_f2[rep]] == "C1")
    check("f274_27_line_orbits_equal_claim",
          orbits27_38 == EXPECTED_ORBITS_38, orbits27_38)
    check("f274_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_38 == reps_C1_38 and orbits27_38 == by38.get("C1"),
          {"n_lines": orbits27_38, "C1": reps_C1_38})
    tvals38 = sorted({r["t38"] for r in rows38})
    check("f274_t38_values_equal_claim", tvals38 == EXPECTED_T38, tvals38)

    parts38 = {k: sorted(v) for k, v in by38.items()}
    f16384_stored = {k: sorted(v) for k, v in
                     f16384_geo["f16384_frobenius_classes"]
                     ["class_to_reps"].items()}
    g14_parts = blocks_from_lit(lit_map[14], iso)
    check("f274_partition_equals_f16384_stored_partition",
          parts38 == f16384_stored,
          {k: [parts38.get(k), f16384_stored.get(k)]
           for k in set(parts38) | set(f16384_stored)
           if parts38.get(k) != f16384_stored.get(k)})
    check("f274_partition_equals_literal_g14_partition",
          parts38 == g14_parts,
          {k: [parts38.get(k), g14_parts.get(k)]
           for k in set(parts38) | set(g14_parts)
           if parts38.get(k) != g14_parts.get(k)})
    check("f16384_stored_partition_equals_literal_g14_partition",
          f16384_stored == g14_parts, None)
    check("f274_partition_equals_f4_partition_stored_and_literal_g2",
          parts38 == f4_partition_stored == g2_parts, None)
    check("f274_partition_equals_f16384_flag_is_true",
          g38["partition_equals_f16384"] is True)

    # closure containment / union
    comp_bad38 = [b for b in f4_blocks
                  if len({lit_map[38][cls_f2[r]] for r in b}) != 1]
    check("each_f4_iso_component_inside_one_f274_frobenius_class",
          not comp_bad38, comp_bad38[:5])
    union_bad38 = []
    for lab in labels:
        part = set(rep for rep in reps
                   if lit_map[38][cls_f2[rep]] == lab)
        got = set()
        for b in f4_blocks:
            if lit_map[38][cls_f2[b[0]]] == lab:
                got.update(b)
        if got != part:
            union_bad38.append({"class": lab, "part": sorted(part),
                                "got": sorted(got)})
    check("every_f274_frobenius_class_is_union_of_f4_iso_components",
          not union_bad38, union_bad38[:3])
    closure38 = g38["isomorphism_closure"]
    check("f274_stored_closure_components_equal_f4_iso_classes",
          normalize_blocks(closure38["components"]) == f4_blocks, None)
    check("f274_stored_closure_metadata_correct",
          closure38["n_components"] == 25 == len(f4_blocks)
          and closure38[
              "each_component_inside_one_f274877906944_frobenius_class"]
          is True
          and closure38["closure_of"] == CLOSURE38,
          {k: v for k, v in closure38.items() if k != "components"})
    check("f274_closure_component_sizes_match_claim_pattern",
          {str(k): v for k, v in sorted(Counter(
              len(b) for b in f4_blocks).items())}
          == EXPECTED_CLOSURE_SIZES_38,
          {str(k): v for k, v in sorted(Counter(
              len(b) for b in f4_blocks).items())})
    check("f274_closure_refines_f274_frobenius_partition",
          not comp_bad38 and not union_bad38, None)
    check("f274_closure_25_upper_bound_valid_given_subfield_F4",
          Q38 % 2 == 0 and len(f4_blocks) == 25
          and 10 == len(by38) <= len(f4_blocks) == 25, None)

    summary38 = {
        "t38_values": tvals38,
        "min_points": min(r["n_points_f274877906944"] for r in rows38),
        "max_points": max(r["n_points_f274877906944"] for r in rows38),
        "n_orbits_with_27_f274877906944_lines":
            sum(1 for r in rows38 if r["n_lines_f274877906944"] == 27),
        "orbits_with_27_f274877906944_lines": orbits27_38,
        "lower_bound_f274877906944_classes": len(by38),
        "upper_bound_f274877906944_classes": len(f4_blocks),
        "partition_equals_f16384": parts38 == f16384_stored,
    }
    check("f274_min_max_points_equal_claim",
          summary38["min_points"] == EXPECTED_MIN_POINTS_38
          and summary38["max_points"] == EXPECTED_MAX_POINTS_38
          and g38["summary"].get("min_points") == EXPECTED_MIN_POINTS_38
          and g38["summary"].get("max_points") == EXPECTED_MAX_POINTS_38,
          [summary38["min_points"], summary38["max_points"]])
    check("f274_summary_block_equals_recomputed",
          g38["summary"] == summary38, g38["summary"])
    g38_checks = {
        "all_36_rows": len(rows38) == 36,
        "ten_f274877906944_frobenius_classes": len(by38) == 10,
        "partition_equals_f16384": parts38 == f16384_stored,
        "f4_closure_25_components_inside_frobenius_classes":
            not comp_bad38 and not union_bad38,
    }
    check("f274_checks_block_equals_recomputed",
          g38["checks"] == g38_checks, g38["checks"])
    check("f274_bounds_block_equals_claim",
          g38["bounds_f274877906944_classes"]
          == {"lower": 10, "upper": 25, "statement": STMT38},
          g38["bounds_f274877906944_classes"])
    check("f274_bounds_valid_10_le_N_le_25",
          10 == len(by38) <= len(f4_blocks) == 25, None)
    check("f274_header_fields_and_keys_correct",
          g38["q_from"] == 2 and g38["q_to"] == Q38
          and g38["n_f2_orbits"] == 36
          and sorted(g38) == sorted([
              "bounds_f274877906944_classes", "checks",
              "f274877906944_frobenius_classes", "isomorphism_closure",
              "line_count_histogram", "n_f2_orbits",
              "partition_equals_f16384", "point_count_histogram",
              "q_from", "q_to", "rows", "source", "summary"]),
          sorted(g38))

    info["f274877906944"] = {
        "degree": 38, "q": Q38,
        "n_frobenius_classes": len(by38),
        "frobenius_class_sizes": sizes38,
        "frobenius_class_to_reps": class_to_reps38,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist38.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist38.items())},
        "t38_values": tvals38,
        "min_points": summary38["min_points"],
        "max_points": summary38["max_points"],
        "orbits_with_27_lines": orbits27_38,
        "partition_equals_f16384": parts38 == f16384_stored,
        "partition_equals_literal_g14": parts38 == g14_parts,
        "partition_equals_f4_literal_g2": parts38 == g2_parts,
        "closure": {
            "n_components": len(f4_blocks),
            "components": f4_blocks,
            "component_sizes": {str(k): v for k, v in sorted(Counter(
                len(b) for b in f4_blocks).items())},
            "closure_of": closure38["closure_of"],
            "each_component_inside_one_f274_frobenius_class":
                not comp_bad38,
            "every_frobenius_class_union_of_components": not union_bad38,
        },
        "bounds": [10, 25],
        "rows_equal_stored": rows38 == g38["rows"],
    }

    # ------------------------------------------- literal class-map evidence
    info["w_e6_group"] = {
        "order": nG,
        "distinct": len(set(elements)),
        "elements_labeled_with_a_class": nG - len(unlabeled),
        "class_sizes_literal": {l: counts[label_to_idx[l]] for l in labels},
        "class_sizes_equal_field_spectrum":
            all(counts[label_to_idx[l]] == pc[l]["size"] for l in labels),
        "signature_unique": len(sig_to_idx) == 25,
    }
    info["literal_class_maps"] = {
        "orders": orders,
        "37_mod_order_set": mods37,
        "38_mod_order_set": mods38,
        "37_mod_by_order": {str(d): sorted(v) for d, v in
                            sorted(by_order_mod37.items())},
        "rem7_classes": rem7,
        "rem5_classes": rem5,
        "rem2_classes": rem2,
        "class_f2_to_class_g19": {l: lit_map[19][l] for l in labels},
        "class_f2_to_class_g37": {l: lit_map[37][l] for l in labels},
        "class_f2_to_class_g38": {l: lit_map[38][l] for l in labels},
        "g19_equals_g_all25": all(lit_map[19][l] == l for l in labels),
        "g37_is_identity_all25":
            all(lit_map[37][l] == l for l in labels),
        "g38_equals_power2_all25":
            all(lit_map[38][l] == pm["power"]["2"][l] for l in labels),
        "g38_equals_g14_and_g2_all25":
            all(lit_map[38][l] == lit_map[14][l] == lit_map[2][l]
                for l in labels),
        "per_class_literal": {
            l: {
                "order": orders[l],
                "37_mod_order": 37 % orders[l],
                "38_mod_order": 38 % orders[l],
                "g2_class": lit_map[2][l],
                "g5_class": lit_map[5][l],
                "g7_class": lit_map[7][l],
                "g14_class": lit_map[14][l],
                "g19_class": lit_map[19][l],
                "g19_trace": literal_table[l]["g19"]["trace"],
                "g37_class": lit_map[37][l],
                "g37_trace": literal_table[l]["g37"]["trace"],
                "g37_order": literal_table[l]["g37"]["order"],
                "g37_cycle_type": literal_table[l]["g37"]["cycle_type"],
                "g37_fixed_lines": literal_table[l]["g37"]["fixed_lines"],
                "g38_class": lit_map[38][l],
                "g38_trace": literal_table[l]["g38"]["trace"],
                "g38_order": literal_table[l]["g38"]["order"],
                "g38_cycle_type": literal_table[l]["g38"]["cycle_type"],
                "g38_fixed_lines": literal_table[l]["g38"]["fixed_lines"],
            } for l in labels},
    }

    # =================================================== tower_summary
    parts_by_e = {e: blocks_from_lit(lit_map[e], iso)
                  for e in range(1, 39)}
    check("tower_q_values_38_rows_all_powers_2_to_2pow38",
          tower["q_values"] == QS and len(tower["rows"]) == 38
          and all(q == 2 ** (q.bit_length() - 1) for q in QS), None)

    # per-field stored partitions agree with literal g^e for all 38 fields
    partition_mismatch = []
    for q in QS:
        e = q.bit_length() - 1
        if q == 2:
            stored = blocks_from_lit(lit_map[1], iso)
        elif q == 4:
            stored = f4_partition_stored
        else:
            stored = {k: sorted(v) for k, v in
                      field_geo[q]["f%d_frobenius_classes" % q]
                      ["class_to_reps"].items()}
        if stored != parts_by_e[e]:
            partition_mismatch.append({"q": q, "e": e})
    check("all_38_stored_per_field_partitions_equal_literal_g_e",
          not partition_mismatch, partition_mismatch)

    # bound / closure consistency for all non-exact fields
    bound_issues = []
    geo_bounds = {}
    for q in QS:
        e = q.bit_length() - 1
        nf = len(parts_by_e[e])
        if q in ISO_EXACT:
            continue
        if q == 128:
            lower_geo = field_geo.get(128, {}).get("summary", {}).get(
                "lower_bound_f128_classes")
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
    check("all_non_exact_bounds_consistent_with_literal_frob_and_closures",
          not bound_issues, bound_issues[:8])
    check("geo_bounds_include_new_fields_137438953472_and_274877906944",
          geo_bounds.get(Q37) == (18, 36)
          and geo_bounds.get(Q38) == (10, 25),
          {Q37: geo_bounds.get(Q37), Q38: geo_bounds.get(Q38)})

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
    check("all_38_tower_rows_equal_independent_rebuild",
          not row_mismatch and len(tower["rows"]) == 38,
          [{"i": i, "q": expected_rows[i]["q"],
            "expected": expected_rows[i],
            "stored": tower["rows"][i]} for i in row_mismatch[:5]])
    check("tower_degrees_1_to_38_in_order",
          [r["degree"] for r in tower["rows"]] == list(range(1, 39)), None)
    check("tower_n27_C1_reps_equivalent_to_27_fixed_lines_all_38",
          not n27_equiv_bad, n27_equiv_bad)

    new37 = next(r for r in tower["rows"] if r["q"] == Q37)
    new38 = next(r for r in tower["rows"] if r["q"] == Q38)
    check("tower_new_row_137438953472_exact",
          new37 == expected_rows[QS.index(Q37)]
          and new37["degree"] == 37
          and new37["n_frobenius_classes"] == 18
          and new37["n_iso_classes_lower"] == 18
          and new37["n_iso_classes_upper"] == 36
          and new37["iso_classes_exact"] is False
          and new37["n_27_line_orbits"] == 0
          and new37["t_values"] == EXPECTED_T37
          and new37["min_points"] == EXPECTED_MIN_POINTS_37
          and new37["max_points"] == EXPECTED_MAX_POINTS_37
          and new37["invariants_complete"] is None
          and new37["aut"] is None
          and new37["partition_sizes"] == {"1": 7, "2": 8, "3": 1,
                                           "4": 1, "6": 1},
          new37)
    check("tower_new_row_274877906944_exact",
          new38 == expected_rows[QS.index(Q38)]
          and new38["degree"] == 38
          and new38["n_frobenius_classes"] == 10
          and new38["n_iso_classes_lower"] == 10
          and new38["n_iso_classes_upper"] == 25
          and new38["iso_classes_exact"] is False
          and new38["n_27_line_orbits"] == 2
          and new38["t_values"] == EXPECTED_T38
          and new38["min_points"] == EXPECTED_MIN_POINTS_38
          and new38["max_points"] == EXPECTED_MAX_POINTS_38
          and new38["invariants_complete"] is None
          and new38["aut"] is None
          and new38["partition_sizes"] == {"2": 4, "3": 1, "4": 3,
                                           "6": 1, "7": 1},
          new38)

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
    check("tower_137438953472_joins_2_128_2048_8192_131072_524288_8388608_536870912_2147483648_group",
          [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
           2147483648, Q37] in groups, groups)
    check("tower_274877906944_joins_4_16384_4194304_67108864_17179869184_group",
          [4, 16384, 4194304, 67108864, 17179869184, Q38] in groups,
          groups)
    check("tower_new_fields_not_members_of_other_groups",
          sum(1 for g in groups if Q37 in g) == 1
          and sum(1 for g in groups if Q38 in g) == 1
          and [g for g in groups if Q37 in g]
          == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
               2147483648, Q37]]
          and [g for g in groups if Q38 in g]
          == [[4, 16384, 4194304, 67108864, 17179869184, Q38]],
          groups)
    pair_count = sum(1 for i in range(38) for j in range(i + 1, 38)
                     if parts_by_e[QS[i].bit_length() - 1]
                     == parts_by_e[QS[j].bit_length() - 1])
    check("tower_equal_partition_pair_count_matches_groups",
          pair_count == sum(len(g) * (len(g) - 1) // 2 for g in groups),
          pair_count)

    info["tower_summary"] = {
        "n_rows": len(expected_rows),
        "n_frobenius_classes": nfrob_list,
        "n_27_line_orbits": n27_list,
        "t_values": {str(QS[i]): tvals_list[i] for i in range(38)},
        "same_partition_groups": groups,
        "row_mismatches": row_mismatch,
        "geo_bounds": {str(k): list(v) for k, v in geo_bounds.items()},
        "new_rows": {str(Q37): new37, str(Q38): new38},
        "new_group_memberships": {
            str(Q37): [g for g in groups if Q37 in g],
            str(Q38): [g for g in groups if Q38 in g],
        },
        "stored_partitions_equal_literal_for_all_q":
            not partition_mismatch,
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
                  "per-field partition (all 38 fields)",
    }

    # ------------------------------------------------------ concerns / verdict
    concerns = [
        "The F137438953472 bounds 18 <= N <= 36 are Frobenius-lower and "
        "trivial upper bounds: among the tower fields only F2 is a subfield "
        "of F_{2^37} (37 prime), so no isomorphism classification over a "
        "larger subfield is available to tighten 36.  The equality of the "
        "F137438953472 partition with the F128 partition is a class-map "
        "coincidence (literal g^37 class map is the identity on all 25 "
        "classes; F128=F_{2^7} is NOT a subfield of F_{2^37} because "
        "7 does not divide 37), not subfield persistence.",
        "The F274877906944 upper bound 25 uses the stored prior-round F4 "
        "isomorphism classes (25).  This verifier checks that those stored "
        "classes partition the 36 F2 reps, refine each F4 Frobenius class, "
        "and that the 25 components are all inside single F274877906944 "
        "Frobenius classes and union to every class; it does not re-derive "
        "the F4 isomorphisms from the cubic forms.  F524288=F_{2^19} is a "
        "subfield of F_{2^38} (19 | 38) but its Frobenius partition / "
        "isomorphism classes are not computed in this experiment, so the "
        "stated upper bound 25 uses only F4 closure; it remains a valid "
        "upper bound, not necessarily the exact count.",
        "The F274877906944 partition equals the F16384/F4 partition even "
        "though F16384=F_{2^14} is not a subfield of F_{2^38} (14 does not "
        "divide 38): literal g^38 class = literal g^14 class = literal g^2 "
        "(F4 square) class on all 25 labels, so the equality is a genuine "
        "class-map coincidence, verified literally, not a subfield "
        "argument.",
        "38 mod order is {0,2,3,6,8}, so for orders 5, 8 and 10 the residue "
        "38 mod d differs from 2; the statement cls(g^38)=power[2][c] was "
        "checked literally for all 25 classes (and follows from "
        "class(g^19)=class(g) plus literal (g^19)^2 = g^38).  Likewise "
        "cls(g^37)=c holds literally; the nontrivial residues are k=7->C25 "
        "(g^7~g), k=5->C20, k=2->C15.",
        "For F137438953472 the line count formula reduces to c1 because "
        "no W(E6) class order is divisible by 37 (and no cycle length can "
        "be 37 > 27); for F274877906944 c19=c38=0 since 19 does not divide "
        "|W(E6)|, so n_lines = c1+2c2.  Both were checked against literal "
        "fixed lines of g^37/g^38 on all 25 classes.",
        "q=2..64 exact iso counts, invariants_complete/aut metadata and the "
        "non-closure old upper bounds are prior-round results; this "
        "verifier checks them against stored artifacts/row values, stored "
        "bounds/closure blocks against literal Frobenius partitions, and "
        "direct F2/F4/F8 point counts, but does not redo those "
        "classifications.",
    ]

    elapsed = time.time() - t0
    agreement = not failures
    out = {
        "verifier": os.path.basename(__file__),
        "subject": "Round-38 independent verification: F137438953472 and "
                   "F274877906944 base changes (K2987), 38-field "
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
        OUT, "verify_f137438953472_f274877906944_geometry.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("agreement:", agreement, "checks:", len(checks),
          "passed:", sum(1 for v in checks.values() if v),
          "elapsed:", round(elapsed, 2))
    if failures:
        for f in failures[:12]:
            print("FAIL:", f["check"], f["detail"][:500])
    print("F137438953472 sizes:", info["f137438953472"]
          ["frobenius_class_sizes"])
    print("F137438953472 orbits:", info["f137438953472"]
          ["orbits_with_27_lines"])
    print("F274877906944 sizes:", info["f274877906944"]
          ["frobenius_class_sizes"])
    print("F274877906944 orbits:", info["f274877906944"]
          ["orbits_with_27_lines"])
    print("tower groups:", info["tower_summary"]["same_partition_groups"])
    print("timings:", {"total": round(elapsed, 2)})
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
