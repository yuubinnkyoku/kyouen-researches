"""Independent verification of Round-40: F549755813888 and F1099511627776
base changes (K2989) plus the extended 40-field tower summary (K2977).

Verifies, without importing f549755813888_f1099511627776_census.py or
tower_summary.py:
  output/f549755813888_base_change_geometry.json,
  output/f1099511627776_base_change_geometry.json,
  output/tower_summary.json (40 rows, updated same_partition_groups).

Method
------
1. Enumerate W(E6) from e6.generators()/e6.enumerate_group() (51840
   permutations of the 27 lines) and label EVERY element by the independent
   signature (order, exact trace from e6.TraceOracle, 27-line cycle type)
   from field_spectrum.json.  Check the 25 signatures are unique and the
   literal class sizes equal field_spectrum.json's `size`.
2. For every one of the 51840 elements compute literal g^1,...,g^40 by
   repeated composition (no power-map lookup) and check that the class of
   g^k depends only on the class of g for every k=1..40.  Check literal
   traces, orders and cycle types of g^39 and g^40 against the target class
   on all 25 classes, the literal formulas
       g^39: 39 mod d in {0,1,3,4,7,9}; k=0 -> C1, k=7 -> c (C20),
           k=9 -> power[3][power[3][c]] (C25), k=4 -> power[4] (C15),
           k=3 -> power[3], k=1 -> c (order 2); identity iff d | 39.
       g^40: cls10 = power[2][power[5][c]], cls20 = power[2][cls10],
           cls40 = power[2][cls20] (literal g^20 squared = g^40; F16,
           F32, F1024, F1048576 = F_{2^4}, F_{2^5}, F_{2^10}, F_{2^20}
           are subfields since 4,5,10,20 | 40); identity iff d | 40.
   Also check the literal permutation identities g^39 = (g^3)^13 =
   (g^13)^3 and g^40 = (g^4)^10 = (g^8)^5 = (g^10)^4 = (g^5)^8 =
   (g^20)^2 = (g^2)^20 on representatives of all 25 classes, and the
   actual subfield lists of F_{2^39} and F_{2^40} among the tower fields.
3. Rebuild all 36 rows, partitions, point/line histograms, t-value sets,
   27-line orbit lists and bounds for both fields from the literal class
   maps and compare against the stored JSONs and hard-coded Round-40
   constants.  F549755813888 partition is compared with literal g^21 and
   stored F2097152; F1099511627776 closure is rebuilt (union-find) from the
   stored F16/F32/F1024/F1048576 isomorphism data and checked to lie inside
   F1099511627776 Frobenius classes, giving 5 <= N <= 21.  F549755813888
   upper bound 30 is checked against the stored F8 isomorphism classes
   (F8 is a subfield since 3 | 39).
4. Rebuild all 40 tower_summary rows from the literal class maps g^e
   (q = 2^e, e = 1..40), comparing every field: q, degree, #Frobenius
   classes, exact/bounded iso counts, #27-line orbits, t-values, point range,
   partition sizes, metadata; for every non-exact field check its stored
   bounds/closure block against the literal Frobenius partition; recompute
   same_partition_groups and the updated group
   [8, 2097152, 8589934592, 549755813888].
5. Small-q sanity: direct evaluation of the 36 stored F2 cubic forms at all
   15 nonzero points of F2^4, 85 points of P^3(F4) and 585 points of
   P^3(F8), checking q^2+1+q*t against the stored q=2/F4/F8 geometry rows;
   and compare literal g^e partitions with every stored per-field partition
   for all 40 fields.

One documentation discrepancy was found and is recorded separately (it does
not affect any stored JSON or computation): the census docstring says
F1099511627776 contains F65536, but F65536 = F_{2^16} and 16 does not divide
40, so it is not a subfield.  The actual closure uses only F16, F32, F1024,
F1048576 (4,5,10,20 | 40), which are all genuine subfields.

Writes only output/verify_f549755813888_f1099511627776_geometry.json.
Run:  uv run --locked python -B verify_f549755813888_f1099511627776_geometry.py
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
Q39 = 549755813888              # 2^39
Q40 = 1099511627776             # 2^40
BASE39 = Q39 * Q39 + 1          # 302231454903657293676545
BASE40 = Q40 * Q40 + 1          # 1208925819614629174706177
QS = [2 ** e for e in range(1, 41)]   # 40 values, q=2^e, e=1..40

# Round-40 claimed constants, hard-coded so a changed JSON cannot move them.
EXPECTED_SIZES_39 = {
    "C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2, "C15": 2,
    "C16": 4, "C17": 3, "C18": 2, "C19": 3, "C20": 6, "C25": 2,
}
EXPECTED_POINT_HIST_39 = {
    302231454902557782048769: 2,
    302231454903107537862657: 7,
    302231454903657293676545: 2,
    302231454904207049490433: 9,
    302231454904756805304321: 2,
    302231454905306561118209: 8,
    302231454906406072745985: 4,
    302231454907505584373761: 2,
}
EXPECTED_LINE_HIST_39 = {0: 4, 1: 9, 2: 2, 3: 11, 5: 2, 7: 2,
                         15: 4, 27: 2}
EXPECTED_T39 = [-2, -1, 0, 1, 2, 3, 5, 7]
EXPECTED_MIN_POINTS_39 = 302231454902557782048769
EXPECTED_MAX_POINTS_39 = 302231454907505584373761
EXPECTED_ORBITS_39 = [66912, 67195]
STMT39 = ("12 <= N_F549755813888 <= 30 (F549755813888-Frobenius classes; "
          "F8 closure 30)")

EXPECTED_SIZES_40 = {"C1": 15, "C6": 9, "C9": 4, "C11": 6, "C14": 2}
EXPECTED_POINT_HIST_40 = {
    1208925819612430151450625: 6,
    1208925819615728686333953: 6,
    1208925819619027221217281: 9,
    1208925819622325756100609: 15,
}
EXPECTED_LINE_HIST_40 = {0: 12, 9: 9, 27: 15}
EXPECTED_T40 = [-2, 1, 4, 7]
EXPECTED_MIN_POINTS_40 = 1208925819612430151450625
EXPECTED_MAX_POINTS_40 = 1208925819622325756100609
EXPECTED_ORBITS_40 = [66880, 66881, 66882, 66891, 66904, 67920, 67928,
                      68105, 68109, 69936, 70162, 70192, 73248, 73250,
                      78091]
STMT40 = ("5 <= N_F1099511627776 <= 21 (F1099511627776-Frobenius classes; "
          "F16/F32/F1024/F1048576 closure)")

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648, 137438953472],
    [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
    [8, 2097152, 8589934592, 549755813888],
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
    549755813888: (12, 30), 1099511627776: (5, 21),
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

CLOSURE40_OF = ("transitive closure of F16-, F32-, F1024-, F1048576-"
                "isomorphisms (all persist; F4 also subset)")
CLOSURE1024_OF = ("transitive closure of F4- and F32-isomorphisms "
                  "(both persist over F1024)")
CLOSURE1048576_OF = ("transitive closure of F1024- and F16-isomorphisms "
                     "(both persist over F1048576)")

INPUT_FIELDS = [
    "f2_isomorphism_classes.json", "field_spectrum.json",
    "class_power_map.json", "f2097152_base_change_geometry.json",
    "f16_isomorphism_classes_final.json", "f1024_base_change_geometry.json",
    "f1048576_base_change_geometry.json",
    "f32_isomorphism_classes.json", "f8_isomorphism_classes.json",
    "f4_isomorphism_classes.json",
    "q2_geometric_fingerprints.json", "f4_base_change_geometry.json",
    "f549755813888_base_change_geometry.json",
    "f1099511627776_base_change_geometry.json", "tower_summary.json",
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


def block_set(blocks):
    return sorted(sorted(v) for v in blocks.values())


def blocks_from_lit(lit_map_k, iso):
    by = defaultdict(list)
    for o in iso["orbits"]:
        by[lit_map_k[o["class"]]].append(o["rep"])
    return {k: sorted(v) for k, v in by.items()}


def int_hist(d):
    return {int(k): int(v) for k, v in d.items()}


def power_perm(p, e):
    r = e6.identity(27)
    for _ in range(e):
        r = e6.compose(r, p)
    return r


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
    f8_iso = load_json("f8_isomorphism_classes.json")
    f4_iso = load_json("f4_isomorphism_classes.json")
    f16_iso = load_json("f16_isomorphism_classes_final.json")
    f32_iso = load_json("f32_isomorphism_classes.json")
    f4_geo = load_json("f4_base_change_geometry.json")
    q2_geo = load_json("q2_geometric_fingerprints.json")
    f1024_geo = load_json("f1024_base_change_geometry.json")
    f1048576_geo = load_json("f1048576_base_change_geometry.json")
    f2097152_geo = load_json("f2097152_base_change_geometry.json")
    g39 = load_json("f549755813888_base_change_geometry.json")
    g40 = load_json("f1099511627776_base_change_geometry.json")
    tower = load_json("tower_summary.json")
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
    orders = {l: pc[l]["order"] for l in labels}

    input_names = ["f549755813888_f1099511627776_census.py",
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

    # ------------------------------------------------- field arithmetic
    check("q39_is_2_to_39_and_39_equals_3_times_13",
          Q39 == 2 ** 39 and 39 == 3 * 13, Q39)
    check("q40_is_2_to_40_and_40_equals_5_times_8",
          Q40 == 2 ** 40 and 40 == 5 * 8, Q40)
    sub39 = [q for q in QS if q < Q39 and 39 % (q.bit_length() - 1) == 0]
    sub40 = [q for q in QS if q < Q40 and 40 % (q.bit_length() - 1) == 0]
    check("proper_subfields_of_f2pow39_among_tower_are_f2_f8_f8192",
          sub39 == [2, 8, 8192], sub39)
    check("proper_subfields_of_f2pow40_among_tower_are_f2_f4_f16_f32_f256_f1024_f1048576",
          sub40 == [2, 4, 16, 32, 256, 1024, 1048576], sub40)
    check("f8_and_f8192_indices_3_and_13_divide_39",
          Q39 % 8 == 0 and 39 % 3 == 0 and Q39 % 8192 == 0 and 39 % 13 == 0,
          None)
    check("f16_f32_f1024_f1048576_indices_4_5_10_20_divide_40",
          40 % 4 == 0 and 40 % 5 == 0 and 40 % 10 == 0 and 40 % 20 == 0,
          None)
    check("f65536_index_16_does_not_divide_40_so_not_a_subfield",
          40 % 16 != 0 and 65536 == 2 ** 16 and 65536 not in sub40,
          {"40_mod_16": 40 % 16, "65536_in_sub40": 65536 in sub40})

    f2_present = sorted(set(cls_f2.values()), key=lambda s: int(s[1:]))
    f2_expected_present = sorted(
        [l for l in labels if pc[l].get("P_at_2", 0) > 0],
        key=lambda s: int(s[1:]))
    check("f2_36_orbits_and_present_classes_match_P_at_2_positive",
          NREPS == 36 and len(set(reps)) == 36
          and f2_present == f2_expected_present
          and len(f2_present) == 18,
          {"n_reps": len(reps), "n_present": len(f2_present)})
    check("field_spectrum_25_classes_sizes_sum_51840",
          NCLS == 25 and sum(pc[l]["size"] for l in labels) == 51840,
          sum(pc[l]["size"] for l in labels))
    check("class_power_map_has_powers_1_to_6",
          sorted(pm["power"], key=int) == ["1", "2", "3", "4", "5", "6"],
          sorted(pm["power"], key=int))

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
    sig_to_label = {k: labels[v] for k, v in sig_to_idx.items()}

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
    rep_element_index = {l: by_label_idx[label_to_idx[l]][0]
                         for l in labels}
    perm_to_index = {p: i for i, p in enumerate(elements)}

    # -------------------- literal g^1..g^40 over ALL 51840 elements
    powers = {k: [-1] * nG for k in range(1, 41)}
    stay = True
    for i, p in enumerate(elements):
        powers[1][i] = elem_label_idx[i]
        cur = p
        for k in range(2, 41):
            cur = e6.compose(cur, p)
            j = perm_to_index.get(cur)
            if j is None or elem_label_idx[j] < 0:
                stay = False
                powers[k][i] = -1
            else:
                powers[k][i] = elem_label_idx[j]
    check("literal_powers_g1_to_g40_all_51840_stay_in_25_classes",
          stay and all(0 <= powers[k][i] for k in range(1, 41)
                       for i in range(nG)), None)

    lit_map = {k: {l: labels[powers[k][rep_element_index[l]]]
                   for l in labels} for k in range(1, 41)}
    const_bad = []
    for k in range(1, 41):
        lm = lit_map[k]
        for i in range(nG):
            li = elem_label_idx[i]
            if li < 0:
                continue
            if powers[k][i] != label_to_idx[lm[labels[li]]]:
                const_bad.append({"k": k, "i": i})
                if len(const_bad) >= 2:
                    break
        if const_bad:
            break
    check("literal_power_class_map_constant_on_all_51840_elements_k1_40",
          not const_bad, const_bad)
    check("stored_class_power_map_k1_to_6_equals_literal",
          all(pm["power"][str(k)] == lit_map[k] for k in range(1, 7)),
          {k: [pm["power"][str(k)][l], lit_map[k][l]] for k in range(1, 7)
           for l in labels if pm["power"][str(k)][l] != lit_map[k][l]})

    # literal tables for g^39 and g^40 on all 25 classes
    rep_power_perms = {}
    literal_table = {}
    for l in labels:
        p = elements[rep_element_index[l]]
        pws = [None] * 41
        pws[1] = p
        cur = p
        for k in range(2, 41):
            cur = e6.compose(cur, p)
            pws[k] = cur
        rep_power_perms[l] = pws
        row = {}
        for e in (39, 40):
            q = pws[e]
            ct = cycle_type(q)
            tr = oracle.trace_num(q) // den
            o = order_of_ct(ct)
            lab = sig_to_label.get((o, tr, ct))
            row["g%d" % e] = {"class": lab, "trace": tr, "order": o,
                              "cycle_type": ct,
                              "fixed_lines": ct.count(1)}
        literal_table[l] = row

    lit_bad = []
    for l in labels:
        for e in (39, 40):
            row = literal_table[l]["g%d" % e]
            target = lit_map[e][l]
            if (row["class"] != target
                    or row["trace"] != pc[target]["trace"]
                    or row["order"] != pc[target]["order"]
                    or row["cycle_type"]
                    != tuple(sorted(pc[target]["cycle_type_27"],
                                    reverse=True))):
                lit_bad.append({"class": l, "e": e, "target": target,
                                "literal": {k: (list(v) if isinstance(v, tuple)
                                                else v)
                                            for k, v in row.items()}})
    check("literal_g39_g40_traces_orders_cycletypes_equal_target_class_all25",
          not lit_bad, lit_bad[:3])

    mods39 = sorted({39 % orders[l] for l in labels})
    mods40 = sorted({40 % orders[l] for l in labels})
    check("39_mod_order_values_are_0_1_3_4_7_9",
          mods39 == [0, 1, 3, 4, 7, 9], mods39)
    check("40_mod_order_values_are_0_1_4", mods40 == [0, 1, 4], mods40)
    by_order_mod39 = defaultdict(set)
    by_order_mod40 = defaultdict(set)
    for l in labels:
        by_order_mod39[orders[l]].add(39 % orders[l])
        by_order_mod40[orders[l]].add(40 % orders[l])
    check("39_mod_order_by_order_matches_census_docstring",
          {d: sorted(v) for d, v in by_order_mod39.items()}
          == {1: [0], 2: [1], 3: [0], 4: [3], 5: [4], 6: [3], 8: [7],
              9: [3], 10: [9], 12: [3]},
          {d: sorted(v) for d, v in by_order_mod39.items()})
    check("40_mod_order_by_order_is_0_if_d_divides_40_else_1_or_4",
          {d: sorted(v) for d, v in by_order_mod40.items()}
          == {1: [0], 2: [0], 3: [1], 4: [0], 5: [0], 6: [4], 8: [0],
              9: [4], 10: [0], 12: [4]},
          {d: sorted(v) for d, v in by_order_mod40.items()})

    check("g39_equals_g_k_with_k_39_mod_order_all25",
          all(lit_map[39][l]
              == ("C1" if 39 % orders[l] == 0
                  else lit_map[39 % orders[l]][l]) for l in labels),
          {l: [lit_map[39][l], lit_map[39 % orders[l]][l]]
           for l in labels if 39 % orders[l] != 0
           and lit_map[39][l] != lit_map[39 % orders[l]][l]})
    check("g40_equals_g_k_with_k_40_mod_order_all25",
          all(lit_map[40][l]
              == ("C1" if 40 % orders[l] == 0
                  else lit_map[40 % orders[l]][l]) for l in labels),
          {l: [lit_map[40][l], lit_map[40 % orders[l]][l]]
           for l in labels if 40 % orders[l] != 0
           and lit_map[40][l] != lit_map[40 % orders[l]][l]})

    def formula39(l):
        d = orders[l]
        k = 39 % d
        if k == 0:
            return "C1"
        if k == 7:
            return l
        if k == 9:
            return pm["power"]["3"][pm["power"]["3"][l]]
        if k == 4:
            return pm["power"]["4"][l]
        if k == 3:
            return pm["power"]["3"][l]
        if k == 1:
            return l
        return "UNHANDLED_%d" % k

    bad39 = {l: [lit_map[39][l], formula39(l)] for l in labels
             if lit_map[39][l] != formula39(l)}
    check("literal_g39_equals_census_k_rule_formula_all25",
          not bad39, bad39)

    def formula40(l):
        cls10 = pm["power"]["2"][pm["power"]["5"][l]]
        cls20 = pm["power"]["2"][cls10]
        return pm["power"]["2"][cls20]

    bad40 = {l: [lit_map[40][l], formula40(l)] for l in labels
             if lit_map[40][l] != formula40(l)}
    check("literal_g40_equals_census_cls10_cls20_cls40_formula_all25",
          not bad40, bad40)
    check("literal_g10_equals_power2_power5_all25",
          all(lit_map[10][l] == pm["power"]["2"][pm["power"]["5"][l]]
              for l in labels),
          {l: lit_map[10][l] for l in labels
           if lit_map[10][l] != pm["power"]["2"][pm["power"]["5"][l]]})
    check("literal_g20_equals_power2_of_literal_g10_all25",
          all(lit_map[20][l]
              == pm["power"]["2"][lit_map[10][l]] for l in labels),
          {l: [lit_map[20][l], pm["power"]["2"][lit_map[10][l]]]
           for l in labels
           if lit_map[20][l] != pm["power"]["2"][lit_map[10][l]]})
    check("literal_g40_equals_power2_of_literal_g20_all25",
          all(lit_map[40][l]
              == pm["power"]["2"][lit_map[20][l]] for l in labels),
          {l: [lit_map[40][l], pm["power"]["2"][lit_map[20][l]]]
           for l in labels
           if lit_map[40][l] != pm["power"]["2"][lit_map[20][l]]})
    check("g39_identity_class_iff_order_divides_39_all25",
          all((lit_map[39][l] == "C1") == (39 % orders[l] == 0)
              for l in labels))
    check("g40_identity_class_iff_order_divides_40_all25",
          all((lit_map[40][l] == "C1") == (40 % orders[l] == 0)
              for l in labels))

    rem7 = sorted(l for l in labels if 39 % orders[l] == 7)
    check("rem7_classes_are_C20_and_literal_g7_g39_equal_g",
          rem7 == ["C20"]
          and all(lit_map[7][l] == lit_map[39][l] == l for l in rem7),
          rem7)
    rem9 = sorted(l for l in labels if 39 % orders[l] == 9)
    check("rem9_classes_are_C25_and_g39_equals_power3_power3",
          rem9 == ["C25"]
          and all(lit_map[39][l] == lit_map[9][l]
                  == pm["power"]["3"][pm["power"]["3"][l]]
                  for l in rem9), rem9)
    rem4 = sorted(l for l in labels if 39 % orders[l] == 4)
    check("rem4_classes_are_C15_and_g39_equals_power4",
          rem4 == ["C15"]
          and all(lit_map[39][l] == lit_map[4][l] == pm["power"]["4"][l]
                  for l in rem4), rem4)
    rem1 = sorted(l for l in labels if 39 % orders[l] == 1)
    check("rem1_classes_are_order2_classes_and_g39_equals_g",
          rem1 == ["C16", "C17", "C2", "C3"]
          and all(lit_map[39][l] == l for l in rem1), rem1)
    rem3 = sorted(l for l in labels if 39 % orders[l] == 3)
    check("rem3_classes_are_order_4_6_9_12_classes_and_g39_equals_power3",
          rem3 == sorted(l for l in labels
                         if orders[l] in (4, 6, 9, 12))
          and all(lit_map[39][l] == lit_map[3][l] == pm["power"]["3"][l]
                  for l in rem3), rem3)

    # literal permutation identities (subfield Frobenius powers + square)
    sq_bad = [l for l in labels
              if e6.compose(rep_power_perms[l][20],
                            rep_power_perms[l][20])
              != rep_power_perms[l][40]]
    check("literal_square_of_g20_equals_g40_perm_all25",
          not sq_bad, sq_bad)
    rel39_bad = []
    rel40_bad = []
    for l in labels:
        pws = rep_power_perms[l]
        if not (power_perm(pws[3], 13) == pws[39]
                == power_perm(pws[13], 3)):
            rel39_bad.append(l)
        vals = [power_perm(pws[4], 10), power_perm(pws[8], 5),
                power_perm(pws[10], 4), power_perm(pws[5], 8),
                power_perm(pws[20], 2), power_perm(pws[2], 20), pws[40]]
        if any(v != pws[40] for v in vals):
            rel40_bad.append(l)
    check("g39_equals_g3_pow13_and_g13_pow3_perm_all25",
          not rel39_bad, rel39_bad)
    check("g40_equals_g4_pow10_g8_pow5_g10_pow4_g5_pow8_g20_sq_g2_pow20_perm_all25",
          not rel40_bad, rel40_bad)

    # ------------------------------------------- partition coincidences
    parts_by_e = {e: blocks_from_lit(lit_map[e], iso)
                  for e in range(1, 41)}
    bs = {e: block_set(parts_by_e[e]) for e in range(1, 41)}
    f2097152_stored = {
        k: sorted(v) for k, v in
        f2097152_geo["f2097152_frobenius_classes"]["class_to_reps"].items()}
    f2097152_sizes = {
        k: len(v) for k, v in
        f2097152_geo["f2097152_frobenius_classes"]["class_to_reps"].items()}
    check("g39_partition_equals_literal_g3_g21_g33",
          bs[39] == bs[3] == bs[21] == bs[33],
          {"39_vs_3": bs[39] == bs[3], "39_vs_21": bs[39] == bs[21],
           "39_vs_33": bs[39] == bs[33]})
    check("g39_labelled_class_map_equals_g3_g21_g33_on_present_classes",
          all(lit_map[39][l] == lit_map[3][l] == lit_map[21][l]
              == lit_map[33][l] for l in f2_present),
          {l: [lit_map[39][l], lit_map[3][l], lit_map[21][l],
               lit_map[33][l]] for l in f2_present
           if not (lit_map[39][l] == lit_map[3][l] == lit_map[21][l]
                   == lit_map[33][l])})
    check("f2097152_stored_partition_equals_literal_g21",
          f2097152_stored == parts_by_e[21], None)
    check("g39_partition_equals_f2097152_stored_partition",
          bs[39] == block_set(f2097152_stored), None)
    check("g39_frobenius_class_sizes_equal_f2097152_sizes",
          {k: len(v) for k, v in parts_by_e[39].items()} == f2097152_sizes,
          {k: [len(parts_by_e[39].get(k, [])), f2097152_sizes.get(k)]
           for k in set(parts_by_e[39]) | set(f2097152_sizes)
           if len(parts_by_e[39].get(k, [])) != f2097152_sizes.get(k)})
    check("g40_partition_is_unique_among_all_40_fields",
          all(bs[40] != bs[e] for e in range(1, 40)), None)

    # =================================================== F549755813888
    rows39 = []
    row39_bad = []
    divisors39 = (1, 3, 13, 39)
    for rep in reps:
        l = cls_f2[rep]
        c39 = lit_map[39][l]
        t = pc[c39]["trace"]
        npts = BASE39 + Q39 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_formula = sum(d * cc.get(d, 0) for d in divisors39)
        nl_lit = literal_table[l]["g39"]["fixed_lines"]
        if nl_lit != nl_formula:
            row39_bad.append({"rep": rep, "literal_fixed_lines": nl_lit,
                              "formula": nl_formula})
        rows39.append({
            "rep": rep, "class_f2": l, "class_f549755813888": c39,
            "t39": t, "n_points_f549755813888": npts,
            "n_lines_f549755813888": nl_formula,
        })
    check("f39_line_formula_c1_3c3_13c13_39c39_equals_literal_fixed_lines",
          not row39_bad, row39_bad[:5])
    line39_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors39)
        fixed = literal_table[l]["g39"]["fixed_lines"]
        if nl != fixed:
            line39_all_bad.append({"class": l, "formula": nl,
                                   "fixed": fixed})
    check("f39_line_formula_equals_literal_fixed_lines_all_25_classes",
          not line39_all_bad, line39_all_bad[:5])
    check("f39_rebuilt_rows_equal_stored_rows",
          rows39 == g39["rows"],
          [i for i, (a, b) in enumerate(zip(rows39, g39["rows"]))
           if a != b][:5])
    check("f39_row_count_36",
          len(rows39) == 36 == len(g39["rows"]), len(rows39))

    by39 = defaultdict(list)
    for r in rows39:
        by39[r["class_f549755813888"]].append(r["rep"])
    sizes39 = {k: len(v) for k, v in sorted(
        by39.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps39 = {k: sorted(v) for k, v in sorted(
        by39.items(), key=lambda kv: int(kv[0][1:]))}
    check("f39_12_frobenius_classes", len(by39) == 12, len(by39))
    check("f39_frobenius_class_sizes_equal_claim",
          sizes39 == EXPECTED_SIZES_39, sizes39)
    check("f39_stored_frobenius_block_equals_recomputed",
          g39["f549755813888_frobenius_classes"]["n"] == len(by39)
          and g39["f549755813888_frobenius_classes"]["sizes"] == sizes39
          and g39["f549755813888_frobenius_classes"]["class_to_reps"]
          == class_to_reps39,
          g39["f549755813888_frobenius_classes"])

    point_hist39 = dict(Counter(r["n_points_f549755813888"]
                                for r in rows39))
    line_hist39 = dict(Counter(r["n_lines_f549755813888"]
                               for r in rows39))
    check("f39_point_histogram_equals_claim",
          point_hist39 == EXPECTED_POINT_HIST_39, point_hist39)
    check("f39_line_histogram_equals_claim",
          line_hist39 == EXPECTED_LINE_HIST_39, line_hist39)
    check("f39_stored_point_histogram_equals_recomputed",
          int_hist(g39["point_count_histogram"]) == point_hist39,
          g39["point_count_histogram"])
    check("f39_stored_line_histogram_equals_recomputed",
          int_hist(g39["line_count_histogram"]) == line_hist39,
          g39["line_count_histogram"])
    check("f39_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f549755813888"]
              == Q39 * Q39 + 1 + Q39 * r["t39"] for r in rows39)
          and all(r["n_points_f549755813888"] > 0 for r in rows39), None)
    check("f39_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f549755813888"] <= 27 for r in rows39), None)

    orbits27_39 = sorted(r["rep"] for r in rows39
                         if r["n_lines_f549755813888"] == 27)
    reps_C1_39 = sorted(rep for rep in reps
                        if lit_map[39][cls_f2[rep]] == "C1")
    check("f39_27_line_orbits_equal_claim",
          orbits27_39 == EXPECTED_ORBITS_39, orbits27_39)
    check("f39_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_39 == reps_C1_39 and orbits27_39 == by39.get("C1"),
          {"n_lines": orbits27_39, "C1": reps_C1_39})
    tvals39 = sorted({r["t39"] for r in rows39})
    check("f39_t39_values_equal_claim", tvals39 == EXPECTED_T39, tvals39)

    parts39 = {k: sorted(v) for k, v in by39.items()}
    check("f39_partition_equals_f2097152_flag_is_true",
          g39["partition_equals_f2097152"] is True)
    check("f39_partition_has_12_blocks_and_is_not_the_18_block_f2_partition",
          len(bs[39]) == 12 and len(bs[1]) == 18 and bs[39] != bs[1],
          {"f39_blocks": len(bs[39]), "f2_blocks": len(bs[1])})

    # F8 closure gives the upper bound 30 (F8 = F_{2^3} is a subfield).
    f8_blocks = normalize_blocks(
        [c["members"] for c in f8_iso["f8_isomorphism_classes"]])
    flat_f8 = [x for b in f8_blocks for x in b]
    check("f8_iso_classes_30_cover_36_reps_once",
          len(f8_blocks) == 30
          and f8_iso.get("n_f8_isomorphism_classes") == 30
          and len(f8_iso["f8_isomorphism_classes"]) == 30
          and sorted(flat_f8) == reps
          and len(flat_f8) == len(set(flat_f8)),
          {"n_components": len(f8_blocks), "n_flat": len(flat_f8)})
    comp_bad39 = [b for b in f8_blocks
                  if len({lit_map[39][cls_f2[r]] for r in b}) != 1]
    check("each_f8_iso_class_inside_one_f39_frobenius_class",
          not comp_bad39, comp_bad39[:5])
    union_bad39 = []
    for lab, mem in by39.items():
        part = set(mem)
        got = set()
        for b in f8_blocks:
            if lit_map[39][cls_f2[b[0]]] == lab:
                got.update(b)
        if got != part:
            union_bad39.append({"class": lab, "part": sorted(part),
                                "got": sorted(got)})
    check("every_f39_frobenius_class_is_union_of_f8_iso_classes",
          not union_bad39, union_bad39[:3])
    check("f39_upper_bound_30_equals_f8_exact_iso_count_and_3_divides_39",
          len(f8_blocks) == 30 == ISO_EXACT[8] and 39 % 3 == 0
          and 12 == len(by39) <= len(f8_blocks) == 30, None)

    summary39 = {
        "t39_values": tvals39,
        "min_points": min(r["n_points_f549755813888"] for r in rows39),
        "max_points": max(r["n_points_f549755813888"] for r in rows39),
        "n_orbits_with_27_f549755813888_lines":
            sum(1 for r in rows39 if r["n_lines_f549755813888"] == 27),
        "orbits_with_27_f549755813888_lines": orbits27_39,
        "lower_bound_f549755813888_classes": len(by39),
        "upper_bound_f549755813888_classes": 30,
    }
    check("f39_min_max_points_equal_claim",
          summary39["min_points"] == EXPECTED_MIN_POINTS_39
          and summary39["max_points"] == EXPECTED_MAX_POINTS_39
          and g39["summary"].get("min_points") == EXPECTED_MIN_POINTS_39
          and g39["summary"].get("max_points") == EXPECTED_MAX_POINTS_39,
          [summary39["min_points"], summary39["max_points"]])
    check("f39_summary_block_equals_recomputed",
          g39["summary"] == summary39, g39["summary"])
    g39_checks = {
        "all_36_rows": len(rows39) == 36,
        "partition_equals_f2097152": bs[39] == block_set(f2097152_stored),
        "twelve_f549755813888_frobenius_classes": len(by39) == 12,
    }
    check("f39_checks_block_equals_recomputed",
          g39["checks"] == g39_checks, g39["checks"])
    check("f39_bounds_block_equals_claim",
          g39["bounds_f549755813888_classes"]
          == {"lower": 12, "upper": 30, "statement": STMT39},
          g39["bounds_f549755813888_classes"])
    check("f39_bounds_valid_12_le_N_le_30",
          12 == len(by39) <= 30 == len(f8_blocks), None)
    check("f39_header_fields_and_keys_correct",
          g39["q_from"] == 2 and g39["q_to"] == Q39
          and g39["n_f2_orbits"] == 36
          and "isomorphism_closure" not in g39
          and sorted(g39) == sorted([
              "bounds_f549755813888_classes", "checks",
              "f549755813888_frobenius_classes", "line_count_histogram",
              "n_f2_orbits", "partition_equals_f2097152",
              "point_count_histogram", "q_from", "q_to", "rows", "source",
              "summary"]),
          sorted(g39))

    info["f549755813888"] = {
        "degree": 39, "q": Q39,
        "n_frobenius_classes": len(by39),
        "frobenius_class_sizes": sizes39,
        "frobenius_class_to_reps": class_to_reps39,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist39.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist39.items())},
        "t39_values": tvals39,
        "min_points": summary39["min_points"],
        "max_points": summary39["max_points"],
        "orbits_with_27_lines": orbits27_39,
        "partition_equals_f2097152": bs[39] == block_set(f2097152_stored),
        "partition_equals_literal_g21": bs[39] == bs[21],
        "partition_equals_literal_g3_g33": bs[39] == bs[3] == bs[33],
        "f8_closure": {
            "n_components": len(f8_blocks),
            "component_sizes": {str(k): v for k, v in sorted(Counter(
                len(b) for b in f8_blocks).items())},
            "each_component_inside_one_f39_frobenius_class":
                not comp_bad39,
            "every_f39_class_union_of_components": not union_bad39,
        },
        "bounds": [12, 30],
        "rows_equal_stored": rows39 == g39["rows"],
    }

    # =================================================== F1099511627776
    f16_blocks = normalize_blocks(
        [c["members"] if isinstance(c, dict) else c
         for c in f16_iso["isomorphism_classes"]])
    f32_blocks = normalize_blocks(
        [c["members"] if isinstance(c, dict) else c
         for c in f32_iso["isomorphism_classes"]])
    f1024_closure = f1024_geo["isomorphism_closure"]
    f1048576_closure = f1048576_geo["isomorphism_closure"]
    f1024_blocks = normalize_blocks(f1024_closure["components"])
    f1048576_blocks = normalize_blocks(f1048576_closure["components"])

    for nm, blocks in (("f16", f16_blocks), ("f32", f32_blocks),
                       ("f1024", f1024_blocks),
                       ("f1048576", f1048576_blocks)):
        flat = [x for b in blocks for x in b]
        check("%s_isomorphism_blocks_cover_36_reps_once" % nm,
              sorted(flat) == reps and len(flat) == len(set(flat)) == 36,
              {"n_components": len(blocks), "n_flat": len(flat)})
    check("f16_exact_iso_count_22_equals_iso_exact",
          len(f16_blocks) == 22 == ISO_EXACT[16], len(f16_blocks))
    check("f32_exact_iso_count_35_equals_iso_exact",
          len(f32_blocks) == 35 == ISO_EXACT[32], len(f32_blocks))
    check("f1024_closure_24_components_and_metadata",
          len(f1024_blocks) == 24
          and f1024_closure["n_components"] == 24
          and f1024_closure["closure_of"] == CLOSURE1024_OF,
          {k: v for k, v in f1024_closure.items() if k != "components"})
    check("f1048576_closure_21_components_and_metadata",
          len(f1048576_blocks) == 21
          and f1048576_closure["n_components"] == 21
          and f1048576_closure["closure_of"] == CLOSURE1048576_OF,
          {k: v for k, v in f1048576_closure.items()
           if k != "components"})
    check("f1024_closure_sources_2_and_5_divide_10",
          10 % 2 == 0 and 10 % 5 == 0, None)
    check("f1048576_closure_sources_10_and_4_divide_20",
          20 % 10 == 0 and 20 % 4 == 0, None)
    check("f40_closure_sources_4_5_10_20_all_divide_40",
          40 % 4 == 0 and 40 % 5 == 0 and 40 % 10 == 0 and 40 % 20 == 0,
          None)

    src_checks = [
        ("f16", f16_blocks, 4), ("f32", f32_blocks, 5),
        ("f1024", f1024_blocks, 10), ("f1048576", f1048576_blocks, 20),
    ]
    for nm, blocks, e in src_checks:
        bad = [b for b in blocks
               if len({lit_map[e][cls_f2[r]] for r in b}) != 1]
        check("%s_iso_blocks_inside_one_g%d_frobenius_class" % (nm, e),
              not bad, bad[:5])

    # union-find over all four isomorphism sources
    parent = list(range(36))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    rep_index = {r: i for i, r in enumerate(reps)}
    for blocks in (f16_blocks, f32_blocks, f1024_blocks,
                   f1048576_blocks):
        for b in blocks:
            for x in b[1:]:
                union(rep_index[b[0]], rep_index[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(rep_index[r])].append(r)
    components40 = sorted([sorted(v) for v in comp.values()],
                          key=lambda v: (-len(v), v))
    check("union_of_f16_f32_f1024_f1048576_isos_gives_21_components",
          len(components40) == 21, len(components40))
    closure40 = g40["isomorphism_closure"]
    stored_components40 = normalize_blocks(closure40["components"])
    check("f40_stored_closure_components_equal_recomputed",
          stored_components40 == components40, None)
    check("f40_closure_equals_f1048576_closure_components",
          components40 == f1048576_blocks, None)
    comp_bad40 = [b for b in components40
                  if len({lit_map[40][cls_f2[r]] for r in b}) != 1]
    check("each_f40_closure_component_inside_one_f40_frobenius_class",
          not comp_bad40, comp_bad40[:5])

    rows40 = []
    row40_bad = []
    divisors40 = (1, 2, 4, 5, 8, 10, 20, 40)
    for rep in reps:
        l = cls_f2[rep]
        c40 = lit_map[40][l]
        t = pc[c40]["trace"]
        npts = BASE40 + Q40 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_formula = sum(d * cc.get(d, 0) for d in divisors40)
        nl_lit = literal_table[l]["g40"]["fixed_lines"]
        if nl_lit != nl_formula:
            row40_bad.append({"rep": rep, "literal_fixed_lines": nl_lit,
                              "formula": nl_formula})
        rows40.append({
            "rep": rep, "class_f2": l, "class_f1099511627776": c40,
            "t40": t, "n_points_f1099511627776": npts,
            "n_lines_f1099511627776": nl_formula,
        })
    check("f40_line_formula_c1_2c2_4c4_5c5_8c8_10c10_20c20_40c40_equals_literal_fixed_lines",
          not row40_bad, row40_bad[:5])
    line40_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors40)
        fixed = literal_table[l]["g40"]["fixed_lines"]
        if nl != fixed:
            line40_all_bad.append({"class": l, "formula": nl,
                                   "fixed": fixed})
    check("f40_line_formula_equals_literal_fixed_lines_all_25_classes",
          not line40_all_bad, line40_all_bad[:5])
    check("f40_rebuilt_rows_equal_stored_rows",
          rows40 == g40["rows"],
          [i for i, (a, b) in enumerate(zip(rows40, g40["rows"]))
           if a != b][:5])
    check("f40_row_count_36",
          len(rows40) == 36 == len(g40["rows"]), len(rows40))

    by40 = defaultdict(list)
    for r in rows40:
        by40[r["class_f1099511627776"]].append(r["rep"])
    sizes40 = {k: len(v) for k, v in sorted(
        by40.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps40 = {k: sorted(v) for k, v in sorted(
        by40.items(), key=lambda kv: int(kv[0][1:]))}
    check("f40_5_frobenius_classes", len(by40) == 5, len(by40))
    check("f40_frobenius_class_sizes_equal_claim",
          sizes40 == EXPECTED_SIZES_40, sizes40)
    check("f40_stored_frobenius_block_equals_recomputed",
          g40["f1099511627776_frobenius_classes"]["n"] == len(by40)
          and g40["f1099511627776_frobenius_classes"]["sizes"] == sizes40
          and g40["f1099511627776_frobenius_classes"]["class_to_reps"]
          == class_to_reps40,
          g40["f1099511627776_frobenius_classes"])

    point_hist40 = dict(Counter(r["n_points_f1099511627776"]
                                for r in rows40))
    line_hist40 = dict(Counter(r["n_lines_f1099511627776"]
                               for r in rows40))
    check("f40_point_histogram_equals_claim",
          point_hist40 == EXPECTED_POINT_HIST_40, point_hist40)
    check("f40_line_histogram_equals_claim",
          line_hist40 == EXPECTED_LINE_HIST_40, line_hist40)
    check("f40_stored_point_histogram_equals_recomputed",
          int_hist(g40["point_count_histogram"]) == point_hist40,
          g40["point_count_histogram"])
    check("f40_stored_line_histogram_equals_recomputed",
          int_hist(g40["line_count_histogram"]) == line_hist40,
          g40["line_count_histogram"])
    check("f40_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f1099511627776"]
              == Q40 * Q40 + 1 + Q40 * r["t40"] for r in rows40)
          and all(r["n_points_f1099511627776"] > 0 for r in rows40), None)
    check("f40_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f1099511627776"] <= 27 for r in rows40), None)

    orbits27_40 = sorted(r["rep"] for r in rows40
                         if r["n_lines_f1099511627776"] == 27)
    reps_C1_40 = sorted(rep for rep in reps
                        if lit_map[40][cls_f2[rep]] == "C1")
    check("f40_27_line_orbits_equal_claim",
          orbits27_40 == EXPECTED_ORBITS_40, orbits27_40)
    check("f40_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_40 == reps_C1_40 and orbits27_40 == by40.get("C1"),
          {"n_lines": orbits27_40, "C1": reps_C1_40})
    tvals40 = sorted({r["t40"] for r in rows40})
    check("f40_t40_values_equal_claim", tvals40 == EXPECTED_T40, tvals40)

    union_bad40 = []
    for lab, mem in by40.items():
        part = set(mem)
        got = set()
        for b in components40:
            if lit_map[40][cls_f2[b[0]]] == lab:
                got.update(b)
        if got != part:
            union_bad40.append({"class": lab, "part": sorted(part),
                                "got": sorted(got)})
    check("every_f40_frobenius_class_is_union_of_closure_components",
          not union_bad40, union_bad40[:3])
    check("f40_closure_metadata_correct",
          closure40["n_components"] == 21
          and closure40["closure_of"] == CLOSURE40_OF
          and closure40[
              "each_component_inside_one_f1099511627776_frobenius_class"]
          is True,
          {k: v for k, v in closure40.items() if k != "components"})
    check("f40_closure_21_upper_bound_valid_given_subfields",
          len(by40) == 5 <= len(components40) == 21, None)

    summary40 = {
        "t40_values": tvals40,
        "min_points": min(r["n_points_f1099511627776"] for r in rows40),
        "max_points": max(r["n_points_f1099511627776"] for r in rows40),
        "n_orbits_with_27_f1099511627776_lines":
            sum(1 for r in rows40 if r["n_lines_f1099511627776"] == 27),
        "orbits_with_27_f1099511627776_lines": orbits27_40,
        "lower_bound_f1099511627776_classes": len(by40),
        "upper_bound_f1099511627776_classes": len(components40),
    }
    check("f40_min_max_points_equal_claim",
          summary40["min_points"] == EXPECTED_MIN_POINTS_40
          and summary40["max_points"] == EXPECTED_MAX_POINTS_40
          and g40["summary"].get("min_points") == EXPECTED_MIN_POINTS_40
          and g40["summary"].get("max_points") == EXPECTED_MAX_POINTS_40,
          [summary40["min_points"], summary40["max_points"]])
    check("f40_summary_block_equals_recomputed",
          g40["summary"] == summary40, g40["summary"])
    g40_checks = {
        "all_36_rows": len(rows40) == 36,
        "closure_21_components_inside_frobenius_classes":
            not comp_bad40 and not union_bad40,
        "five_f1099511627776_frobenius_classes": len(by40) == 5,
    }
    check("f40_checks_block_equals_recomputed",
          g40["checks"] == g40_checks, g40["checks"])
    check("f40_bounds_block_equals_claim",
          g40["bounds_f1099511627776_classes"]
          == {"lower": 5, "upper": 21, "statement": STMT40},
          g40["bounds_f1099511627776_classes"])
    check("f40_bounds_valid_5_le_N_le_21",
          5 == len(by40) <= len(components40) == 21, None)
    check("f40_header_fields_and_keys_correct",
          g40["q_from"] == 2 and g40["q_to"] == Q40
          and g40["n_f2_orbits"] == 36
          and sorted(g40) == sorted([
              "bounds_f1099511627776_classes", "checks",
              "f1099511627776_frobenius_classes", "isomorphism_closure",
              "line_count_histogram", "n_f2_orbits",
              "point_count_histogram", "q_from", "q_to", "rows", "source",
              "summary"]),
          sorted(g40))

    info["f1099511627776"] = {
        "degree": 40, "q": Q40,
        "n_frobenius_classes": len(by40),
        "frobenius_class_sizes": sizes40,
        "frobenius_class_to_reps": class_to_reps40,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist40.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist40.items())},
        "t40_values": tvals40,
        "min_points": summary40["min_points"],
        "max_points": summary40["max_points"],
        "orbits_with_27_lines": orbits27_40,
        "closure": {
            "n_components": len(components40),
            "components": components40,
            "component_sizes": {str(k): v for k, v in sorted(Counter(
                len(b) for b in components40).items())},
            "closure_of": closure40["closure_of"],
            "each_component_inside_one_f40_frobenius_class":
                not comp_bad40,
            "every_frobenius_class_union_of_components": not union_bad40,
            "equals_f1048576_closure_components":
                components40 == f1048576_blocks,
            "source_component_counts": {
                "f16": len(f16_blocks), "f32": len(f32_blocks),
                "f1024": len(f1024_blocks),
                "f1048576": len(f1048576_blocks)},
        },
        "bounds": [5, 21],
        "rows_equal_stored": rows40 == g40["rows"],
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
        "39_mod_order_set": mods39,
        "40_mod_order_set": mods40,
        "39_mod_by_order": {str(d): sorted(v) for d, v in
                            sorted(by_order_mod39.items())},
        "40_mod_by_order": {str(d): sorted(v) for d, v in
                            sorted(by_order_mod40.items())},
        "class_f2_to_class_g39": {l: lit_map[39][l] for l in labels},
        "class_f2_to_class_g40": {l: lit_map[40][l] for l in labels},
        "class_f2_to_class_g3": {l: lit_map[3][l] for l in labels},
        "class_f2_to_class_g21": {l: lit_map[21][l] for l in labels},
        "g39_partition_equals_g3_g21_g33":
            bs[39] == bs[3] == bs[21] == bs[33],
        "g39_labelled_map_equals_g3_g21_g33_on_present":
            all(lit_map[39][l] == lit_map[3][l] == lit_map[21][l]
                == lit_map[33][l] for l in f2_present),
        "per_class_literal": {
            l: {
                "order": orders[l],
                "39_mod_order": 39 % orders[l],
                "40_mod_order": 40 % orders[l],
                "g3_class": lit_map[3][l],
                "g7_class": lit_map[7][l],
                "g10_class": lit_map[10][l],
                "g13_class": lit_map[13][l],
                "g20_class": lit_map[20][l],
                "g21_class": lit_map[21][l],
                "g39_class": lit_map[39][l],
                "g39_trace": literal_table[l]["g39"]["trace"],
                "g39_order": literal_table[l]["g39"]["order"],
                "g39_cycle_type":
                    list(literal_table[l]["g39"]["cycle_type"]),
                "g39_fixed_lines":
                    literal_table[l]["g39"]["fixed_lines"],
                "g40_class": lit_map[40][l],
                "g40_trace": literal_table[l]["g40"]["trace"],
                "g40_order": literal_table[l]["g40"]["order"],
                "g40_cycle_type":
                    list(literal_table[l]["g40"]["cycle_type"]),
                "g40_fixed_lines":
                    literal_table[l]["g40"]["fixed_lines"],
            } for l in labels},
    }

    # =================================================== tower_summary
    check("tower_q_values_40_rows_all_powers_2_to_2pow40",
          tower["q_values"] == QS and len(tower["rows"]) == 40
          and all(q == 2 ** (q.bit_length() - 1) for q in QS), None)

    partition_mismatch = []
    for q in QS:
        e = q.bit_length() - 1
        if q == 2:
            stored = blocks_from_lit(lit_map[1], iso)
        elif q == 4:
            stored = {e_["square_class"]: sorted(e_["reps"])
                      for e_ in f4_geo["partition_by_square_class"]}
        else:
            stored = {k: sorted(v) for k, v in
                      field_geo[q]["f%d_frobenius_classes" % q]
                      ["class_to_reps"].items()}
        if stored != parts_by_e[e]:
            partition_mismatch.append({"q": q, "e": e})
    check("all_40_stored_per_field_partitions_equal_literal_g_e",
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
    check("geo_bounds_include_new_fields_549755813888_and_1099511627776",
          geo_bounds.get(Q39) == (12, 30)
          and geo_bounds.get(Q40) == (5, 21),
          {Q39: geo_bounds.get(Q39), Q40: geo_bounds.get(Q40)})

    # rebuild every tower row independently
    expected_rows = []
    nfrob_list, n27_list, tvals_list = [], [], []
    n27_equiv_bad = []
    exact_iso_issues = []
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
            # cross-check available exact iso-class files
            if q == 2:
                if lo != NREPS:
                    exact_iso_issues.append({"q": 2, "exact": lo,
                                             "reps": NREPS})
            elif q == 4:
                if (lo != len(f4_iso["f4_isomorphism_classes"])
                        or lo != f4_iso.get("n_f4_isomorphism_classes")):
                    exact_iso_issues.append(
                        {"q": 4, "exact": lo,
                         "f4_iso": len(f4_iso["f4_isomorphism_classes"])})
            elif q == 8:
                if lo != len(f8_blocks):
                    exact_iso_issues.append({"q": 8, "exact": lo})
            elif q == 16:
                if lo != len(f16_blocks):
                    exact_iso_issues.append({"q": 16, "exact": lo})
            elif q == 32:
                if lo != len(f32_blocks):
                    exact_iso_issues.append({"q": 32, "exact": lo})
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
            "partition_sizes": {str(k): v for k, v in
                                sorted(sizes.items())},
        }
        expected_rows.append(row)
        nfrob_list.append(nf)
        n27_list.append(n27)
        tvals_list.append(tvals)

    check("exact_small_q_iso_counts_match_available_classifications",
          not exact_iso_issues, exact_iso_issues)
    row_mismatch = [i for i, (a, b) in enumerate(
        zip(expected_rows, tower["rows"])) if a != b]
    check("all_40_tower_rows_equal_independent_rebuild",
          not row_mismatch and len(tower["rows"]) == 40,
          [{"i": i, "q": expected_rows[i]["q"],
            "expected": expected_rows[i],
            "stored": tower["rows"][i]} for i in row_mismatch[:5]])
    check("tower_degrees_1_to_40_in_order",
          [r["degree"] for r in tower["rows"]] == list(range(1, 41)), None)
    check("tower_n27_C1_reps_equivalent_to_27_fixed_lines_all_40",
          not n27_equiv_bad, n27_equiv_bad)

    new39 = next(r for r in tower["rows"] if r["q"] == Q39)
    new40 = next(r for r in tower["rows"] if r["q"] == Q40)
    check("tower_new_row_549755813888_exact",
          new39 == expected_rows[QS.index(Q39)]
          and new39["degree"] == 39
          and new39["n_frobenius_classes"] == 12
          and new39["n_iso_classes_lower"] == 12
          and new39["n_iso_classes_upper"] == 30
          and new39["iso_classes_exact"] is False
          and new39["n_27_line_orbits"] == 2
          and new39["t_values"] == EXPECTED_T39
          and new39["min_points"] == EXPECTED_MIN_POINTS_39
          and new39["max_points"] == EXPECTED_MAX_POINTS_39
          and new39["invariants_complete"] is None
          and new39["aut"] is None
          and new39["partition_sizes"] == {"2": 6, "3": 2, "4": 3,
                                           "6": 1},
          new39)
    check("tower_new_row_1099511627776_exact",
          new40 == expected_rows[QS.index(Q40)]
          and new40["degree"] == 40
          and new40["n_frobenius_classes"] == 5
          and new40["n_iso_classes_lower"] == 5
          and new40["n_iso_classes_upper"] == 21
          and new40["iso_classes_exact"] is False
          and new40["n_27_line_orbits"] == 15
          and new40["t_values"] == EXPECTED_T40
          and new40["min_points"] == EXPECTED_MIN_POINTS_40
          and new40["max_points"] == EXPECTED_MAX_POINTS_40
          and new40["invariants_complete"] is None
          and new40["aut"] is None
          and new40["partition_sizes"] == {"2": 1, "4": 1, "6": 1,
                                           "9": 1, "15": 1},
          new40)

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
    check("tower_549755813888_joins_8_2097152_8589934592_group",
          [8, 2097152, 8589934592, Q39] in groups
          and [g for g in groups if Q39 in g]
          == [[8, 2097152, 8589934592, Q39]],
          [g for g in groups if Q39 in g])
    check("tower_1099511627776_not_member_of_any_nontrivial_group",
          [g for g in groups if Q40 in g] == [], 
          [g for g in groups if Q40 in g])
    check("tower_old_groups_unchanged_except_q39_joining_q8_group",
          [g for g in groups if Q39 not in g] == [
              [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
               2147483648, 137438953472],
              [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
              [16, 268435456],
              [32, 33554432, 34359738368],
              [256, 65536, 4294967296],
              [512, 134217728]], groups)
    pair_count = sum(1 for i in range(40) for j in range(i + 1, 40)
                     if bs[QS[i].bit_length() - 1]
                     == bs[QS[j].bit_length() - 1])
    check("tower_equal_partition_pair_count_matches_groups",
          pair_count == sum(len(g) * (len(g) - 1) // 2 for g in groups),
          pair_count)
    check("tower_q8_and_q39_and_q2097152_partitions_all_equal",
          parts_by_e[3] == parts_by_e[39] == parts_by_e[21]
          == parts_by_e[33], None)

    info["tower_summary"] = {
        "n_rows": len(expected_rows),
        "n_frobenius_classes": nfrob_list,
        "n_27_line_orbits": n27_list,
        "t_values": {str(QS[i]): tvals_list[i] for i in range(40)},
        "same_partition_groups": groups,
        "row_mismatches": row_mismatch,
        "geo_bounds": {str(k): list(v) for k, v in geo_bounds.items()},
        "new_rows": {str(Q39): new39, str(Q40): new40},
        "new_group_memberships": {
            str(Q39): [g for g in groups if Q39 in g],
            str(Q40): [g for g in groups if Q40 in g],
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
                  "per-field partition (all 40 fields)",
    }

    # ------------------------------------------------------ discrepancies
    discrepancies = [
        {
            "severity": "documentation",
            "where": "f549755813888_f1099511627776_census.py:15 "
                     "(docstring) and the Round-40 claim summary",
            "claim": "F1099511627776 = F_{2^40} contains F4, F16, F32, "
                     "F256, F1024, F65536, F1048576.",
            "fact": "F65536 = F_{2^16}, and 16 does not divide 40, so "
                    "F65536 is NOT a subfield of F_{2^40}.  The proper "
                    "subfields among the tower fields are exactly F2, F4, "
                    "F16, F32, F256, F1024, F1048576 (exponents "
                    "1,2,4,5,8,10,20 dividing 40).  F8192 = F_{2^13} is "
                    "also not a subfield of F_{2^40}.",
            "impact": "None on stored JSONs or computations: the actual "
                      "closure uses only F16, F32, F1024, F1048576 "
                      "(4,5,10,20 | 40), all genuine subfields.  Only the "
                      "docstring/list needs the F65536 entry removed.",
        },
    ]

    # ------------------------------------------------------ concerns
    concerns = [
        "F549755813888 partition = F2097152 partition is a class-map "
        "coincidence, not subfield persistence: 21 does not divide 39 "
        "(F2097152 is not a subfield of F_{2^39}).  Literal g^39, g^21, "
        "g^3 and g^33 give the same block partition of the 36 F2 reps; "
        "the labelled map is also the same on the 18 present classes.  "
        "Verified literally on all 25 classes, not inferred.",
        "F549755813888 bounds 12 <= N <= 30: lower is the literal Frob "
        "count; upper uses the prior-round F8 exact isomorphism count 30 "
        "(F8 = F_{2^3} is a subfield since 3 | 39).  This verifier "
        "confirms the 30 stored F8 classes partition the 36 reps and lie "
        "inside F549755813888 Frobenius classes (hence inside its iso "
        "classes), so 30 is a valid upper bound, but it does not re-derive "
        "the F8 isomorphisms from the cubic forms and the bound is not "
        "claimed tight: actual N can be anywhere in [12, 30].  F8192 is "
        "also a subfield (13 | 39); its iso classification is not computed "
        "and gives no tighter bound here.",
        "F1099511627776 upper bound 21 relies on prior-round stored "
        "isomorphism data (F16 exact 22 classes, F32 exact 35, F1024 "
        "closure 24, F1048576 closure 21; not re-derived from forms "
        "here).  This verifier checks those block systems partition the 36 "
        "reps, their closure sources are genuine subfields (4,5,10,20 | 40; "
        "F1024 closure from F4,F32; F1048576 closure from F1024,F16), "
        "recomputes the union closure (21 components, equal to the "
        "F1048576 closure components), and checks every component lies in "
        "one F1099511627776 Frobenius class and every Frobenius class is "
        "a union of components.  Hence 21 is a valid upper bound; equality "
        "is not claimed and actual N is in [5, 21].",
        "F549755813888 upper bound 30 and F1099511627776 upper bound 21 "
        "both include several prior-round isomorphism classifications; "
        "the lower bounds (12 and 5) are the only bounds re-derived here "
        "from first principles (literal W(E6) Frobenius action).  The "
        "point counts for q = 2^39, 2^40 use #X(F_q) = q^2 + 1 + q*t with "
        "the trace of g^39/g^40; direct point evaluation was done only "
        "for q = 2, 4, 8 (the standard cohomological formula is assumed, "
        "as in prior rounds).",
        "Semantics note (pre-existing tower convention, not a new error): "
        "tower_summary 'n_frobenius_classes' is the number of distinct "
        "classes of the twisted Frobenius c -> class(g^e c) over the 36 "
        "F2 reps, not the number of Frobenius orbits on those reps.  "
        "Thus q=2 gives 18 (W(E6) classes, not 36 singletons), q=8 gives "
        "12 while the exact F8 iso count is 30, etc.; the same_partition "
        "groups are partitions of these class fibers.  The q=2 group "
        "member [2, ...] should be read in that convention.",
    ]

    elapsed = time.time() - t0
    agreement = not failures
    out = {
        "verifier": os.path.basename(__file__),
        "subject": "Round-40 independent verification: F549755813888 and "
                   "F1099511627776 base changes (K2989), 40-field "
                   "tower_summary (K2977)",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "checks": checks,
        "failures": failures,
        "discrepancies": discrepancies,
        "concerns": concerns,
        "elapsed_seconds": round(elapsed, 3),
        "info": info,
    }
    out_path = os.path.join(
        OUT, "verify_f549755813888_f1099511627776_geometry.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("agreement:", agreement, "checks:", len(checks),
          "passed:", sum(1 for v in checks.values() if v),
          "elapsed:", round(elapsed, 2))
    if failures:
        for f in failures[:12]:
            print("FAIL:", f["check"], f["detail"][:500])
    print("F549755813888 sizes:", info["f549755813888"]
          ["frobenius_class_sizes"])
    print("F549755813888 orbits:", info["f549755813888"]
          ["orbits_with_27_lines"])
    print("F1099511627776 sizes:", info["f1099511627776"]
          ["frobenius_class_sizes"])
    print("F1099511627776 orbits:", info["f1099511627776"]
          ["orbits_with_27_lines"])
    print("tower groups:", info["tower_summary"]["same_partition_groups"])
    print("discrepancies:", [d["fact"] for d in discrepancies])
    print("timings:", {"total": round(elapsed, 2)})
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
