"""Independent verification of Round-48: F36028797018963968 and F72057594037927936.

Verifies, without importing f36028797018963968_f72057594037927936_census.py or
tower_summary.py:
  output/f36028797018963968_base_change_geometry.json (K2997),
  output/f72057594037927936_base_change_geometry.json (K2997),
  output/tower_summary.json (K2977, 56 rows).

Method
------
1. Enumerate W(E6) directly from e6.generators()/e6.enumerate_group() (51840
   permutations of the 27 lines) and label every element by (order, exact
   trace, 27-line cycle type) from field_spectrum.json.  Check the 25
   signatures are unique and every class size matches.
2. Literal powers: for every one of the 25 classes compute g^55 and g^56 by
   repeated composition (and g^55/g^56 for all 51840 elements to check the
   class map is constant on classes).  Verify the class claims, traces,
   orders, cycle types, and the stored class_power_map k=1..6.
3. Rebuild all 36 rows, partitions, point/line histograms, t-value sets,
   27-line orbits, closures and bounds for both fields, comparing every
   block against the stored JSONs and hard-coded Round-48 constants.
   F36028797018963968 partition is compared with literal g^35, stored
   F34359738368, literal g^5 and stored F32.  F72057594037927936 partition
   is compared with literal g^32, stored F4294967296, literal g^8 and
   stored F256.  Closures (F32 35; F4/F16/F16384 union 22) are rebuilt from
   the stored prior-round isomorphism relations with independent DSU.
4. Rebuild all 56 tower_summary rows from the literal class maps g^e
   (e=1..56, q=2^e), comparing every field: q, degree, Frobenius class count,
   exact/bounded iso counts, #27-line orbits, t-values, point range,
   partition sizes, metadata; recompute same_partition_groups and check the
   two updated groups ([...,36028797018963968] and [...,72057594037927936]).
   All 56 stored per-field partitions are compared with literal g^e.
5. Small-q sanity: direct evaluation of the 36 stored F2 cubic forms at all
   15 nonzero points of F2^4 and all 85 points of P^3(F4), checking
   5+2*t1 and 17+4*t2 against stored q=2/F4 geometry.
6. Subfield checks: divisors of 55 and 56, F8 not a subfield of F56, and
   every closure source field is a subfield of the target.

Writes only output/verify_f36028797018963968_f72057594037927936_geometry.json.
Run with:  uv run --locked python verify_f36028797018963968_f72057594037927936_geometry.py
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
Q55 = 36028797018963968        # 2^55
Q56 = 72057594037927936        # 2^56
BASE55 = Q55 * Q55 + 1
BASE56 = Q56 * Q56 + 1
QS = [2 ** e for e in range(1, 57)]     # e=1..56

# Round-48 claimed constants, hard-coded so changed JSONs cannot move them.
EXPECTED_SIZES_55 = {
    "C1": 2, "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4,
    "C14": 2, "C16": 3, "C17": 1, "C18": 2, "C19": 1, "C20": 6,
    "C21": 1, "C22": 2, "C23": 2, "C24": 2,
}
EXPECTED_POINT_HIST_55 = {
    1298074214633706835075030044377089: 1,
    1298074214633706871103827063341057: 3,
    1298074214633706907132624082305025: 6,
    1298074214633706943161421101268993: 11,
    1298074214633706979190218120232961: 7,
    1298074214633707015219015139196929: 2,
    1298074214633707051247812158160897: 1,
    1298074214633707087276609177124865: 3,
    1298074214633707159334203215052801: 2,
}
EXPECTED_LINE_HIST_55 = {0: 12, 1: 11, 3: 5, 5: 2, 9: 1, 15: 3, 27: 2}
EXPECTED_T55 = [-2, -1, 0, 1, 2, 3, 4, 5, 7]
EXPECTED_ORBITS_55 = [69936, 73248]

EXPECTED_SIZES_56 = {"C1": 11, "C6": 9, "C9": 4, "C11": 6, "C14": 2,
                     "C15": 4}
EXPECTED_POINT_HIST_56 = {
    5192296858534827484415308253364225: 6,
    5192296858534827700588090367148033: 6,
    5192296858534827772645684405075969: 4,
    5192296858534827916760872480931841: 9,
    5192296858534828132933654594715649: 11,
}
EXPECTED_LINE_HIST_56 = {0: 12, 2: 4, 9: 9, 27: 11}
EXPECTED_T56 = [-2, 1, 2, 4, 7]
EXPECTED_ORBITS_56 = [
    66880, 66881, 66882, 66891, 66904, 67920, 67928, 68105, 68109,
    70192, 78091,
]

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648, 137438953472, 2199023255552, 8796093022208,
     140737488355328, 562949953421312, 9007199254740992],
    [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
     70368744177664],
    [8, 2097152, 8589934592, 549755813888, 2251799813685248],
    [16, 268435456, 17592186044416, 4503599627370496],
    [32, 33554432, 34359738368, 36028797018963968],
    [64, 4398046511104],
    [256, 65536, 4294967296, 72057594037927936],
    [512, 134217728],
    [1024, 1125899906842624],
    [262144, 18014398509481984],
    [16777216, 281474976710656],
]

EXACT_COUNTS = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
INVARIANTS = {
    2: "tangent profile complete (36 values)",
    4: "two-point complete (25 values)",
    8: "tangent profile complete (30 values)",
    16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
    32: "tangent profile complete (35 values)",
    64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
}
AUT = {2: 720, 4: 25920, 16: 25920, 32: 720, 64: 25920}

STMT55 = ("17 <= N_F36028797018963968 <= 35 (F36028797018963968-Frobenius "
          "classes; F32 closure 35)")
STMT56 = ("6 <= N_F72057594037927936 <= 22 (F72057594037927936-Frobenius "
          "classes; F4/F16/F16384 closure 22)")
CLOSURE55 = ("F32-isomorphism classes (35, tangent-profile complete; persist "
             "since F32 subset F36028797018963968); F2048 iso classes are "
             "not computed")
CLOSURE56 = ("union of F4-, F16-, F16384-isomorphism closures (= 22); F8 is "
             "NOT a subfield (3 does not divide 56); F128/F268435456 iso "
             "classes not stored")

INPUT_JSONS = [
    "f2_isomorphism_classes.json", "field_spectrum.json",
    "class_power_map.json", "f34359738368_base_change_geometry.json",
    "f4294967296_base_change_geometry.json",
    "f32_isomorphism_classes.json", "f4_isomorphism_classes.json",
    "f16_isomorphism_classes_final.json",
    "f16384_base_change_geometry.json", "f8_isomorphism_classes.json",
    "f64_base_change_geometry.json", "f128_base_change_geometry.json",
    "q2_geometric_fingerprints.json", "f4_base_change_geometry.json",
    "f36028797018963968_base_change_geometry.json",
    "f72057594037927936_base_change_geometry.json", "tower_summary.json",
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


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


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


def normalize_blocks(blocks):
    return sorted([sorted(int(x) for x in b) for b in blocks],
                  key=lambda v: (-len(v), v))


def closure_components(blocks, universe):
    """Transitive closure of an isomorphism relation, as blocks of universe."""
    parent = {x: x for x in universe}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for block in blocks:
        block = list(block)
        for x in block:
            if x not in parent:
                raise ValueError("relation member %r outside universe" % (x,))
        for x in block[1:]:
            union(block[0], x)
    out = defaultdict(list)
    for x in universe:
        out[find(x)].append(x)
    return normalize_blocks(out.values())


def partition_from_map(class_map, iso):
    by = defaultdict(list)
    for o in iso["orbits"]:
        by[class_map[o["class"]]].append(o["rep"])
    return {k: sorted(v) for k, v in sorted(by.items(),
                                           key=lambda kv: int(kv[0][1:]))}


def partition_from_blocks(blocks):
    return sorted(sorted(int(x) for x in b) for b in blocks)


def stored_partition(d):
    return sorted(sorted(int(x) for x in v) for v in d.values())


def main():
    t0 = time.time()
    checks, failures, info = {}, [], {}

    def check(name, ok, detail=None):
        checks[name] = bool(ok)
        if not ok:
            failures.append({"check": name,
                             "detail": (detail if isinstance(detail, str)
                                        else str(detail))[:3000]})

    # ------------------------------------------------------------- load
    iso = load_json("f2_isomorphism_classes.json")
    fs = load_json("field_spectrum.json")
    pm = load_json("class_power_map.json")
    f3435 = load_json("f34359738368_base_change_geometry.json")
    f4294 = load_json("f4294967296_base_change_geometry.json")
    f32 = load_json("f32_isomorphism_classes.json")
    f4 = load_json("f4_isomorphism_classes.json")
    f16 = load_json("f16_isomorphism_classes_final.json")
    f16384 = load_json("f16384_base_change_geometry.json")
    f8 = load_json("f8_isomorphism_classes.json")
    f64 = load_json("f64_base_change_geometry.json")
    f128 = load_json("f128_base_change_geometry.json")
    q2_geo = load_json("q2_geometric_fingerprints.json")
    f4_geo = load_json("f4_base_change_geometry.json")
    g55 = load_json("f36028797018963968_base_change_geometry.json")
    g56 = load_json("f72057594037927936_base_change_geometry.json")
    tower = load_json("tower_summary.json")
    field_geo = {q: load_json("f%d_base_change_geometry.json" % q)
                 for q in QS if q >= 8}

    input_names = ["f36028797018963968_f72057594037927936_census.py",
                   "tower_summary.py"] + INPUT_JSONS
    info["inputs_sha256"] = {
        name: sha256_file(os.path.join(OUT, name)
                          if name.endswith(".json") else os.path.join(HERE, name))
        for name in input_names
    }

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    label_to_idx = {l: i for i, l in enumerate(labels)}
    idx_to_label = labels
    NCLS = len(labels)
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    coeffs = {o["rep"]: o["rep_coefficients"] for o in iso["orbits"]}
    NREPS = len(reps)

    check("f2_36_orbits_cover_36_reps",
          NREPS == 36 and len(set(reps)) == 36 and len(cls_f2) == 36, NREPS)
    check("field_spectrum_25_classes_sizes_sum_51840",
          NCLS == 25 and sum(pc[l]["size"] for l in labels) == 51840,
          sum(pc[l]["size"] for l in labels))

    # ------------------------------------- independent W(E6) computation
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
            check("class_signature_distinct_%s_vs_%s"
                  % (labels[sig_to_idx[key]], l), False, key)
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

    # --------- literal g^1..g^56 for representatives of all 25 classes
    class_power = {k: {} for k in range(1, 57)}
    for l in labels:
        p = elements[rep_element_index[l]]
        cur = p
        for k in range(1, 57):
            if k > 1:
                cur = e6.compose(p, cur)     # p o p^{k-1} = p^k
            class_power[k][l] = idx_to_label[
                elem_label_idx[perm_to_index[cur]]]

    # ----- literal g^55 and g^56 for ALL 51840 elements (constancy check)
    idx55 = [-1] * nG
    idx56 = [-1] * nG
    for i, p in enumerate(elements):
        cur = p
        for k in range(2, 57):
            cur = e6.compose(p, cur)
            if k == 55:
                idx55[i] = elem_label_idx[perm_to_index[cur]]
            elif k == 56:
                idx56[i] = elem_label_idx[perm_to_index[cur]]
    check("literal_g55_and_g56_defined_on_all_51840_elements",
          all(x >= 0 for x in idx55) and all(x >= 0 for x in idx56), None)
    lit55_row = [class_power[55][labels[a]] for a in range(NCLS)]
    lit56_row = [class_power[56][labels[a]] for a in range(NCLS)]
    bad55 = [i for i in range(nG)
             if idx55[i] != label_to_idx[lit55_row[elem_label_idx[i]]]]
    bad56 = [i for i in range(nG)
             if idx56[i] != label_to_idx[lit56_row[elem_label_idx[i]]]]
    check("literal_power_class_map_g55_constant_on_all_51840_elements",
          not bad55, bad55[:5])
    check("literal_power_class_map_g56_constant_on_all_51840_elements",
          not bad56, bad56[:5])

    # stored class_power_map k=1..6 cross-check against literal powers
    pm_bad = {str(k): [l for l in labels
                       if pm["power"].get(str(k), {}).get(l)
                       != class_power[k][l]]
              for k in range(1, 7)}
    check("stored_class_power_map_k1_to_k6_equals_literal",
          not any(pm_bad.values()), pm_bad)

    # --------- literal g^55 / g^56 traces, orders, cycle types on 25 classes
    literal_table = {}
    for l in labels:
        p = elements[rep_element_index[l]]
        row = {"class": l, "order": pc[l]["order"],
               "trace": pc[l]["trace"],
               "cycle_type": list(pc[l]["cycle_type_27"])}
        cur = p
        for k in range(2, 57):
            cur = e6.compose(p, cur)
            if k in (55, 56):
                ordr, tr, ct = signature(cur)
                row["g%d" % k] = {
                    "class": idx_to_label[sig_to_idx[(ordr, tr, ct)]],
                    "order": ordr, "trace": tr,
                    "cycle_type": list(ct),
                }
        literal_table[l] = row

    bad_pow = []
    for l in labels:
        for k in (55, 56):
            got = literal_table[l]["g%d" % k]
            target = class_power[k][l]
            if (got["class"] != target
                    or got["trace"] != pc[target]["trace"]
                    or got["order"] != pc[target]["order"]
                    or tuple(got["cycle_type"])
                    != tuple(sorted(pc[target]["cycle_type_27"],
                                    reverse=True))):
                bad_pow.append({"class": l, "k": k, "got": got,
                                "target": target})
    check("literal_g55_g56_traces_orders_cycletypes_equal_target_class_all25",
          not bad_pow, bad_pow[:5])

    # ------------------------------- mod-order arithmetic and class rules
    orders = {l: pc[l]["order"] for l in labels}
    mods55 = sorted({55 % orders[l] for l in labels})
    mods56 = sorted({56 % orders[l] for l in labels})
    check("g55_mod_order_set_is_0_1_3_5_7", mods55 == [0, 1, 3, 5, 7], mods55)
    check("actual_56_mod_order_set_is_0_1_2_6_8",
          mods56 == [0, 1, 2, 6, 8], mods56)
    # The claimed text says 56 mod order in {0,1,2,8}; record the error.
    text_discrepancies = []

    # --- g^55 rule decomposition: k=7 -> c, k=5 -> power5, k=3 -> power3,
    #     k=1 -> c, k=0 -> C1
    k7_55 = sorted([l for l in labels if 55 % orders[l] == 7],
                   key=lambda s: int(s[1:]))
    k5_55 = sorted([l for l in labels if 55 % orders[l] == 5],
                   key=lambda s: int(s[1:]))
    k3_55 = sorted([l for l in labels if 55 % orders[l] == 3],
                   key=lambda s: int(s[1:]))
    k1_55 = sorted([l for l in labels if 55 % orders[l] == 1],
                   key=lambda s: int(s[1:]))
    k0_55 = sorted([l for l in labels if 55 % orders[l] == 0],
                   key=lambda s: int(s[1:]))
    check("g55_k7_classes_are_order8_order12_and_map_to_self",
          k7_55 == ["C13", "C20", "C24"]
          and all(class_power[55][l] == l for l in k7_55),
          {"classes": k7_55,
           "literal": {l: class_power[55][l] for l in k7_55}})
    check("g55_k5_classes_are_order10_C25_and_equal_power5",
          k5_55 == ["C25"]
          and all(class_power[55][l] == pm["power"]["5"][l] for l in k5_55),
          {"classes": k5_55,
           "literal": {l: class_power[55][l] for l in k5_55}})
    check("g55_k3_classes_are_order4_and_equal_power3",
          k3_55 == ["C4", "C5", "C18", "C19"]
          and all(class_power[55][l] == pm["power"]["3"][l] for l in k3_55),
          {"classes": k3_55,
           "literal": {l: class_power[55][l] for l in k3_55}})
    check("g55_k1_classes_are_order2_3_6_9_and_map_to_self",
          k1_55 == ["C2", "C3", "C6", "C7", "C8", "C9", "C10", "C11",
                    "C12", "C14", "C16", "C17", "C21", "C22", "C23"]
          and all(class_power[55][l] == l for l in k1_55),
          {"classes": k1_55})
    check("g55_k0_classes_are_order1_5_and_map_to_C1",
          k0_55 == ["C1", "C15"]
          and all(class_power[55][l] == "C1" for l in k0_55),
          {"classes": k0_55})

    def formula55(l):
        k = 55 % orders[l]
        if k == 0:
            return "C1"
        if k in (1, 7):
            return l
        return pm["power"][str(k)][l]

    bad_formula55 = {l: [class_power[55][l], formula55(l)] for l in labels
                     if class_power[55][l] != formula55(l)}
    check("g55_census_rule_0_C1_7_c_5_power5_3_power3_1_c_matches_literal_all25",
          not bad_formula55, bad_formula55)

    # --- g^56 rule decomposition (corrected arithmetic):
    #     56 mod order in {0,1,2,6,8}; k=8 -> power[2][power[4][c]];
    #     k=2 -> power2; k=1 -> c; k=0 -> C1; k=6 (order 10) -> power6.
    k0_56 = sorted([l for l in labels if 56 % orders[l] == 0],
                   key=lambda s: int(s[1:]))
    k1_56 = sorted([l for l in labels if 56 % orders[l] == 1],
                   key=lambda s: int(s[1:]))
    k2_56 = sorted([l for l in labels if 56 % orders[l] == 2],
                   key=lambda s: int(s[1:]))
    k6_56 = sorted([l for l in labels if 56 % orders[l] == 6],
                   key=lambda s: int(s[1:]))
    k8_56 = sorted([l for l in labels if 56 % orders[l] == 8],
                   key=lambda s: int(s[1:]))
    check("g56_k0_classes_are_order1_2_4_8_and_map_to_C1",
          k0_56 == ["C1", "C2", "C3", "C4", "C5", "C16", "C17", "C18",
                    "C19", "C20"]
          and all(class_power[56][l] == "C1" for l in k0_56),
          {"classes": k0_56,
           "literal": {l: class_power[56][l] for l in k0_56}})
    check("g56_k1_classes_are_order5_C15_and_map_to_self",
          k1_56 == ["C15"]
          and all(class_power[56][l] == l for l in k1_56),
          {"classes": k1_56})
    check("g56_k2_classes_are_order3_6_9_and_equal_power2",
          k2_56 == ["C6", "C7", "C8", "C9", "C10", "C11", "C12", "C14",
                    "C21", "C22", "C23"]
          and all(class_power[56][l] == pm["power"]["2"][l] for l in k2_56),
          {"classes": k2_56,
           "literal": {l: class_power[56][l] for l in k2_56}})
    check("g56_k8_classes_are_order12_C13_C24",
          k8_56 == ["C13", "C24"], k8_56)
    check("g56_k8_classes_literal_equal_power2_power4_c",
          all(class_power[56][l] == pm["power"]["2"][pm["power"]["4"][l]]
              for l in k8_56),
          {l: [class_power[56][l],
               pm["power"]["2"][pm["power"]["4"][l]]] for l in k8_56})
    check("g56_k6_class_is_order10_C25_and_equal_power6",
          k6_56 == ["C25"]
          and class_power[56]["C25"] == pm["power"]["6"]["C25"],
          {"classes": k6_56,
           "literal": class_power[56].get("C25"),
           "power6": pm["power"]["6"].get("C25")})
    c25 = "C25"
    cls8_c25 = pm["power"]["2"][pm["power"]["4"][c25]]
    check("C25_power6_equals_cls8_C15_so_claimed_k8_slip_is_numerically_harmless",
          pm["power"]["6"][c25] == cls8_c25 == class_power[56][c25] == "C15",
          {"power6": pm["power"]["6"][c25], "cls8": cls8_c25,
           "literal": class_power[56][c25]})

    def formula56(l):
        k = 56 % orders[l]
        if k == 0:
            return "C1"
        if k == 1:
            return l
        if k == 8:
            return pm["power"]["2"][pm["power"]["4"][l]]
        return pm["power"][str(k)][l]

    bad_formula56 = {l: [class_power[56][l], formula56(l)] for l in labels
                     if class_power[56][l] != formula56(l)}
    check("g56_census_rule_matches_literal_all25_with_k6_power6_for_C25",
          not bad_formula56, bad_formula56)

    # record the narrative arithmetic discrepancy (does not affect results)
    text_discrepancies.append({
        "location": "f36028797018963968_f72057594037927936_census.py "
                    "docstring lines 14-16; K2997 item; round-48 claim text",
        "claim": "56 mod order in {0,1,2,8}; (d=10 -> 8)",
        "actual": "56 mod order set is {0,1,2,6,8}. C25 has order 10 and "
                  "56 mod 10 = 6, so the code takes k=6 -> power[6][C25] "
                  "= C15. The k=8 branch applies to the order-12 classes "
                  "C13, C24 (56 mod 12 = 8).",
        "impact": "No numerical impact: power[6][C25] = "
                  "power[2][power[4][C25]] = C15, so the same class C15 is "
                  "obtained even if the k=8 formula is (incorrectly) applied "
                  "to C25. All tables/histograms/partitions are unaffected; "
                  "only the docstring/claim arithmetic should be corrected.",
    })
    info["text_discrepancies"] = text_discrepancies

    info["we6"] = {
        "group_order": nG, "n_generators": len(gens),
        "class_sizes_sum": sum(counts.values()),
        "literal_power_class_map_covers": {
            "g55": not bad55, "g56": not bad56},
    }
    info["class_power_maps_literal"] = {
        str(k): class_power[k] for k in
        (1, 2, 3, 4, 5, 6, 7, 8, 9, 25, 32, 35, 36, 55, 56)}
    info["order_and_moduli"] = {
        "orders": orders,
        "55_mod_order_set": mods55,
        "56_mod_order_set": mods56,
        "claimed_56_mod_order_set": [0, 1, 2, 8],
        "g55_k_classes": {"k0": k0_55, "k1": k1_55, "k3": k3_55,
                          "k5": k5_55, "k7": k7_55},
        "g56_k_classes": {"k0": k0_56, "k1": k1_56, "k2": k2_56,
                          "k6": k6_56, "k8": k8_56},
    }
    info["literal_g55_g56_representatives"] = literal_table

    # ================================================= F36028797018963968
    divisors55 = divisors(55)
    rows55 = []
    row55_literal_bad = []
    for rep in reps:
        l = cls_f2[rep]
        c55 = class_power[55][l]
        t = pc[c55]["trace"]
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors55)
        nlit = literal_table[l]["g55"]["cycle_type"].count(1)
        if nl != nlit:
            row55_literal_bad.append({"rep": rep, "formula": nl,
                                      "literal": nlit})
        rows55.append({
            "rep": rep, "class_f2": l,
            "class_f36028797018963968": c55,
            "t55": t,
            "n_points_f36028797018963968": BASE55 + Q55 * t,
            "n_lines_f36028797018963968": nl,
        })
    lineformula55_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors55)
        nlit = literal_table[l]["g55"]["cycle_type"].count(1)
        if nl != nlit:
            lineformula55_bad.append({"class": l, "formula": nl,
                                      "literal": nlit})
    check("f55_line_formula_divisors55_equals_literal_fixed_lines_all25",
          not lineformula55_bad, lineformula55_bad[:5])
    check("f55_rebuilt_rows_equal_stored_rows",
          rows55 == g55["rows"] and len(rows55) == 36,
          [i for i, (a, b) in enumerate(zip(rows55, g55["rows"]))
           if a != b][:5])
    check("f55_row_count_36", len(rows55) == 36 == len(g55["rows"]),
          len(rows55))

    by55 = defaultdict(list)
    for r in rows55:
        by55[r["class_f36028797018963968"]].append(r["rep"])
    sizes55 = {k: len(v) for k, v in sorted(
        by55.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps55 = {k: sorted(v) for k, v in sorted(
        by55.items(), key=lambda kv: int(kv[0][1:]))}
    check("f55_17_frobenius_classes", len(by55) == 17, len(by55))
    check("f55_frobenius_class_sizes_equal_claim",
          sizes55 == EXPECTED_SIZES_55, sizes55)
    f55_frob_block = g55["f36028797018963968_frobenius_classes"]
    check("f55_stored_frobenius_block_equals_recomputed",
          f55_frob_block["n"] == len(by55)
          and f55_frob_block["sizes"] == sizes55
          and f55_frob_block["class_to_reps"] == class_to_reps55,
          f55_frob_block)

    point_hist55 = dict(Counter(r["n_points_f36028797018963968"]
                                for r in rows55))
    line_hist55 = dict(Counter(r["n_lines_f36028797018963968"]
                               for r in rows55))
    check("f55_point_histogram_equals_claim",
          point_hist55 == EXPECTED_POINT_HIST_55, point_hist55)
    check("f55_line_histogram_equals_claim",
          line_hist55 == EXPECTED_LINE_HIST_55, line_hist55)
    check("f55_stored_point_histogram_equals_recomputed",
          {int(k): v for k, v in g55["point_count_histogram"].items()}
          == point_hist55, g55["point_count_histogram"])
    check("f55_stored_line_histogram_equals_recomputed",
          {int(k): v for k, v in g55["line_count_histogram"].items()}
          == line_hist55, g55["line_count_histogram"])
    check("f55_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f36028797018963968"]
              == Q55 * Q55 + 1 + Q55 * r["t55"] for r in rows55)
          and all(r["n_points_f36028797018963968"] > 0 for r in rows55), None)

    orbits27_55 = sorted(r["rep"] for r in rows55
                         if r["n_lines_f36028797018963968"] == 27)
    reps_C1_55 = sorted(rep for rep in reps
                        if class_power[55][cls_f2[rep]] == "C1")
    check("f55_27_line_orbits_equal_claim",
          orbits27_55 == EXPECTED_ORBITS_55, orbits27_55)
    check("f55_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_55 == reps_C1_55,
          {"n_lines": orbits27_55, "C1": reps_C1_55})
    tvals55 = sorted({r["t55"] for r in rows55})
    check("f55_t55_values_equal_claim", tvals55 == EXPECTED_T55, tvals55)

    # partitions: g^55 vs stored F34359738368, literal g^35, literal g^5/F32
    parts55 = {k: sorted(v) for k, v in by55.items()}
    stored3435 = {k: sorted(v) for k, v in
                  f3435["f34359738368_frobenius_classes"]
                  ["class_to_reps"].items()}
    parts_g35 = partition_from_map(class_power[35], iso)
    parts_g5 = partition_from_map(class_power[5], iso)
    check("f55_partition_equals_stored_f34359738368_partition",
          parts55 == stored3435,
          {"f55": parts55, "f3435": stored3435})
    check("f55_partition_equals_literal_g35_partition",
          parts55 == parts_g35, None)
    check("f3435_stored_partition_equals_literal_g35",
          stored3435 == parts_g35, None)
    check("f55_partition_equals_literal_g5_F32_partition",
          parts55 == parts_g5, None)
    check("f55_stored_partition_equals_f34359738368_flag_is_true",
          g55["partition_equals_f34359738368"] is True,
          g55["partition_equals_f34359738368"])

    # closure: F32 isomorphism classes (35 components)
    f32_blocks = normalize_blocks(
        (c["members"] if isinstance(c, dict) else c)
        for c in f32["isomorphism_classes"])
    flat32 = [x for c in f32_blocks for x in c]
    check("f32_closure_35_components_cover_36_reps",
          len(f32_blocks) == 35 and sorted(flat32) == reps
          and len(flat32) == len(set(flat32)),
          {"n_components": len(f32_blocks), "n_flat": len(flat32)})
    comp_bad55 = []
    for c in f32_blocks:
        cs = {class_power[55][cls_f2[r]] for r in c}
        if len(cs) != 1:
            comp_bad55.append({"component": c, "classes55": sorted(cs)})
    check("each_f32_iso_component_inside_one_f55_frobenius_class",
          not comp_bad55, comp_bad55[:5])
    union_bad55 = []
    for lab in sizes55:
        part = set(rep for rep in reps
                   if class_power[55][cls_f2[rep]] == lab)
        got = set()
        for c in f32_blocks:
            if class_power[55][cls_f2[c[0]]] == lab:
                got.update(c)
        if got != part:
            union_bad55.append({"class": lab})
    check("every_f55_frobenius_class_is_union_of_f32_components",
          not union_bad55, union_bad55[:3])

    closure55 = g55["isomorphism_closure"]
    check("f55_stored_closure_components_equal_f32_iso_classes",
          normalize_blocks(closure55["components"]) == f32_blocks, None)
    check("f55_stored_closure_metadata_correct",
          closure55["n_components"] == 35
          and closure55["each_component_inside_one_f36028797018963968_frobenius_class"]
          is True
          and closure55["closure_of"] == CLOSURE55,
          {k: v for k, v in closure55.items() if k != "components"})
    check("f55_bounds_block_equals_claim",
          g55["bounds_f36028797018963968_classes"]
          == {"lower": 17, "upper": 35, "statement": STMT55},
          g55["bounds_f36028797018963968_classes"])
    check("f55_bounds_valid_17_le_N_le_35",
          17 == len(by55) <= len(f32_blocks) == 35, None)

    summary55 = {
        "t55_values": tvals55,
        "min_points": min(r["n_points_f36028797018963968"] for r in rows55),
        "max_points": max(r["n_points_f36028797018963968"] for r in rows55),
        "n_orbits_with_27_f36028797018963968_lines":
            sum(1 for r in rows55
                if r["n_lines_f36028797018963968"] == 27),
        "orbits_with_27_f36028797018963968_lines": orbits27_55,
        "lower_bound_f36028797018963968_classes": len(by55),
        "upper_bound_f36028797018963968_classes": len(f32_blocks),
    }
    check("f55_summary_block_equals_recomputed",
          g55["summary"] == summary55, g55["summary"])
    checks55 = {
        "all_36_rows": len(rows55) == 36,
        "seventeen_f36028797018963968_frobenius_classes": len(by55) == 17,
        "partition_equals_f34359738368": parts55 == stored3435,
        "closure_35_components_inside_frobenius_classes":
            not comp_bad55 and not union_bad55,
    }
    check("f55_checks_block_equals_recomputed",
          g55["checks"] == checks55, g55["checks"])
    check("f55_header_fields_correct",
          g55["q_from"] == 2 and g55["q_to"] == Q55
          and g55["n_f2_orbits"] == 36, None)

    info["f36028797018963968"] = {
        "n_frobenius_classes": len(by55),
        "frobenius_class_sizes": sizes55,
        "frobenius_class_to_reps": class_to_reps55,
        "point_histogram": {str(k): v for k, v in sorted(point_hist55.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist55.items())},
        "t55_values": tvals55,
        "min_points": summary55["min_points"],
        "max_points": summary55["max_points"],
        "orbits_with_27_lines": orbits27_55,
        "partition_equals_f34359738368": parts55 == stored3435,
        "partition_equals_F32_g5": parts55 == parts_g5,
        "closure_n_components": len(f32_blocks),
        "bounds": [17, 35],
    }

    # ================================================= F72057594037927936
    divisors56 = divisors(56)
    rows56 = []
    row56_literal_bad = []
    for rep in reps:
        l = cls_f2[rep]
        c56 = class_power[56][l]
        t = pc[c56]["trace"]
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors56)
        nlit = literal_table[l]["g56"]["cycle_type"].count(1)
        if nl != nlit:
            row56_literal_bad.append({"rep": rep, "formula": nl,
                                      "literal": nlit})
        rows56.append({
            "rep": rep, "class_f2": l,
            "class_f72057594037927936": c56,
            "t56": t,
            "n_points_f72057594037927936": BASE56 + Q56 * t,
            "n_lines_f72057594037927936": nl,
        })
    lineformula56_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors56)
        nlit = literal_table[l]["g56"]["cycle_type"].count(1)
        if nl != nlit:
            lineformula56_bad.append({"class": l, "formula": nl,
                                      "literal": nlit})
    check("f56_line_formula_divisors56_equals_literal_fixed_lines_all25",
          not lineformula56_bad, lineformula56_bad[:5])
    check("f56_rebuilt_rows_equal_stored_rows",
          rows56 == g56["rows"] and len(rows56) == 36,
          [i for i, (a, b) in enumerate(zip(rows56, g56["rows"]))
           if a != b][:5])
    check("f56_row_count_36", len(rows56) == 36 == len(g56["rows"]),
          len(rows56))

    by56 = defaultdict(list)
    for r in rows56:
        by56[r["class_f72057594037927936"]].append(r["rep"])
    sizes56 = {k: len(v) for k, v in sorted(
        by56.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps56 = {k: sorted(v) for k, v in sorted(
        by56.items(), key=lambda kv: int(kv[0][1:]))}
    check("f56_6_frobenius_classes", len(by56) == 6, len(by56))
    check("f56_frobenius_class_sizes_equal_claim",
          sizes56 == EXPECTED_SIZES_56, sizes56)
    f56_frob_block = g56["f72057594037927936_frobenius_classes"]
    check("f56_stored_frobenius_block_equals_recomputed",
          f56_frob_block["n"] == len(by56)
          and f56_frob_block["sizes"] == sizes56
          and f56_frob_block["class_to_reps"] == class_to_reps56,
          f56_frob_block)

    point_hist56 = dict(Counter(r["n_points_f72057594037927936"]
                                for r in rows56))
    line_hist56 = dict(Counter(r["n_lines_f72057594037927936"]
                               for r in rows56))
    check("f56_point_histogram_equals_claim",
          point_hist56 == EXPECTED_POINT_HIST_56, point_hist56)
    check("f56_line_histogram_equals_claim",
          line_hist56 == EXPECTED_LINE_HIST_56, line_hist56)
    check("f56_stored_point_histogram_equals_recomputed",
          {int(k): v for k, v in g56["point_count_histogram"].items()}
          == point_hist56, g56["point_count_histogram"])
    check("f56_stored_line_histogram_equals_recomputed",
          {int(k): v for k, v in g56["line_count_histogram"].items()}
          == line_hist56, g56["line_count_histogram"])
    check("f56_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f72057594037927936"]
              == Q56 * Q56 + 1 + Q56 * r["t56"] for r in rows56)
          and all(r["n_points_f72057594037927936"] > 0 for r in rows56), None)

    orbits27_56 = sorted(r["rep"] for r in rows56
                         if r["n_lines_f72057594037927936"] == 27)
    reps_C1_56 = sorted(rep for rep in reps
                        if class_power[56][cls_f2[rep]] == "C1")
    check("f56_27_line_orbits_equal_claim",
          orbits27_56 == EXPECTED_ORBITS_56 and len(orbits27_56) == 11,
          orbits27_56)
    check("f56_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_56 == reps_C1_56,
          {"n_lines": orbits27_56, "C1": reps_C1_56})
    tvals56 = sorted({r["t56"] for r in rows56})
    check("f56_t56_values_equal_claim", tvals56 == EXPECTED_T56, tvals56)

    parts56 = {k: sorted(v) for k, v in by56.items()}
    stored4294 = {k: sorted(v) for k, v in
                  f4294["f4294967296_frobenius_classes"]
                  ["class_to_reps"].items()}
    parts_g32 = partition_from_map(class_power[32], iso)
    parts_g8 = partition_from_map(class_power[8], iso)
    check("f56_partition_equals_stored_f4294967296_partition",
          parts56 == stored4294, {"f56": parts56, "f4294": stored4294})
    check("f56_partition_equals_literal_g32_partition",
          parts56 == parts_g32, None)
    check("f4294_stored_partition_equals_literal_g32",
          stored4294 == parts_g32, None)
    check("f56_partition_equals_literal_g8_F256_partition",
          parts56 == parts_g8, None)
    check("f56_stored_partition_equals_f4294967296_flag_is_true",
          g56["partition_equals_f4294967296"] is True,
          g56["partition_equals_f4294967296"])

    # closure: union of F4, F16, F16384 isomorphism closures
    f4_blocks = normalize_blocks(c["members"] for c in
                                 f4["f4_isomorphism_classes"])
    f16_blocks = normalize_blocks(
        (c["members"] if isinstance(c, dict) else c)
        for c in f16["isomorphism_classes"])
    f16384_blocks = normalize_blocks(
        f16384["isomorphism_closure"]["components"])
    for nm, blks in (("f4", f4_blocks), ("f16", f16_blocks),
                     ("f16384", f16384_blocks)):
        flat = [x for c in blks for x in c]
        check("%s_closure_components_cover_36_reps" % nm,
              sorted(flat) == reps and len(flat) == len(set(flat)),
              {"n_components": len(blks), "n_flat": len(flat)})
    check("f4_closure_25_components", len(f4_blocks) == 25,
          len(f4_blocks))
    check("f16_closure_22_components", len(f16_blocks) == 22,
          len(f16_blocks))
    check("f16384_closure_25_components", len(f16384_blocks) == 25,
          len(f16384_blocks))

    union56 = closure_components(f4_blocks + f16_blocks + f16384_blocks,
                                 reps)
    only_f16_plus_f4 = closure_components(f4_blocks + f16_blocks, reps)
    only_f16 = closure_components(f16_blocks, reps)
    check("f56_closure_union_f4_f16_f16384_is_22_components",
          len(union56) == 22, {"n_union": len(union56),
                               "n_only_f16": len(only_f16),
                               "n_f16_plus_f4": len(only_f16_plus_f4),
                               "n_f16384": len(f16384_blocks)})
    check("f56_union_closure_equals_f16_closure_and_f4_f16384_relations_do_not_refine",
          union56 == only_f16
          and only_f16_plus_f4 == only_f16,
          {"n_union": len(union56), "n_f16": len(only_f16),
           "n_f16_plus_f4": len(only_f16_plus_f4)})

    comp_bad56 = []
    for c in union56:
        cs = {class_power[56][cls_f2[r]] for r in c}
        if len(cs) != 1:
            comp_bad56.append({"component": c, "classes56": sorted(cs)})
    check("each_union_closure_component_inside_one_f56_frobenius_class",
          not comp_bad56, comp_bad56[:5])
    union_bad56 = []
    for lab in sizes56:
        part = set(rep for rep in reps
                   if class_power[56][cls_f2[rep]] == lab)
        got = set()
        for c in union56:
            if class_power[56][cls_f2[c[0]]] == lab:
                got.update(c)
        if got != part:
            union_bad56.append({"class": lab})
    check("every_f56_frobenius_class_is_union_of_union_components",
          not union_bad56, union_bad56[:3])

    closure56 = g56["isomorphism_closure"]
    check("f56_stored_closure_components_equal_union_closure",
          normalize_blocks(closure56["components"]) == union56, None)
    check("f56_stored_closure_metadata_correct",
          closure56["n_components"] == 22
          and closure56["each_component_inside_one_f72057594037927936_frobenius_class"]
          is True
          and closure56["closure_of"] == CLOSURE56,
          {k: v for k, v in closure56.items() if k != "components"})
    check("f56_bounds_block_equals_claim",
          g56["bounds_f72057594037927936_classes"]
          == {"lower": 6, "upper": 22, "statement": STMT56},
          g56["bounds_f72057594037927936_classes"])
    check("f56_bounds_valid_6_le_N_le_22",
          6 == len(by56) <= len(union56) == 22, None)

    summary56 = {
        "t56_values": tvals56,
        "min_points": min(r["n_points_f72057594037927936"] for r in rows56),
        "max_points": max(r["n_points_f72057594037927936"] for r in rows56),
        "n_orbits_with_27_f72057594037927936_lines":
            sum(1 for r in rows56
                if r["n_lines_f72057594037927936"] == 27),
        "orbits_with_27_f72057594037927936_lines": orbits27_56,
        "lower_bound_f72057594037927936_classes": len(by56),
        "upper_bound_f72057594037927936_classes": len(union56),
    }
    check("f56_summary_block_equals_recomputed",
          g56["summary"] == summary56, g56["summary"])
    checks56 = {
        "all_36_rows": len(rows56) == 36,
        "six_f72057594037927936_frobenius_classes": len(by56) == 6,
        "partition_equals_f4294967296": parts56 == stored4294,
        "closure_22_components_inside_frobenius_classes":
            not comp_bad56 and not union_bad56,
    }
    check("f56_checks_block_equals_recomputed",
          g56["checks"] == checks56, g56["checks"])
    check("f56_header_fields_correct",
          g56["q_from"] == 2 and g56["q_to"] == Q56
          and g56["n_f2_orbits"] == 36, None)

    info["f72057594037927936"] = {
        "n_frobenius_classes": len(by56),
        "frobenius_class_sizes": sizes56,
        "frobenius_class_to_reps": class_to_reps56,
        "point_histogram": {str(k): v for k, v in sorted(point_hist56.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist56.items())},
        "t56_values": tvals56,
        "min_points": summary56["min_points"],
        "max_points": summary56["max_points"],
        "orbits_with_27_lines": orbits27_56,
        "partition_equals_f4294967296": parts56 == stored4294,
        "partition_equals_F256_g8": parts56 == parts_g8,
        "closure_n_components": len(union56),
        "closure_sources": {
            "f4": len(f4_blocks), "f16": len(f16_blocks),
            "f16384": len(f16384_blocks),
            "union": len(union56), "union_equals_f16_closure":
                union56 == only_f16,
        },
        "bounds": [6, 22],
    }

    # ------------------------------------------------ subfields / closure
    div55 = divisors(55)
    div56 = divisors(56)
    subfields55 = [2 ** d for d in div55]
    subfields56 = [2 ** d for d in div56]
    check("f55_subfield_claims_correct",
          div55 == [1, 5, 11, 55]
          and subfields55 == [2, 32, 2048, Q55]
          and 55 % 5 == 0 and 55 % 11 == 0
          and 32 in subfields55 and 2048 in subfields55,
          {"divisors": div55, "subfields": subfields55})
    check("f56_subfield_claims_correct",
          div56 == [1, 2, 4, 7, 8, 14, 28, 56]
          and subfields56 == [2, 4, 16, 128, 256, 16384, 268435456, Q56]
          and all(56 % d == 0 for d in (2, 4, 7, 14, 28))
          and all(q in subfields56 for q in
                  (4, 16, 128, 16384, 268435456)),
          {"divisors": div56, "subfields": subfields56})
    check("F8_is_not_a_subfield_of_F56",
          3 not in div56 and 56 % 3 == 2 and 8 not in subfields56
          and 8 != 2 and 8 not in (4, 16, 128, 16384, 268435456),
          {"56_mod_3": 56 % 3, "8_in_subfields": 8 in subfields56})
    check("closure_source_fields_are_subfields_of_targets",
          55 % 5 == 0 and 32 == 2 ** 5
          and all(56 % d == 0 for d in (2, 4, 14))
          and 4 == 2 ** 2 and 16 == 2 ** 4 and 16384 == 2 ** 14,
          {"f32": 5, "f4": 2, "f16": 4, "f16384": 14})

    info["subfields"] = {
        "55": {"divisors": div55, "subfields": subfields55},
        "56": {"divisors": div56, "subfields": subfields56,
               "F8_is_subfield": 3 in div56,
               "note": "F256=2^8 is also a subfield of F56 (8|56); the "
                       "claim lists F4,F16,F128,F16384,F268435456, all of "
                       "which are present. F8=2^3 is NOT a subfield."},
    }

    # =================================================== tower_summary (56)
    parts_by_e = {}
    for e in range(1, 57):
        by = defaultdict(list)
        for rep in reps:
            c = class_power[e][cls_f2[rep]]
            by[c].append(rep)
        parts_by_e[e] = {k: sorted(v) for k, v in by.items()}

    check("tower_q_values_56_rows_all_powers_2_to_2pow56",
          tower["q_values"] == QS and len(tower["rows"]) == 56
          and all(q == 2 ** (q.bit_length() - 1) for q in QS), None)

    # per-field stored partitions agree with literal g^e for all 56 fields
    partition_mismatch = []
    for e, q in enumerate(QS, 1):
        if q == 2:
            stored = partition_from_map(class_power[1], iso)
        elif q == 4:
            stored = {k: sorted(v) for k, v in
                      ((e2["square_class"], e2["reps"])
                       for e2 in f4_geo["partition_by_square_class"])}
        else:
            stored = {k: sorted(v) for k, v in
                      field_geo[q]["f%d_frobenius_classes" % q]
                      ["class_to_reps"].items()}
        if stored != parts_by_e[e]:
            partition_mismatch.append({"q": q, "e": e})
    check("all_56_stored_per_field_partitions_equal_literal_g_e",
          not partition_mismatch, partition_mismatch)

    # exact counts from prior-round artifacts
    exact_artifacts = {
        2: iso.get("n_iso_classes") == 36 and len(iso.get("orbits", [])) == 36,
        4: (f4.get("n_f4_isomorphism_classes") == 25
            and len(f4.get("f4_isomorphism_classes", [])) == 25),
        8: (f8.get("n_f8_isomorphism_classes") == 30
            and len(f8.get("f8_isomorphism_classes", [])) == 30),
        16: (f16.get("n_f16_isomorphism_classes") == 22
             and len(f16.get("isomorphism_classes", [])) == 22),
        32: (f32.get("n_f32_isomorphism_classes") == 35
             and len(f32.get("isomorphism_classes", [])) == 35),
        64: (f64["isomorphism_closure"]["n_components"] == 21),
    }
    check("exact_iso_counts_consistent_with_prior_artifacts",
          all(exact_artifacts.values())
          and all(EXACT_COUNTS[q] == (36, 25, 30, 22, 35, 21)[i]
                  for i, q in enumerate((2, 4, 8, 16, 32, 64))),
          exact_artifacts)

    # bound consistency for fields with stored closure / bounds blocks
    bound_issues = []
    for e, q in enumerate(QS, 1):
        nf = len(parts_by_e[e])
        if q in EXACT_COUNTS:
            continue
        if q == 128:
            lower_geo = f128.get("summary", {}).get(
                "lower_bound_f128_classes")
            if lower_geo != nf or lower_geo != 18:
                bound_issues.append({"q": q, "geo_lower": lower_geo,
                                     "nf": nf})
            continue
        d = field_geo[q]
        bk = [k for k in d if k.startswith("bounds_f%d_classes" % q)]
        if len(bk) != 1:
            bound_issues.append({"q": q, "bounds_keys": bk})
            continue
        b = d[bk[0]]
        if b["lower"] != nf:
            bound_issues.append({"q": q, "lower": b["lower"], "nf": nf})
        if not (nf <= b["upper"] <= 36):
            bound_issues.append({"q": q, "upper": b["upper"], "nf": nf})
        if "isomorphism_closure" in d:
            cl = d["isomorphism_closure"]
            comps = normalize_blocks(cl["components"])
            if cl["n_components"] != b["upper"]:
                bound_issues.append({"q": q, "closure_n":
                                     cl["n_components"],
                                     "upper": b["upper"]})
            flat = [x for c in comps for x in c]
            if sorted(flat) != reps or len(flat) != len(set(flat)):
                bound_issues.append({"q": q, "closure_not_partition": True})
            for c in comps:
                if len({class_power[e][cls_f2[r]] for r in c}) != 1:
                    bound_issues.append({"q": q, "split_component": c})
                    break
            for lab in {class_power[e][cls_f2[r]] for r in reps}:
                part = set(rep for rep in reps
                           if class_power[e][cls_f2[rep]] == lab)
                got = set()
                for c in comps:
                    if class_power[e][cls_f2[c[0]]] == lab:
                        got.update(c)
                if got != part:
                    bound_issues.append({"q": q, "not_union": lab})
                    break
    check("all_nonexact_bounds_consistent_with_literal_frob_and_closures",
          not bound_issues, bound_issues[:8])

    # rebuild all 56 tower rows
    expected_rows = []
    nfrob_list, n27_list, tvals_list = [], [], []
    n27_equiv_bad = []
    for e, q in enumerate(QS, 1):
        parts = parts_by_e[e]
        nf = len(parts)
        sizes = Counter(len(v) for v in parts.values())
        n27 = sum(1 for rep in reps
                  if class_power[e][cls_f2[rep]] == "C1")
        n27_fixed = sum(
            1 for rep in reps
            if pc[class_power[e][cls_f2[rep]]]["cycle_type_27"].count(1) == 27)
        if n27 != n27_fixed:
            n27_equiv_bad.append({"q": q, "C1_reps": n27,
                                  "fixed_line_reps": n27_fixed})
        tvals = sorted({pc[class_power[e][cls_f2[rep]]]["trace"]
                        for rep in reps})
        if q in EXACT_COUNTS:
            lo = hi = EXACT_COUNTS[q]
            exact = True
        else:
            lo = nf
            if q == 128:
                hi = 36
            else:
                dd = field_geo[q]
                bk = [k for k in dd if k.startswith("bounds_f%d_classes" % q)]
                hi = dd[bk[0]]["upper"]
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
    check("all_56_tower_rows_equal_independent_rebuild",
          not row_mismatch and len(tower["rows"]) == 56
          and len(expected_rows) == 56,
          [{"i": i, "q": expected_rows[i]["q"],
            "expected": expected_rows[i],
            "stored": tower["rows"][i]} for i in row_mismatch[:5]])
    check("tower_n27_C1_reps_equivalent_to_27_fixed_lines_all_56",
          not n27_equiv_bad, n27_equiv_bad)

    idx55t = QS.index(Q55)
    idx56t = QS.index(Q56)
    new55 = next(r for r in tower["rows"] if r["q"] == Q55)
    new56 = next(r for r in tower["rows"] if r["q"] == Q56)
    check("tower_new_row_36028797018963968_exact",
          new55 == expected_rows[idx55t]
          and new55["degree"] == 55
          and new55["n_frobenius_classes"] == 17
          and new55["n_iso_classes_lower"] == 17
          and new55["n_iso_classes_upper"] == 35
          and new55["iso_classes_exact"] is False
          and new55["n_27_line_orbits"] == 2
          and new55["t_values"] == EXPECTED_T55
          and new55["min_points"] == 1298074214633706835075030044377089
          and new55["max_points"] == 1298074214633707159334203215052801
          and new55["partition_sizes"] == {"1": 6, "2": 7, "3": 2,
                                           "4": 1, "6": 1}
          and new55["invariants_complete"] is None
          and new55["aut"] is None,
          new55)
    check("tower_new_row_72057594037927936_exact",
          new56 == expected_rows[idx56t]
          and new56["degree"] == 56
          and new56["n_frobenius_classes"] == 6
          and new56["n_iso_classes_lower"] == 6
          and new56["n_iso_classes_upper"] == 22
          and new56["iso_classes_exact"] is False
          and new56["n_27_line_orbits"] == 11
          and new56["t_values"] == EXPECTED_T56
          and new56["min_points"] == 5192296858534827484415308253364225
          and new56["max_points"] == 5192296858534828132933654594715649
          and new56["partition_sizes"] == {"11": 1, "2": 1, "4": 2,
                                           "6": 1, "9": 1}
          and new56["invariants_complete"] is None
          and new56["aut"] is None,
          new56)

    # same_partition_groups
    sig = {}
    for e, q in enumerate(QS, 1):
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

    def in_same_group(a, b):
        return any(a in g and b in g for g in groups)

    check("tower_new_group_memberships_all_correct",
          [32, 33554432, 34359738368, Q55] in groups
          and [256, 65536, 4294967296, Q56] in groups
          and in_same_group(32, Q55)
          and in_same_group(256, Q56)
          and in_same_group(65536, Q56)
          and in_same_group(4294967296, Q56)
          and all(Q55 not in g for g in groups
                  if g != [32, 33554432, 34359738368, Q55])
          and all(Q56 not in g for g in groups
                  if g != [256, 65536, 4294967296, Q56]),
          groups)
    check("tower_partition_55_equals_F32_F33554432_F34359738368",
          parts_by_e[55] == parts_by_e[5]
          and parts_by_e[55] == parts_by_e[25]
          and parts_by_e[55] == parts_by_e[35], None)
    check("tower_partition_56_equals_F256_F65536_F4294967296",
          parts_by_e[56] == parts_by_e[8]
          and parts_by_e[56] == parts_by_e[16]
          and parts_by_e[56] == parts_by_e[32], None)

    info["tower_summary"] = {
        "n_rows": len(expected_rows),
        "n_frobenius_classes": nfrob_list,
        "n_27_line_orbits": n27_list,
        "t_values": {str(QS[i]): tvals_list[i] for i in range(56)},
        "same_partition_groups": groups,
        "row_mismatches": row_mismatch,
        "new_rows": {str(Q55): new55, str(Q56): new56},
        "deprecated_or_prior_bounds_note": "For nonexact fields other than "
            "F55/F56, upper bounds are read from the stored prior-round "
            "bounds blocks (or 36 for F128, the trivial F2 upper bound); this "
            "verifier checks lower==literal Frobenius count, upper==stored "
            "artifact, and full closure-component consistency where a "
            "closure is stored, but does not re-derive older upper bounds.",
    }

    # =================================================== small-q sanity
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

    # GF(4) = F2[t]/(t^2+t+1): 0,1,t,t+1 encoded 0,1,2,3.
    MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    POW = [[1, 0, 0, 0], [1, 1, 1, 1], [1, 2, 3, 1], [1, 3, 2, 1]]
    pts4 = []
    for i in range(4):
        for vals in itertools.product(range(4), repeat=3 - i):
            p = [0, 0, 0, 0]
            p[i] = 1
            p[i + 1:] = list(vals)
            pts4.append(tuple(p))
    check("gf4_projective_points_85_distinct",
          len(pts4) == 85 and len(set(pts4)) == 85, len(pts4))

    def eval_f4(cs, x):
        val = 0
        for coef, (a, b, c, d) in zip(cs, MONO):
            if not coef:
                continue
            val ^= MUL[MUL[POW[x[0]][a]][POW[x[1]][b]]][
                MUL[POW[x[2]][c]][POW[x[3]][d]]]
        return val

    q2_rows = {r["rep"]: r for r in q2_geo["rows"]}
    f4_rows = {r["rep"]: r for r in f4_geo["rows"]}
    small_bad = []
    f2_counts, f4_counts = {}, {}
    for rep in reps:
        cs = coeffs[rep]
        c2 = sum(1 for x in range(1, 16) if eval_f2(cs, x) == 0)
        c4 = sum(1 for x in pts4 if eval_f4(cs, x) == 0)
        f2_counts[rep] = c2
        f4_counts[rep] = c4
        t1 = pc[cls_f2[rep]]["trace"]
        sq = class_power[2][cls_f2[rep]]
        t2 = pc[sq]["trace"]
        if (c2 != 5 + 2 * t1 or c2 != q2_rows[rep]["n_points"]
                or c4 != 17 + 4 * t2
                or c4 != f4_rows[rep]["n_points_f4"]
                or f4_rows[rep]["square_class_f4"] != sq):
            small_bad.append({"rep": rep, "F2_count": c2,
                              "F2_expected": 5 + 2 * t1,
                              "F4_count": c4,
                              "F4_expected": 17 + 4 * t2,
                              "sq": sq})
    check("small_q_direct_F2_and_F4_point_counts_match_all36",
          not small_bad, small_bad[:5])
    check("small_q_F2_counts_all_odd",
          all(v % 2 == 1 for v in f2_counts.values()), None)
    info["small_q"] = {
        "2": {
            "source": "direct evaluation of all 36 stored F2 cubic forms at "
                      "all 15 nonzero F2^4 points",
            "point_histogram": {str(k): v for k, v in sorted(
                Counter(f2_counts.values()).items())},
            "formula": "5 + 2*t1",
            "all_36_match": not small_bad,
        },
        "4": {
            "source": "direct evaluation of the same 36 F2 forms at all 85 "
                      "points of P^3(F4) over GF(4)=F2[t]/(t^2+t+1)",
            "point_histogram": {str(k): v for k, v in sorted(
                Counter(f4_counts.values()).items())},
            "formula": "17 + 4*t2",
            "all_36_match": not small_bad,
        },
        "method": "literal g^e partitions checked against every stored "
                  "per-field partition (all 56 fields)",
    }

    # ------------------------------------------------------- concerns/verdict
    concerns = [
        "ARITHMETIC SLIP IN THE CLAIM/DOCSTRING (no numerical effect): the "
        "claim says 56 mod order lies in {0,1,2,8} with d=10 -> 8.  In fact "
        "56 mod order = {0,1,2,6,8}: C25 (order 10) has 56 mod 10 = 6, so "
        "the census code takes k=6 -> power[6][C25] = C15; the k=8 branch "
        "applies to the order-12 classes C13, C24.  Since power[6][C25] = "
        "power[2][power[4][C25]] = C15, every table, trace, histogram and "
        "partition is unchanged.  The docstring lines 14-16 and the same "
        "sentence in K2997/log should be corrected, but no result changes.",
        "The upper bounds 35 (F55) and 22 (F56) rest on stored prior-round "
        "isomorphism classifications, not re-derived from the cubic forms: "
        "F32 isomorphism classes (35, tangent-profile complete) for F55, "
        "and F4 (25), F16 (22) and F16384 (25) isomorphism relations for "
        "F56.  This verifier rebuilds the F56 union as the transitive "
        "closure of those stored relations (22 components, equal to the "
        "F16 closure; F4/F16384 relations do not refine it) and checks "
        "each component lies inside one Frobenius class.  F2048 (for F55), "
        "F128 and F268435456 (for F56) isomorphism classes are not stored, "
        "so those subfield relations are not checked; they are not needed "
        "for the stated upper bounds (each source field is a subfield of "
        "the target: 32 subset F55; 4,16,16384 subset F56).  F256=2^8 is "
        "also a subfield of F56 (8|56) and is not listed in the claim, but "
        "it is harmless: F16 subset F256, so F16 closure already covers it.",
        "F8 is correctly NOT used for F56: 3 does not divide 56.  Note F8 "
        "is not a subfield of F16384 either (3 does not divide 14), so "
        "none of the closure sources can use F8.",
        "Lower bounds (17 and 6) are literal Frobenius-class counts; upper "
        "bounds are not claimed attained.  The F55 and F56 partitions "
        "coincide with F34359738368 and F4294967296 respectively as "
        "claimed; these coincidences are literal class-map checks (g^55 vs "
        "g^35; g^56 vs g^32), not merely copied flags.",
        "Other 54 tower rows: Frobenius counts, orbit counts, t-values, "
        "point ranges and partition sizes are independently rebuilt from "
        "literal g^e; exact iso counts (q<=64) are checked against prior "
        "artifacts; older nonexact upper bounds are checked against their "
        "stored bounds blocks and closure components where present, but "
        "are prior-round dependencies (not re-proved here).  The F128 "
        "upper bound 36 is the trivial F2-class bound.",
    ]

    elapsed = time.time() - t0
    agreement = not failures
    out = {
        "verifier": os.path.basename(__file__),
        "subject": "Round-48 independent verification: F36028797018963968 and "
                   "F72057594037927936 base changes (K2997), 56-field "
                   "tower_summary (K2977)",
        "agreement": agreement,
        "agreement_note": "True means every numerical/structural claim and "
                          "stored artifact checked here agrees.  One "
                          "arithmetic error in the claim/census docstring "
                          "(56 mod order set; C25 k=6 vs k=8) is reported in "
                          "text_discrepancies; it has no numerical effect.",
        "all_checks_passed": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "checks": checks,
        "failures": failures,
        "text_discrepancies": text_discrepancies,
        "concerns": concerns,
        "elapsed_seconds": round(elapsed, 3),
        "info": info,
    }
    with open(os.path.join(
            OUT, "verify_f36028797018963968_f72057594037927936_geometry.json"),
            "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("agreement:", agreement, "checks:", len(checks),
          "passed:", sum(1 for v in checks.values() if v),
          "elapsed:", round(elapsed, 2))
    if failures:
        for f in failures:
            print("FAIL:", f["check"], f["detail"][:600])
    for d in text_discrepancies:
        print("TEXT DISCREPANCY:", d["claim"], "->", d["actual"])
    return out


if __name__ == "__main__":
    main()
