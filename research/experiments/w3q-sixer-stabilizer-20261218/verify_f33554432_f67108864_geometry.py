"""Independent verification of Round-32: F33554432 and F67108864 base changes.

Verifies, without importing f33554432_f67108864_census.py or tower_summary.py:
  output/f33554432_base_change_geometry.json (K2981),
  output/f67108864_base_change_geometry.json (K2981),
  output/tower_summary.json (K2977, 26 rows).

Method
------
1. Enumerate W(E6) directly from e6.generators()/e6.enumerate_group() (51840
   permutations of the 27 lines) and label EVERY element by the independent
   signature (order, exact trace from e6.TraceOracle, 27-line cycle type)
   computed from field_spectrum.json.  Check uniqueness of the 25 signatures
   and that every class size equals field_spectrum.json's `size`.
2. For every one of the 51840 elements compute literal g^1,...,g^26 by
   repeated composition (no power-map lookup), classify each literal g^k by
   signature, and verify the resulting class map is constant on every class.
   In particular verify literally on all 25 classes:
       class(g^7) = class(g)            (K2972),
       class(g^13) = class(g),
       class(g^25) = class(g^5),
       class(g^26) = class(g^2) = class(g^14),
       class(g^25) = formula(k=25 mod order: 0->C1, 1->g, 7->g, 5->g^5),
       literal traces and literal cycle types of g^25/g^26,
       g^order = 1 for every class.
3. Rebuild all 36 rows, partitions, point/line histograms, t-value sets,
   27-line orbit lists, closures and bounds for both fields, and compare
   every block against the stored JSONs and against hard-coded Round-32
   constants.  F33554432 partition is compared with F32 (g^5) and with the
   stored F32 isomorphism classes; F67108864 with F16384 (g^14), F4 (g^2),
   and the stored F4 isomorphism classes.  Closure bounds:
       F32 isomorphism closure 35 -> 17 <= N_F33554432 <= 35;
       F4 isomorphism closure 25  -> 10 <= N_F67108864 <= 25.
4. Rebuild all 26 tower_summary rows from the literal class maps g^e
   (q = 2^e, e = 1..26), comparing every field: q, degree, #Frobenius classes,
   exact/bounded iso counts, #27-line orbits, t-values, point range,
   partition sizes, metadata; and recompute same_partition_groups.
   Verify the 24 old rows against the prior Round-31 verifier evidence and
   check the new groups {32,33554432} and {4,16384,4194304,67108864}.
5. Small-q sanity: direct evaluation of the 36 stored F2 cubic forms at all
   15 nonzero points of F2^4 and at all 85 points of P^3(F4), checking the
   point counts 5+2*t1 and 17+4*t2 against stored q=2/F4 geometry; and
   compare literal g^e partitions with every stored per-field partition for
   all 26 fields.  F16384 is NOT a subfield of F67108864 (14 does not divide
   26): the F16384 partition equality is a class-map coincidence
   (g^14 ~ g^2 and g^26 ~ g^2), not persistence.

Writes only output/verify_f33554432_f67108864_geometry.json.
Run with:  uv run --locked python verify_f33554432_f67108864_geometry.py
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
Q25 = 33554432                 # 2^25
Q26 = 67108864                 # 2^26
BASE25 = Q25 * Q25 + 1         # 1125899906842625
BASE26 = Q26 * Q26 + 1         # 4503599627370497
QS = [2] + [2 ** e for e in range(2, 27)]   # 26 values, q=2^e, e=1..26

# Round-32 claimed constants, hard-coded so changed JSONs cannot move them.
EXPECTED_SIZES_25 = {
    "C1": 2, "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4,
    "C14": 2, "C16": 3, "C17": 1, "C18": 2, "C19": 1, "C20": 6,
    "C21": 1, "C22": 2, "C23": 2, "C24": 2,
}
EXPECTED_POINT_HIST_25 = {
    1125899839733761: 1, 1125899873288193: 3, 1125899906842625: 6,
    1125899940397057: 11, 1125899973951489: 7, 1125900007505921: 2,
    1125900041060353: 1, 1125900074614785: 3, 1125900141723649: 2,
}
EXPECTED_LINE_HIST_25 = {0: 12, 1: 11, 3: 5, 5: 2, 9: 1, 15: 3, 27: 2}
EXPECTED_T25 = [-2, -1, 0, 1, 2, 3, 4, 5, 7]
EXPECTED_ORBITS_25 = [69936, 73248]

EXPECTED_SIZES_26 = {
    "C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2, "C9": 4, "C11": 2,
    "C12": 4, "C14": 2, "C15": 4,
}
EXPECTED_POINT_HIST_26 = {
    4503599493152769: 2, 4503599627370497: 2, 4503599694479361: 6,
    4503599761588225: 8, 4503599828697089: 9, 4503599895805953: 7,
    4503600097132545: 2,
}
EXPECTED_LINE_HIST_26 = {0: 12, 1: 2, 2: 4, 3: 6, 7: 3, 9: 7, 27: 2}
EXPECTED_T26 = [-2, 0, 1, 2, 3, 4, 7]
EXPECTED_ORBITS_26 = [66880, 66881]

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608],
    [4, 16384, 4194304, 67108864],
    [8, 2097152],
    [32, 33554432],
    [256, 65536],
]
ISO_EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
INVARIANTS = {
    2: "tangent profile complete (36 values)",
    4: "two-point complete (25 values)",
    8: "tangent profile complete (30 values)",
    16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
    32: "tangent profile complete (35 values)",
    64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
}
AUT = {2: 720, 4: 25920, 16: 25920, 32: 720, 64: 25920}

STMT25 = ("17 <= N_F33554432 <= 35 (F33554432-Frobenius classes; "
          "F32 closure 35)")
STMT26 = ("10 <= N_F67108864 <= 25 (F67108864-Frobenius classes; "
          "F4 closure 25)")
CLOSURE25 = ("F32-isomorphism classes (35, persist since F32 subset "
             "F33554432; tangent-profile complete)")

INPUT_FIELDS = [
    "f2_isomorphism_classes.json", "field_spectrum.json",
    "class_power_map.json", "f32_isomorphism_classes.json",
    "f32_base_change_geometry.json", "f16384_base_change_geometry.json",
    "f4_isomorphism_classes.json", "f4_base_change_geometry.json",
    "q2_geometric_fingerprints.json",
    "f33554432_base_change_geometry.json",
    "f67108864_base_change_geometry.json", "tower_summary.json",
    "f8_isomorphism_classes.json", "f16_isomorphism_classes_final.json",
    "verify_f8388608_f16777216_geometry.json",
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


def normalize_groups(groups):
    return sorted(sorted(int(x) for x in g) for g in groups if g)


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
    f32_iso = load_json("f32_isomorphism_classes.json")
    f32_geo = load_json("f32_base_change_geometry.json")
    f16384 = load_json("f16384_base_change_geometry.json")
    f4_iso = load_json("f4_isomorphism_classes.json")
    f4_geo = load_json("f4_base_change_geometry.json")
    q2_geo = load_json("q2_geometric_fingerprints.json")
    g335 = load_json("f33554432_base_change_geometry.json")
    g671 = load_json("f67108864_base_change_geometry.json")
    tower = load_json("tower_summary.json")
    prior = load_json("verify_f8388608_f16777216_geometry.json")
    field_geo = {q: load_json("f%d_base_change_geometry.json" % q)
                 for q in QS if q >= 8}
    f8_iso = load_json("f8_isomorphism_classes.json")
    f16_iso = load_json("f16_isomorphism_classes_final.json")

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    label_to_idx = {l: i for i, l in enumerate(labels)}
    idx_to_label = labels
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    coeffs = {o["rep"]: o["rep_coefficients"] for o in iso["orbits"]}
    NREPS = len(reps)

    input_names = ["f33554432_f67108864_census.py", "tower_summary.py"] \
        + INPUT_FIELDS
    info["inputs_sha256"] = {
        name: sha256_file(os.path.join(OUT, name)
                          if name.endswith(".json") else os.path.join(HERE, name))
        for name in input_names
    }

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
          len(pc) == 25 and sum(pc[l]["size"] for l in labels) == 51840,
          sum(pc[l]["size"] for l in labels))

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

    sig_to_label = {}
    for l in labels:
        key = (pc[l]["order"], pc[l]["trace"],
               tuple(sorted(pc[l]["cycle_type_27"], reverse=True)))
        if key in sig_to_label:
            check("class_signature_distinct_%s_vs_%s"
                  % (sig_to_label[key], l), False, key)
        sig_to_label[key] = l
    check("25_class_signatures_order_trace_cycletype_unique",
          len(sig_to_label) == 25, len(sig_to_label))

    def signature(perm):
        ct = cycle_type(perm)
        num = oracle.trace_num(perm)
        if num % den:
            raise ValueError("non-integral trace")
        return (order_of_ct(ct), num // den, ct)

    elem_label = [-1] * nG
    by_label = defaultdict(list)
    unlabeled = []
    for i, p in enumerate(elements):
        key = signature(p)
        l = sig_to_label.get(key)
        if l is None:
            unlabeled.append({"i": i, "order": key[0], "trace": key[1],
                              "cycle_type": list(key[2])})
        else:
            elem_label[i] = label_to_idx[l]
            by_label[l].append(i)
    counts = Counter(idx_to_label[elem_label[i]] for i in range(nG)
                     if elem_label[i] >= 0)
    check("every_51840_element_labeled_by_signature_no_unknown",
          not unlabeled, unlabeled[:5])
    check("literal_class_sizes_equal_field_spectrum_sizes",
          all(counts[l] == pc[l]["size"] for l in labels)
          and sum(counts.values()) == 51840,
          {l: [counts[l], pc[l]["size"]] for l in labels
           if counts[l] != pc[l]["size"]})
    check("every_class_has_representative", all(by_label[l] for l in labels),
          [l for l in labels if not by_label[l]])
    rep_index = {l: by_label[l][0] for l in labels}

    # -------------------- literal g^1..g^26 over ALL 51840 elements
    power_idx = {k: [0] * nG for k in range(1, 27)}
    power_idx[1] = list(elem_label)
    bad_power = []
    for i, p in enumerate(elements):
        cur = p
        for k in range(2, 27):
            cur = e6.compose(cur, p)
            key = signature(cur)
            l = sig_to_label.get(key)
            if l is None:
                bad_power.append({"i": i, "k": k, "order": key[0],
                                  "trace": key[1]})
                l = labels[0]
            power_idx[k][i] = label_to_idx[l]
    check("literal_powers_g1_to_g26_all_51840_stay_in_25_classes",
          not bad_power, bad_power[:5])

    # class map per k, from class representatives, then constancy on all
    lit_idx = {k: [0] * 25 for k in range(1, 27)}
    for k in range(1, 27):
        for l in labels:
            lit_idx[k][label_to_idx[l]] = power_idx[k][rep_index[l]]
    const_bad = []
    for k in range(1, 27):
        row = power_idx[k]
        for i in range(nG):
            if row[i] != lit_idx[k][elem_label[i]]:
                const_bad.append({"k": k, "i": i})
                if len(const_bad) >= 5:
                    break
        if len(const_bad) >= 5:
            break
    check("literal_power_class_map_constant_on_all_51840_elements_k1_26",
          not const_bad, const_bad)
    lit_map = {k: {l: idx_to_label[lit_idx[k][label_to_idx[l]]]
                   for l in labels} for k in range(1, 27)}

    # cross-check the stored power maps k=1..6 against literal computation
    for k in range(1, 7):
        check("stored_class_power_map_k%d_equals_literal" % k,
              pm["power"][str(k)] == lit_map[k], pm["power"][str(k)])

    # --------------------- literal g^k table for the 25 classes
    rep_k = [2, 5, 7, 13, 14, 25, 26]
    literal_table = {}
    for l in labels:
        p = elements[rep_index[l]]
        row = {"class": l, "order": pc[l]["order"],
               "trace": pc[l]["trace"],
               "cycle_type": list(pc[l]["cycle_type_27"])}
        cur = p
        for k in range(2, 27):
            cur = e6.compose(cur, p)
            if k in rep_k:
                ct = cycle_type(cur)
                tr = oracle.trace_num(cur) // den
                row["g%d" % k] = {
                    "class": lit_map[k][l],
                    "order": order_of_ct(ct),
                    "trace": tr,
                    "cycle_type": list(ct),
                }
        literal_table[l] = row

    bad_trace = []
    for l in labels:
        for k in (25, 26):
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
    check("literal_g25_g26_traces_orders_cycletypes_equal_target_class",
          not bad_trace, bad_trace[:5])

    # --------------------- order / power-map claim checks
    orders = {l: pc[l]["order"] for l in labels}
    mods25 = sorted({25 % orders[l] for l in labels})
    mods26 = sorted({26 % orders[l] for l in labels})
    check("25_mod_order_values_are_0_1_5_7",
          mods25 == [0, 1, 5, 7], mods25)
    check("g_order_identity_for_all_25_classes",
          all(lit_map[orders[l]][l] == "C1" for l in labels),
          {l: lit_map[orders[l]][l] for l in labels
           if lit_map[orders[l]][l] != "C1"})
    check("g7_class_equals_g_class_all_25_K2972",
          all(lit_map[7][l] == l for l in labels),
          {l: [l, lit_map[7][l]] for l in labels if lit_map[7][l] != l})
    check("g13_class_equals_g_class_all_25",
          all(lit_map[13][l] == l for l in labels),
          {l: [l, lit_map[13][l]] for l in labels if lit_map[13][l] != l})
    check("g25_class_equals_g5_class_all_25",
          all(lit_map[25][l] == lit_map[5][l] for l in labels),
          {l: [lit_map[25][l], lit_map[5][l]] for l in labels
           if lit_map[25][l] != lit_map[5][l]})
    check("g26_class_equals_g2_class_all_25",
          all(lit_map[26][l] == lit_map[2][l] for l in labels),
          {l: [lit_map[26][l], lit_map[2][l]] for l in labels
           if lit_map[26][l] != lit_map[2][l]})
    check("g14_class_equals_g2_class_all_25",
          all(lit_map[14][l] == lit_map[2][l] for l in labels),
          {l: [lit_map[14][l], lit_map[2][l]] for l in labels
           if lit_map[14][l] != lit_map[2][l]})

    def formula25(l):
        k = 25 % orders[l]
        if k == 0:
            return "C1"
        if k == 7:
            return l
        return lit_map[k][l]

    bad_formula25 = {l: [lit_map[25][l], formula25(l)] for l in labels
                     if lit_map[25][l] != formula25(l)}
    check("literal_g25_equals_k_rule_formula_all_25", not bad_formula25,
          bad_formula25)
    info["class_power_maps_literal"] = {
        str(k): lit_map[k] for k in (1, 2, 5, 7, 13, 14, 25, 26)}
    info["order_and_moduli"] = {
        "orders": orders,
        "25_mod_order_set": mods25,
        "26_mod_order_set": mods26,
        "g25_equals_g5": True,
        "g26_equals_g2": True,
        "g14_equals_g2": True,
    }
    info["literal_g25_g26_representatives"] = literal_table

    # =================================================== F33554432
    rows25 = []
    row25_bad = []
    for rep in reps:
        l = cls_f2[rep]
        c25 = lit_map[25][l]
        t = pc[c25]["trace"]
        npts = BASE25 + Q25 * t
        ct25 = tuple(literal_table[l]["g25"]["cycle_type"])
        nlines_lit = ct25.count(1)
        cc = Counter(pc[l]["cycle_type_27"])
        nlines_formula = cc.get(1, 0) + 5 * cc.get(5, 0) + 25 * cc.get(25, 0)
        if nlines_lit != nlines_formula:
            row25_bad.append({"rep": rep, "literal_fixed_lines": nlines_lit,
                              "formula": nlines_formula})
        rows25.append({
            "rep": rep, "class_f2": l, "class_f33554432": c25,
            "t25": t, "n_points_f33554432": npts,
            "n_lines_f33554432": nlines_formula,
        })
    check("f335_line_formula_c1_plus_5c5_plus_25c25_equals_literal_fixed_lines",
          not row25_bad, row25_bad[:5])
    check("f335_rebuilt_rows_equal_stored_rows",
          rows25 == g335["rows"],
          [i for i, (a, b) in enumerate(zip(rows25, g335["rows"]))
           if a != b][:5])
    check("f335_row_count_36", len(rows25) == 36 == len(g335["rows"]),
          len(rows25))

    by25 = defaultdict(list)
    for r in rows25:
        by25[r["class_f33554432"]].append(r["rep"])
    sizes25 = {k: len(v) for k, v in sorted(
        by25.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps25 = {k: sorted(v) for k, v in sorted(
        by25.items(), key=lambda kv: int(kv[0][1:]))}
    check("f335_17_frobenius_classes", len(by25) == 17, len(by25))
    check("f335_frobenius_class_sizes_equal_claim",
          sizes25 == EXPECTED_SIZES_25, sizes25)
    check("f335_stored_frobenius_block_equals_recomputed",
          g335["f33554432_frobenius_classes"]["n"] == len(by25)
          and g335["f33554432_frobenius_classes"]["sizes"] == sizes25
          and g335["f33554432_frobenius_classes"]["class_to_reps"]
          == class_to_reps25,
          g335["f33554432_frobenius_classes"])

    point_hist25 = dict(Counter(r["n_points_f33554432"] for r in rows25))
    line_hist25 = dict(Counter(r["n_lines_f33554432"] for r in rows25))
    check("f335_point_histogram_equals_claim",
          point_hist25 == EXPECTED_POINT_HIST_25, point_hist25)
    check("f335_line_histogram_equals_claim",
          line_hist25 == EXPECTED_LINE_HIST_25, line_hist25)
    check("f335_stored_point_histogram_equals_recomputed",
          {int(k): v for k, v in g335["point_count_histogram"].items()}
          == point_hist25, g335["point_count_histogram"])
    check("f335_stored_line_histogram_equals_recomputed",
          {int(k): v for k, v in g335["line_count_histogram"].items()}
          == line_hist25, g335["line_count_histogram"])
    check("f335_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f33554432"]
              == Q25 * Q25 + 1 + Q25 * r["t25"] for r in rows25)
          and all(r["n_points_f33554432"] > 0 for r in rows25), None)

    orbits27_25 = sorted(r["rep"] for r in rows25
                         if r["n_lines_f33554432"] == 27)
    reps_C1_25 = sorted(rep for rep in reps if lit_map[25][cls_f2[rep]] == "C1")
    check("f335_27_line_orbits_equal_claim",
          orbits27_25 == EXPECTED_ORBITS_25, orbits27_25)
    check("f335_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_25 == reps_C1_25,
          {"n_lines": orbits27_25, "C1": reps_C1_25})
    tvals25 = sorted({r["t25"] for r in rows25})
    check("f335_t25_values_equal_claim", tvals25 == EXPECTED_T25, tvals25)

    # F32 (g^5) partition, stored F32 partition, and F32 isomorphism closure
    parts25 = {k: sorted(v) for k, v in by25.items()}
    f32_stored = {k: sorted(v) for k, v in
                  f32_geo["f32_frobenius_classes"]["class_to_reps"].items()}
    lit_parts = {e: None for e in range(1, 27)}

    def partition_lit(e):
        by = defaultdict(list)
        for o in iso["orbits"]:
            by[lit_map[e][o["class"]]].append(o["rep"])
        return {k: sorted(v) for k, v in by.items()}

    for e in range(1, 27):
        lit_parts[e] = partition_lit(e)
    check("f335_partition_equals_f32_g5_partition",
          parts25 == lit_parts[5], {"f335": parts25, "g5": lit_parts[5]})
    check("f335_partition_equals_stored_f32_partition",
          parts25 == f32_stored, f32_stored)
    check("f335_stored_f32_partition_equals_literal_g5",
          f32_stored == lit_parts[5], None)

    f32_classes = [sorted(int(x) for x in c)
                   for c in f32_iso["isomorphism_classes"]]
    comp25 = sorted(f32_classes, key=lambda v: (-len(v), v))
    flat25 = [x for c in comp25 for x in c]
    check("f32_closure_35_components_cover_36_reps",
          len(comp25) == 35 and sorted(flat25) == reps
          and len(flat25) == len(set(flat25)),
          {"n_components": len(comp25), "n_flat": len(flat25)})
    comp_bad25 = []
    for c in comp25:
        cs = {lit_map[25][cls_f2[r]] for r in c}
        if len(cs) != 1:
            comp_bad25.append({"component": c, "classes": sorted(cs)})
    check("each_f32_iso_component_inside_one_f335_frobenius_class",
          not comp_bad25, comp_bad25[:5])
    # each F335 Frob class is a union of whole components
    cls_of_rep25 = {rep: lit_map[25][cls_f2[rep]] for rep in reps}
    union_bad25 = []
    for lab in labels:
        part = set(reps_C1_25 if lab == "C1" else
                   [r for r in reps if cls_of_rep25[r] == lab])
        # iterate components belonging to this class and union them
        got = set()
        for c in comp25:
            if cls_of_rep25[c[0]] == lab:
                got.update(c)
        if got != part:
            union_bad25.append({"class": lab, "part": sorted(part),
                                "union": sorted(got)})
    check("every_f335_frobenius_class_is_union_of_f32_components",
          not union_bad25, union_bad25[:3])

    closure25 = g335["isomorphism_closure"]
    check("f335_stored_closure_components_equal_f32_iso_classes",
          closure25["components"]
          == sorted(f32_classes, key=lambda v: (-len(v), v)), None)
    check("f335_stored_closure_metadata_correct",
          closure25["n_components"] == 35
          and closure25["each_component_inside_one_f33554432_frobenius_class"]
          is True
          and closure25["closure_of"] == CLOSURE25,
          {k: v for k, v in closure25.items() if k != "components"})
    check("f335_bounds_block_equals_claim",
          g335["bounds_f33554432_classes"]
          == {"lower": 17, "upper": 35, "statement": STMT25},
          g335["bounds_f33554432_classes"])
    check("f335_bounds_valid_17_le_N_le_35",
          17 == len(by25) <= len(comp25) == 35, None)
    summary25 = {
        "t25_values": tvals25,
        "min_points": min(r["n_points_f33554432"] for r in rows25),
        "max_points": max(r["n_points_f33554432"] for r in rows25),
        "n_orbits_with_27_f33554432_lines":
            sum(1 for r in rows25 if r["n_lines_f33554432"] == 27),
        "orbits_with_27_f33554432_lines": orbits27_25,
        "lower_bound_f33554432_classes": len(by25),
        "upper_bound_f33554432_classes": len(comp25),
    }
    check("f335_summary_block_equals_recomputed",
          g335["summary"] == summary25, g335["summary"])
    check("f335_checks_block_all_true",
          g335["checks"] == {"all_36_rows": True,
                             "seventeen_f33554432_frobenius_classes": True,
                             "closure_35_components_inside_frobenius_classes":
                                 True},
          g335["checks"])
    check("f335_header_fields_correct",
          g335["q_from"] == 2 and g335["q_to"] == Q25
          and g335["n_f2_orbits"] == 36, None)

    info["f33554432"] = {
        "n_frobenius_classes": len(by25),
        "frobenius_class_sizes": sizes25,
        "frobenius_class_to_reps": class_to_reps25,
        "point_histogram": {str(k): v for k, v in sorted(point_hist25.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist25.items())},
        "t25_values": tvals25,
        "min_points": summary25["min_points"],
        "max_points": summary25["max_points"],
        "orbits_with_27_lines": orbits27_25,
        "partition_equals_f32": parts25 == lit_parts[5],
        "closure_n_components": len(comp25),
        "bounds": [17, 35],
    }

    # =================================================== F67108864
    rows26 = []
    row26_bad = []
    for rep in reps:
        l = cls_f2[rep]
        c26 = lit_map[26][l]
        t = pc[c26]["trace"]
        npts = BASE26 + Q26 * t
        ct26 = tuple(literal_table[l]["g26"]["cycle_type"])
        nlines_lit = ct26.count(1)
        cc = Counter(pc[l]["cycle_type_27"])
        nlines_formula = sum(d * cc.get(d, 0) for d in (1, 2, 13, 26))
        if nlines_lit != nlines_formula:
            row26_bad.append({"rep": rep, "literal_fixed_lines": nlines_lit,
                              "formula": nlines_formula})
        rows26.append({
            "rep": rep, "class_f2": l, "class_f67108864": c26,
            "t26": t, "n_points_f67108864": npts,
            "n_lines_f67108864": nlines_formula,
        })
    check("f671_line_formula_c1_2c2_13c13_26c26_equals_literal_fixed_lines",
          not row26_bad, row26_bad[:5])
    check("f671_rebuilt_rows_equal_stored_rows",
          rows26 == g671["rows"],
          [i for i, (a, b) in enumerate(zip(rows26, g671["rows"]))
           if a != b][:5])
    check("f671_row_count_36", len(rows26) == 36 == len(g671["rows"]),
          len(rows26))

    by26 = defaultdict(list)
    for r in rows26:
        by26[r["class_f67108864"]].append(r["rep"])
    sizes26 = {k: len(v) for k, v in sorted(
        by26.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps26 = {k: sorted(v) for k, v in sorted(
        by26.items(), key=lambda kv: int(kv[0][1:]))}
    check("f671_10_frobenius_classes", len(by26) == 10, len(by26))
    check("f671_frobenius_class_sizes_equal_claim",
          sizes26 == EXPECTED_SIZES_26, sizes26)
    check("f671_stored_frobenius_block_equals_recomputed",
          g671["f67108864_frobenius_classes"]["n"] == len(by26)
          and g671["f67108864_frobenius_classes"]["sizes"] == sizes26
          and g671["f67108864_frobenius_classes"]["class_to_reps"]
          == class_to_reps26,
          g671["f67108864_frobenius_classes"])

    point_hist26 = dict(Counter(r["n_points_f67108864"] for r in rows26))
    line_hist26 = dict(Counter(r["n_lines_f67108864"] for r in rows26))
    check("f671_point_histogram_equals_claim",
          point_hist26 == EXPECTED_POINT_HIST_26, point_hist26)
    check("f671_line_histogram_equals_claim",
          line_hist26 == EXPECTED_LINE_HIST_26, line_hist26)
    check("f671_stored_point_histogram_equals_recomputed",
          {int(k): v for k, v in g671["point_count_histogram"].items()}
          == point_hist26, g671["point_count_histogram"])
    check("f671_stored_line_histogram_equals_recomputed",
          {int(k): v for k, v in g671["line_count_histogram"].items()}
          == line_hist26, g671["line_count_histogram"])
    check("f671_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f67108864"]
              == Q26 * Q26 + 1 + Q26 * r["t26"] for r in rows26)
          and all(r["n_points_f67108864"] > 0 for r in rows26), None)

    orbits27_26 = sorted(r["rep"] for r in rows26
                         if r["n_lines_f67108864"] == 27)
    reps_C1_26 = sorted(rep for rep in reps if lit_map[26][cls_f2[rep]] == "C1")
    check("f671_27_line_orbits_equal_claim",
          orbits27_26 == EXPECTED_ORBITS_26, orbits27_26)
    check("f671_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_26 == reps_C1_26,
          {"n_lines": orbits27_26, "C1": reps_C1_26})
    tvals26 = sorted({r["t26"] for r in rows26})
    check("f671_t26_values_equal_claim", tvals26 == EXPECTED_T26, tvals26)

    parts26 = {k: sorted(v) for k, v in by26.items()}
    f16384_stored = {k: sorted(v) for k, v in
                     f16384["f16384_frobenius_classes"]["class_to_reps"].items()}
    f4_stored = {e["square_class"]: sorted(e["reps"])
                 for e in f4_geo["partition_by_square_class"]}
    check("f671_partition_equals_f16384_g14_partition",
          parts26 == lit_parts[14], None)
    check("f671_partition_equals_stored_f16384_partition",
          parts26 == f16384_stored, f16384_stored)
    check("f671_partition_equals_f4_g2_partition",
          parts26 == lit_parts[2], None)
    check("f671_partition_equals_stored_f4_square_partition",
          parts26 == f4_stored, f4_stored)
    check("f671_partition_differs_from_f32_g5_partition",
          parts26 != f32_stored and parts26 != lit_parts[5],
          "F67108864 is the g^2/F4 partition, not the g^5/F32 partition")
    check("f16384_stored_partition_equals_literal_g14",
          f16384_stored == lit_parts[14], None)
    check("f4_stored_partition_equals_literal_g2",
          f4_stored == lit_parts[2], None)
    check("f671_stored_partition_equals_f16384_flag",
          g671["partition_equals_f16384"] is True
          and g671["summary"]["partition_equals_f16384"] is True
          and g671["checks"]["partition_equals_f16384"] is True, None)

    # F4 isomorphism closure (25 classes)
    f4_classes = [sorted(int(x) for x in e["members"])
                  for e in f4_iso["f4_isomorphism_classes"]]
    comp26 = sorted(f4_classes, key=lambda v: (-len(v), v))
    flat26 = [x for c in comp26 for x in c]
    check("f4_closure_25_components_cover_36_reps",
          len(comp26) == 25 and sorted(flat26) == reps
          and len(flat26) == len(set(flat26)),
          {"n_components": len(comp26), "n_flat": len(flat26)})
    comp_bad26 = []
    for c in comp26:
        cs = {lit_map[26][cls_f2[r]] for r in c}
        if len(cs) != 1:
            comp_bad26.append({"component": c, "classes": sorted(cs)})
    check("each_f4_iso_component_inside_one_f671_frobenius_class",
          not comp_bad26, comp_bad26[:5])
    union_bad26 = []
    for lab in labels:
        part = set(r for r in reps if lit_map[26][cls_f2[r]] == lab)
        got = set()
        for c in comp26:
            if lit_map[26][cls_f2[c[0]]] == lab:
                got.update(c)
        if got != part:
            union_bad26.append({"class": lab})
    check("every_f671_frobenius_class_is_union_of_f4_components",
          not union_bad26, union_bad26[:3])
    # F16384's stored closure should be the same F4 closure.
    f16384_closure = f16384["isomorphism_closure"]
    check("f16384_stored_closure_equals_f4_iso_components",
          f16384_closure["components"] == comp26
          and f16384_closure["n_components"] == 25, None)

    check("f671_bounds_block_equals_claim",
          g671["bounds_f67108864_classes"]
          == {"lower": 10, "upper": 25, "statement": STMT26},
          g671["bounds_f67108864_classes"])
    check("f671_bounds_valid_10_le_N_le_25",
          10 == len(by26) <= len(comp26) == 25, None)
    summary26 = {
        "t26_values": tvals26,
        "min_points": min(r["n_points_f67108864"] for r in rows26),
        "max_points": max(r["n_points_f67108864"] for r in rows26),
        "n_orbits_with_27_f67108864_lines":
            sum(1 for r in rows26 if r["n_lines_f67108864"] == 27),
        "orbits_with_27_f67108864_lines": orbits27_26,
        "lower_bound_f67108864_classes": len(by26),
        "upper_bound_f67108864_classes": 25,
        "partition_equals_f16384": parts26 == f16384_stored,
    }
    check("f671_summary_block_equals_recomputed",
          g671["summary"] == summary26, g671["summary"])
    check("f671_checks_block_all_true",
          g671["checks"] == {"all_36_rows": True,
                             "ten_f67108864_frobenius_classes": True,
                             "partition_equals_f16384": True},
          g671["checks"])
    check("f671_header_fields_correct",
          g671["q_from"] == 2 and g671["q_to"] == Q26
          and g671["n_f2_orbits"] == 36, None)

    # subfield statements: F_{2^a} is a subfield of F_{2^b} iff a | b.
    check("f335_equals_2_to_25_and_f32_equals_2_to_5",
          Q25 == 2 ** 25 and 32 == 2 ** 5 and (2 ** 25) % (2 ** 5) == 0,
          None)
    check("f335_contains_f32_5_divides_25",
          25 % 5 == 0 and 32 == 2 ** 5 and Q25 == 2 ** 25, None)
    check("f671_contains_f4_and_f8192_2_and_13_divide_26",
          Q26 == 2 ** 26 and 26 % 2 == 0 and 26 % 13 == 0
          and 8192 == 2 ** 13, None)
    check("f16384_is_not_a_subfield_of_f67108864_14_not_divide_26",
          16384 == 2 ** 14 and 26 % 14 != 0, None)

    info["f67108864"] = {
        "n_frobenius_classes": len(by26),
        "frobenius_class_sizes": sizes26,
        "frobenius_class_to_reps": class_to_reps26,
        "point_histogram": {str(k): v for k, v in sorted(point_hist26.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist26.items())},
        "t26_values": tvals26,
        "min_points": summary26["min_points"],
        "max_points": summary26["max_points"],
        "orbits_with_27_lines": orbits27_26,
        "partition_equals_f16384": parts26 == f16384_stored,
        "partition_equals_f4": parts26 == f4_stored,
        "f4_closure_n_components": len(comp26),
        "bounds": [10, 25],
    }

    # =================================================== tower_summary
    parts_by_e = lit_parts
    check("tower_q_values_26_rows_all_powers_2_to_2pow26",
          tower["q_values"] == QS and len(tower["rows"]) == 26
          and all(q == 2 ** (q.bit_length() - 1) for q in QS), None)

    # per-field stored partitions agree with literal g^e for all 26 fields
    partition_mismatch = []
    for q in QS:
        e = q.bit_length() - 1
        if q == 2:
            stored = defaultdict(list)
            for o in iso["orbits"]:
                stored[o["class"]].append(o["rep"])
            stored = {k: sorted(v) for k, v in stored.items()}
        elif q == 4:
            stored = f4_stored
        else:
            stored = {k: sorted(v) for k, v in
                      field_geo[q]["f%d_frobenius_classes" % q]
                      ["class_to_reps"].items()}
        if stored != parts_by_e[e]:
            partition_mismatch.append({"q": q, "e": e})
    check("all_26_stored_per_field_partitions_equal_literal_g_e",
          not partition_mismatch, partition_mismatch)

    # derive upper bounds from per-field JSON bounds / closure / trivial cases
    bound_issues = []
    upper_expect = {}
    for q in QS:
        e = q.bit_length() - 1
        nf = len(parts_by_e[e])
        if q in ISO_EXACT:
            if nf > ISO_EXACT[q]:
                bound_issues.append({"q": q, "nf": nf,
                                     "exact": ISO_EXACT[q]})
            continue
        if q == 128:
            # 128=2^7: only proper subfield among our fields is F2 -> trivial 36.
            up = 36
            lo = nf
            if (e != 7 or nf != 18
                    or field_geo[128]["summary"]
                    .get("lower_bound_f128_classes") != 18):
                bound_issues.append({"q": q, "e": e, "nf": nf})
        else:
            d = field_geo[q]
            bk = [k for k in d if k.startswith("bounds_f%d_classes" % q)]
            if len(bk) != 1:
                bound_issues.append({"q": q, "bounds_keys": bk})
                continue
            b = d[bk[0]]
            lo, up = b["lower"], b["upper"]
            if lo != nf:
                bound_issues.append({"q": q, "field_lower": lo, "nf": nf})
            if "isomorphism_closure" in d:
                if d["isomorphism_closure"]["n_components"] != up:
                    bound_issues.append(
                        {"q": q, "closure_n":
                         d["isomorphism_closure"]["n_components"],
                         "upper": up})
        if not (lo <= nf <= up):
            bound_issues.append({"q": q, "lo": lo, "nf": nf, "up": up})
        upper_expect[q] = up
    check("all_bounds_lower_frob_upper_closure_consistent", not bound_issues,
          bound_issues[:8])

    # exact counts from prior-round artifacts where available
    exact_artifacts = {
        2: iso.get("n_iso_classes") == 36,
        4: (f4_iso.get("n_f4_isomorphism_classes") == 25
            and len(f4_iso.get("f4_isomorphism_classes", [])) == 25),
        8: (f8_iso.get("n_f8_isomorphism_classes") == 30),
        16: (f16_iso.get("n_f16_isomorphism_classes") == 22
             and len(f16_iso.get("isomorphism_classes", [])) == 22),
        32: (f32_iso.get("n_f32_isomorphism_classes") == 35
             and len(f32_iso.get("isomorphism_classes", [])) == 35),
        64: (field_geo[64]["isomorphism_closure"]["n_components"] == 21),
    }
    check("exact_iso_counts_consistent_with_prior_round_artifacts",
          all(exact_artifacts.values()), exact_artifacts)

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
        # equivalent fixed-line criterion from the literal cycle type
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
            lo, hi = nf, upper_expect[q]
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
    check("all_26_tower_rows_equal_independent_rebuild",
          not row_mismatch and len(tower["rows"]) == 26,
          [{"i": i, "q": expected_rows[i]["q"],
            "expected": expected_rows[i],
            "stored": tower["rows"][i]} for i in row_mismatch[:5]])
    check("tower_n27_C1_reps_equivalent_to_27_fixed_lines_all_26",
          not n27_equiv_bad, n27_equiv_bad)

    # new rows explicitly
    new25 = next(r for r in tower["rows"] if r["q"] == Q25)
    new26 = next(r for r in tower["rows"] if r["q"] == Q26)
    check("tower_new_row_33554432_exact",
          new25 == expected_rows[QS.index(Q25)]
          and new25["n_frobenius_classes"] == 17
          and new25["n_iso_classes_lower"] == 17
          and new25["n_iso_classes_upper"] == 35
          and new25["n_27_line_orbits"] == 2
          and new25["t_values"] == EXPECTED_T25
          and new25["min_points"] == 1125899839733761
          and new25["max_points"] == 1125900141723649,
          new25)
    check("tower_new_row_67108864_exact",
          new26 == expected_rows[QS.index(Q26)]
          and new26["n_frobenius_classes"] == 10
          and new26["n_iso_classes_lower"] == 10
          and new26["n_iso_classes_upper"] == 25
          and new26["n_27_line_orbits"] == 2
          and new26["t_values"] == EXPECTED_T26
          and new26["min_points"] == 4503599493152769
          and new26["max_points"] == 4503600097132545,
          new26)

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
    check("tower_new_groups_exact",
          [32, Q25] in groups and [4, 16384, 4194304, Q26] in groups,
          groups)

    # regression: first 24 rows agree with Round-31 verifier evidence
    prior_ok = True
    prior_detail = {}
    try:
        pt = prior["info"]["tower"]
        if (list(pt["q_values"]) != QS[:24]
                or list(pt["n_frobenius_classes"]) != nfrob_list[:24]
                or list(pt["n_27_line_orbits"]) != n27_list[:24]):
            prior_ok = False
            prior_detail["arrays"] = "mismatch"
        old_sig = {}
        for q in QS[:24]:
            s = frozenset(frozenset(m)
                          for m in parts_by_e[q.bit_length() - 1].values())
            old_sig.setdefault(s, []).append(q)
        old_groups_recomputed = sorted(
            [sorted(v) for v in old_sig.values() if len(v) > 1])
        old_groups = sorted([sorted(x) for x in pt["same_partition_groups"]
                             if len(x) > 1])
        if old_groups != old_groups_recomputed:
            prior_ok = False
            prior_detail["groups"] = {"prior": old_groups,
                                      "recomputed": old_groups_recomputed}
        for q in QS[:24]:
            row = expected_rows[QS.index(q)]
            if (pt["tower_t_values"][str(q)] != row["t_values"]
                    or pt["partition_sizes"][str(q)]
                    != row["partition_sizes"]
                    or pt["tower_min_max"][str(q)]
                    != [row["min_points"], row["max_points"]]):
                prior_ok = False
                prior_detail[str(q)] = "row mismatch"
                break
    except Exception as exc:  # noqa: BLE001
        prior_ok = False
        prior_detail["error"] = repr(exc)
    check("first_24_tower_rows_agree_with_round31_verifier_evidence",
          prior_ok, prior_detail)

    info["tower_summary"] = {
        "n_rows": len(expected_rows),
        "n_frobenius_classes": nfrob_list,
        "n_27_line_orbits": n27_list,
        "t_values": {str(QS[i]): tvals_list[i] for i in range(26)},
        "same_partition_groups": groups,
        "row_mismatches": row_mismatch,
        "upper_bounds": {str(k): v for k, v in upper_expect.items()},
        "new_rows": {str(Q25): new25, str(Q26): new26},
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
        sq = lit_map[2][cls_f2[rep]]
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
    check("small_q_F2_counts_all_odd", all(v % 2 == 1
                                           for v in f2_counts.values()), None)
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
                  "per-field partition (all 26 fields) and against the "
                  "stored Round-31 verifier evidence for the 24 old rows",
    }
    check("step5_literal_class_map_method_matches_every_stored_field",
          not partition_mismatch and prior_ok, None)

    # ------------------------------------------------------ concerns / verdict
    concerns = [
        "F16384 is NOT a subfield of F67108864 (14 does not divide 26). "
        "The equality of the F67108864 and F16384 Frobenius partitions is "
        "a class-map coincidence: literal class(g^14) = class(g^2) = "
        "class(g^26) for all 25 classes.  It is not used as a persistence "
        "argument; the closure upper bound 25 comes from F4 (2 | 26).",
        "The F33554432 upper bound 35 uses the F32 isomorphism classes "
        "(35, from the prior tangent-profile/two-point classification) and "
        "5 | 25; the lower bound 17 is the literal Frobenius-class count. "
        "Likewise the F67108864 upper bound 25 uses the 25 F4 "
        "isomorphism classes and 2 | 26.  These bounds are only as strong "
        "as those stored prior-round isomorphism classifications, which "
        "this verifier does not re-derive.",
        "The F67108864 closure bound is not claimed to be attained; "
        "10 <= N <= 25 is a pair of bounds, and the JSON does not assert "
        "N = 10 or N = 25.  Same for 17 <= N_F33554432 <= 35.",
        "The q=2..64 exact iso counts and the invariants_complete/aut "
        "metadata in tower_summary are prior-round results; this verifier "
        "checks them against prior-round artifacts/verifier evidence where "
        "available but does not redo those classifications.",
    ]

    elapsed = time.time() - t0
    agreement = not failures
    out = {
        "verifier": os.path.basename(__file__),
        "subject": "Round-32 independent verification: F33554432 (K2981), "
                   "F67108864 (K2981), 26-field tower_summary (K2977)",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "checks": checks,
        "failures": failures,
        "concerns": concerns,
        "elapsed_seconds": round(elapsed, 3),
        "info": info,
    }
    with open(os.path.join(OUT, "verify_f33554432_f67108864_geometry.json"),
              "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks passed: %d/%d" % (out["n_checks_passed"], out["n_checks"]))
    print("failures:", len(failures))
    for f in failures[:20]:
        print("  FAIL", f["check"], ":", str(f["detail"])[:500])
    print("F33554432 classes", len(by25), "sizes", sizes25)
    print("  point hist", {str(k): v for k, v in sorted(point_hist25.items())})
    print("  line hist", {str(k): v for k, v in sorted(line_hist25.items())})
    print("  orbits27", orbits27_25, "closure", len(comp25))
    print("F67108864 classes", len(by26), "sizes", sizes26)
    print("  point hist", {str(k): v for k, v in sorted(point_hist26.items())})
    print("  line hist", {str(k): v for k, v in sorted(line_hist26.items())})
    print("  orbits27", orbits27_26, "F4 closure", len(comp26))
    print("same partition groups:", groups)
    print("elapsed", round(elapsed, 2), "s")
    return out


if __name__ == "__main__":
    main()
