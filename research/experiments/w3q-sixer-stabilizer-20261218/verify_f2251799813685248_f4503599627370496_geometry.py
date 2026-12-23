#!/usr/bin/env python3
"""Independent verification of the K2995 / K2977 Round-46 additions.

Targets:
  * F_2 -> F_{2^51} (q=2251799813685248), F_2 -> F_{2^52} (q=4503599627370496)
    base-change geometry (K2995), and
  * the extended 52-row tower summary (K2977).

This script deliberately does not import census.py or tower_summary.py.  It
rebuilds W(E6) from e6.generators()/e6.enumerate_group(), identifies the 25
classes by the independent invariants (order, trace, 27-line cycle type),
forms literal powers g^51 and g^52 for a representative of every class, and
recomputes all partitions, point/line counts, closures, bounds and tower rows
from those literal powers.  The class_power_map.json is only compared against
the direct powers; it is not used to predict them.

Output: output/verify_f2251799813685248_f4503599627370496_geometry.json
Run: uv run --locked python verify_f2251799813685248_f4503599627370496_geometry.py
"""
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
E6_DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
if E6_DIR not in sys.path:
    sys.path.insert(0, E6_DIR)
import e6  # noqa: E402  (shared W(E6) model; all group work below is redone here)

QS = [1 << i for i in range(1, 53)]
Q51 = 2251799813685248
Q52 = 4503599627370496
EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648, 137438953472, 2199023255552, 8796093022208,
     140737488355328, 562949953421312],
    [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
     70368744177664],
    [8, 2097152, 8589934592, 549755813888, 2251799813685248],
    [16, 268435456, 17592186044416, 4503599627370496],
    [32, 33554432, 34359738368],
    [64, 4398046511104],
    [256, 65536, 4294967296],
    [512, 134217728],
    [1024, 1125899906842624],
    [16777216, 281474976710656],
]


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def lcm(a, b):
    return a * b // math.gcd(a, b)


def order_from_cycles(lens):
    o = 1
    for l in lens:
        o = lcm(o, l)
    return o


def cycle_lengths(p):
    """Sorted cycle lengths of the permutation p on 27 lines."""
    seen = set()
    out = []
    for i in range(len(p)):
        if i not in seen:
            j = i
            l = 0
            while j not in seen:
                seen.add(j)
                j = p[j]
                l += 1
            out.append(l)
    return tuple(sorted(out))


def perm_power(p, k, ident):
    """Literal p^k by binary exponentiation: compose(p,q)=p o q."""
    r, b = ident, p
    while k:
        if k & 1:
            r = e6.compose(b, r)
        b = e6.compose(b, b)
        k >>= 1
    return r


def fixed_points(lens):
    return sum(1 for l in lens if l == 1)


def blocks_from_map(mapping):
    g = defaultdict(list)
    for rep, lab in mapping.items():
        g[lab].append(rep)
    return {lab: sorted(v) for lab, v in g.items()}


def partition_signature(blocks):
    return frozenset(frozenset(v) for v in blocks.values())


def canon_profile(profile):
    return tuple(sorted(tuple(int(y) for y in row) for row in profile))


def validate_components(components, blocks, reps):
    """A closure is a valid partition of reps, with every part inside one block."""
    cs = [frozenset(c) for c in components]
    cover = Counter(x for c in cs for x in c)
    cover_ok = (set(cover) == set(reps)
                and all(v == 1 for v in cover.values()))
    block_sets = [frozenset(v) for v in blocks.values()]
    inside = all(any(c <= b for b in block_sets) for c in cs)
    return {
        "n_components": len(cs),
        "cover_ok": cover_ok,
        "each_component_inside_one_frobenius_class": inside,
    }


def main():
    t0 = time.time()
    checks = {}
    discrepancies = []
    concerns = []

    # -------------------------------- load the files under test and sources
    f2iso = load("f2_isomorphism_classes.json")
    fs = load("field_spectrum.json")
    pc = {r["short_label"]: r for r in fs["per_class"]}
    cpj = load("class_power_map.json")
    j51 = load("f2251799813685248_base_change_geometry.json")
    j52 = load("f4503599627370496_base_change_geometry.json")
    f209 = load("f2097152_base_change_geometry.json")
    f1759 = load("f17592186044416_base_change_geometry.json")
    f8geo = load("f8_base_change_geometry.json")
    f8iso = load("f8_isomorphism_classes.json")
    f4geo = load("f4_base_change_geometry.json")
    f4iso = load("f4_isomorphism_classes.json")
    tower = load("tower_summary.json")

    reps = sorted(o["rep"] for o in f2iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in f2iso["orbits"]}
    checks["36_f2_reps"] = len(reps) == 36 and len(set(reps)) == 36
    checks["25_field_spectrum_classes"] = len(pc) == 25

    # ------------------------------------------- W(E6) from scratch in this run
    gens = e6.generators()
    group = e6.enumerate_group(gens)
    ident = e6.identity(27)
    inv_gens = []
    for s in gens:
        inv = [0] * 27
        for i, x in enumerate(s):
            inv[x] = i
        inv_gens.append(tuple(inv))
    oracle = e6.TraceOracle()

    labkey = {}
    for lab, r in pc.items():
        key = (r["order"], r["trace"], tuple(sorted(r["cycle_type_27"])))
        checks["unique_invariant_key_%s" % lab] = key not in labkey
        labkey[key] = lab
        checks["order_lcm_%s" % lab] = (
            r["order"] == order_from_cycles(tuple(r["cycle_type_27"])))
    checks["25_unique_class_invariant_keys"] = len(labkey) == 25

    elem_label = {}
    buckets = Counter()
    unmatched = 0
    for p in group:
        lens = cycle_lengths(p)
        key = (order_from_cycles(lens), oracle.trace(p), lens)
        lab = labkey.get(key)
        if lab is None:
            unmatched += 1
        else:
            elem_label[p] = lab
            buckets[lab] += 1

    checks["w_e6_group_order_51840"] = len(group) == 51840
    checks["all_group_elements_matched_to_a_class"] = unmatched == 0
    checks["all_25_classes_occur"] = set(buckets) == set(pc)
    checks["class_sizes_match_field_spectrum"] = (
        {k: buckets[k] for k in pc} == {k: pc[k]["size"] for k in pc})
    checks["class_sizes_sum_51840"] = sum(buckets.values()) == 51840
    checks["identity_element_is_C1"] = elem_label.get(ident) == "C1"

    bad_conj = 0
    for p, lab in elem_label.items():
        for s, si in zip(gens, inv_gens):
            c = e6.compose(e6.compose(s, p), si)
            if elem_label.get(c) != lab:
                bad_conj += 1
    checks["class_buckets_closed_under_generator_conjugation"] = bad_conj == 0

    rep_by_label = {}
    for p, lab in elem_label.items():
        rep_by_label.setdefault(lab, p)
    labels = sorted(pc, key=lambda s: int(s[1:]))

    # Literal powers g^k for representatives of all 25 classes, k=0..52.
    powermap = {0: {c: "C1" for c in labels}}
    for k in range(1, 53):
        powermap[k] = {c: elem_label[perm_power(rep_by_label[c], k, ident)]
                       for c in labels}

    # class order checks from literal powers
    checks["all25_literal_order_realised"] = all(
        powermap[pc[c]["order"]][c] == "C1"
        and all(powermap[k][c] != "C1" for k in range(1, pc[c]["order"]))
        for c in labels)
    checks["all25_g7_eq_g"] = all(powermap[7][c] == c for c in labels)
    checks["all25_g14_eq_g2"] = all(powermap[14][c] == powermap[2][c]
                                    for c in labels)

    # Compare the stored k=1..6 power map with the literal powers.
    cpj_bad = []
    for k in range(1, 7):
        for c in labels:
            got = cpj["power"][str(k)][c]
            if got != powermap[k][c]:
                cpj_bad.append([k, c, got, powermap[k][c]])
    checks["class_power_map_json_matches_literal_powers_k1_6"] = not cpj_bad

    # ------------------------------- literal g^51 and g^52 for all 25 classes
    mod51 = sorted({51 % pc[c]["order"] for c in labels})
    mod52 = sorted({52 % pc[c]["order"] for c in labels})
    checks["order_mod_51_set_is_0_1_3_6"] = mod51 == [0, 1, 3, 6]
    checks["order_mod_52_set_is_0_1_2_4_7"] = mod52 == [0, 1, 2, 4, 7]

    power_rows = {}
    rule_bad = []
    trace_bad = []
    cycle_bad = []
    splitting_bad = []
    literal_fixed = {51: {}, 52: {}}
    for c in labels:
        d = pc[c]["order"]
        k51, k52 = 51 % d, 52 % d
        p51 = perm_power(rep_by_label[c], 51, ident)
        p52 = perm_power(rep_by_label[c], 52, ident)
        lens51, lens52 = cycle_lengths(p51), cycle_lengths(p52)
        t51, t52 = oracle.trace(p51), oracle.trace(p52)
        g51, g52 = powermap[51][c], powermap[52][c]
        # Independently check that g^k has the class-predicted trace/cycle type.
        if t51 != pc[g51]["trace"] or t52 != pc[g52]["trace"]:
            trace_bad.append([c, t51, pc[g51]["trace"], t52,
                              pc[g52]["trace"]])
        if (list(lens51) != sorted(pc[g51]["cycle_type_27"])
                or list(lens52) != sorted(pc[g52]["cycle_type_27"])):
            cycle_bad.append([c, list(lens51), list(lens52)])
        # The cycle type under a power follows the splitting rule.
        orig = list(pc[c]["cycle_type_27"])
        for n, lens in ((51, lens51), (52, lens52)):
            split = []
            for l in orig:
                g = math.gcd(l, n)
                split.extend([l // g] * g)
            if tuple(sorted(split)) != lens:
                splitting_bad.append([c, n, sorted(split), list(lens)])
        literal_fixed[51][c] = fixed_points(lens51)
        literal_fixed[52][c] = fixed_points(lens52)
        # Claimed class-power rule, checked against the literal class and the
        # stored power map.
        if k51 == 0:
            e51 = "C1"
        elif k51 == 1:
            e51 = c
        elif k51 == 6:
            e51 = cpj["power"]["6"][c]
        elif k51 == 3:
            e51 = cpj["power"]["3"][c]
        else:
            e51 = None
        if k52 == 0:
            e52 = "C1"
        elif k52 == 1:
            e52 = c
        elif k52 == 7:
            e52 = c
        elif k52 == 4:
            e52 = cpj["power"]["4"][c]
        elif k52 == 2:
            e52 = cpj["power"]["2"][c]
        else:
            e52 = None
        if e51 != g51 or e52 != g52:
            rule_bad.append([c, k51, e51, g51, k52, e52, g52])
        # direct small power table for k=0..7 must agree with the mod reduction
        if g51 != powermap[k51][c] or g52 != powermap[k52][c]:
            rule_bad.append(["mod_reduction", c, k51, k52])
        power_rows[c] = {
            "order": d,
            "51_mod_order": k51,
            "52_mod_order": k52,
            "g51_class": g51,
            "g52_class": g52,
            "trace_g51": t51,
            "trace_g52": t52,
            "cycle_type_g51": {str(x): v for x, v in
                               sorted(Counter(lens51).items())},
            "cycle_type_g52": {str(x): v for x, v in
                               sorted(Counter(lens52).items())},
            "fixed_lines_g51": literal_fixed[51][c],
            "fixed_lines_g52": literal_fixed[52][c],
        }
    checks["literal_g51_g52_power_rules_hold_all_25"] = not rule_bad
    checks["literal_g51_g52_traces_match_classes"] = not trace_bad
    checks["literal_g51_g52_cycle_types_match_classes"] = not cycle_bad
    checks["literal_g51_g52_cycle_splitting_rule_holds"] = not splitting_bad

    # formula fixed lines = sum_{l | exponent} l * (#l-cycles of g)
    formula_bad = []
    for c in labels:
        cc = Counter(pc[c]["cycle_type_27"])
        for n in (51, 52):
            f = sum(l * cnt for l, cnt in cc.items() if n % l == 0)
            if f != literal_fixed[n][c]:
                formula_bad.append([c, n, f, literal_fixed[n][c]])
    checks["fixed_line_formula_equals_literal_fixed_points"] = not formula_bad

    # ----------------------------------------------------------- q = 2^51 rows
    s51, s52 = "f2251799813685248", "f4503599627370496"
    rows51 = {r["rep"]: r for r in j51["rows"]}
    rows52 = {r["rep"]: r for r in j52["rows"]}
    checks["q51_36_distinct_rows"] = (
        len(j51["rows"]) == 36 and set(rows51) == set(reps))
    checks["q52_36_distinct_rows"] = (
        len(j52["rows"]) == 36 and set(rows52) == set(reps))

    map51 = {r: powermap[51][cls_f2[r]] for r in reps}
    map52 = {r: powermap[52][cls_f2[r]] for r in reps}

    row_bad51, row_bad52 = [], []
    for r in reps:
        for q, mapq, rows, suf, tkey, row_bad in (
                (Q51, map51, rows51, s51, "t51", row_bad51),
                (Q52, map52, rows52, s52, "t52", row_bad52)):
            row = rows.get(r)
            if row is None:
                continue
            cq = mapq[r]
            t = pc[cq]["trace"]
            npts = q * q + 1 + q * t
            nl = literal_fixed[51 if q == Q51 else 52][cls_f2[r]]
            exp = {
                "rep": r,
                "class_f2": cls_f2[r],
                "class_" + suf: cq,
                tkey: t,
                "n_points_" + suf: npts,
                "n_lines_" + suf: nl,
            }
            for key, val in exp.items():
                if row.get(key) != val:
                    row_bad.append([r, key, row.get(key), val])
    checks["q51_rows_match_literal_g51"] = not row_bad51
    checks["q52_rows_match_literal_g52"] = not row_bad52

    blocks51 = blocks_from_map(map51)
    blocks52 = blocks_from_map(map52)
    stored51 = {k: sorted(v) for k, v in
                j51[s51 + "_frobenius_classes"]["class_to_reps"].items()}
    stored52 = {k: sorted(v) for k, v in
                j52[s52 + "_frobenius_classes"]["class_to_reps"].items()}
    checks["q51_class_to_reps_matches_group_powers"] = blocks51 == stored51
    checks["q52_class_to_reps_matches_group_powers"] = blocks52 == stored52
    checks["q51_sizes_match"] = (
        j51[s51 + "_frobenius_classes"]["sizes"]
        == {k: len(v) for k, v in blocks51.items()})
    checks["q52_sizes_match"] = (
        j52[s52 + "_frobenius_classes"]["sizes"]
        == {k: len(v) for k, v in blocks52.items()})
    checks["q51_partition_size_histogram_is_2x6_3x2_4x3_6x1"] = (
        j51[s51 + "_frobenius_classes"]["sizes"]
        == {"C1": 2, "C11": 2, "C15": 2, "C16": 4, "C17": 3, "C18": 2,
            "C19": 3, "C2": 2, "C20": 6, "C25": 2, "C3": 4, "C4": 4})
    checks["q52_partition_sizes_match"] = (
        j52[s52 + "_frobenius_classes"]["sizes"]
        == {"C1": 5, "C11": 6, "C14": 2, "C15": 4, "C3": 6, "C6": 9,
            "C9": 4})

    # Partitions at the two comparison fields, independently via g^21, g^44.
    map209 = {r: powermap[21][cls_f2[r]] for r in reps}
    map1759 = {r: powermap[44][cls_f2[r]] for r in reps}
    blocks209 = blocks_from_map(map209)
    blocks1759 = blocks_from_map(map1759)
    stored209 = {k: sorted(v) for k, v in
                 f209["f2097152_frobenius_classes"]["class_to_reps"].items()}
    stored1759 = {k: sorted(v) for k, v in
                  f1759["f17592186044416_frobenius_classes"][
                      "class_to_reps"].items()}
    checks["f2097152_partition_reproduced_from_g21"] = blocks209 == stored209
    checks["f17592186044416_partition_reproduced_from_g44"] = (
        blocks1759 == stored1759)
    checks["q51_partition_equals_f2097152"] = (
        partition_signature(blocks51) == partition_signature(blocks209))
    checks["q52_partition_equals_f17592186044416"] = (
        partition_signature(blocks52) == partition_signature(blocks1759))
    checks["q51_partition_equals_f2097152_flag"] = (
        j51["partition_equals_f2097152"] is True
        and partition_signature(blocks51) == partition_signature(blocks209))
    checks["q52_partition_equals_f17592186044416_flag"] = (
        j52["partition_equals_f17592186044416"] is True
        and partition_signature(blocks52) == partition_signature(blocks1759))

    # Point counts, t-values, line counts.
    point_summary = {}
    for name, q, blocks, mapq, rows, suf, tkey, exp_t, exp_hist, exp_lhist in (
        ("q51", Q51, blocks51, map51, rows51, s51, "t51",
         [-2, -1, 0, 1, 2, 3, 5, 7],
         {5070602400912913102387185451009: 2,
          5070602400912915354186999136257: 7,
          5070602400912917605986812821505: 2,
          5070602400912919857786626506753: 9,
          5070602400912922109586440192001: 2,
          5070602400912924361386253877249: 8,
          5070602400912928864985881247745: 4,
          5070602400912933368585508618241: 2},
         {0: 4, 1: 9, 2: 2, 3: 11, 5: 2, 7: 2, 15: 4, 27: 2}),
        ("q52", Q52, blocks52, map52, rows52, s52, "t52",
         [-2, -1, 1, 2, 4, 7],
         {20282409603651661416747996545025: 6,
          20282409603651665920347623915521: 6,
          20282409603651674927546878656513: 6,
          20282409603651679431146506027009: 4,
          20282409603651688438345760768001: 9,
          20282409603651701949144642879489: 5},
         {0: 12, 2: 4, 3: 6, 9: 9, 27: 5}),
    ):
        tvals = sorted({pc[lab]["trace"] for lab in blocks})
        pts = Counter(q * q + 1 + q * pc[mapq[r]]["trace"] for r in reps)
        lines = Counter(rows[r]["n_lines_" + suf] for r in reps)
        summary = (
            j51["summary"] if name == "q51" else j52["summary"])
        tkeylist = "t51_values" if name == "q51" else "t52_values"
        checks[name + "_t_values"] = tvals == exp_t == summary[tkeylist]
        checks[name + "_point_histogram"] = (
            dict(pts) == exp_hist
            and {int(k): v for k, v in
                 (j51 if name == "q51" else j52)[
                     "point_count_histogram"].items()} == exp_hist)
        checks[name + "_line_histogram"] = (
            dict(lines) == exp_lhist
            and {int(k): v for k, v in
                 (j51 if name == "q51" else j52)[
                     "line_count_histogram"].items()} == exp_lhist)
        checks[name + "_minmax_points"] = (
            summary["min_points"] == min(pts)
            == q * q + 1 + q * min(tvals)
            and summary["max_points"] == max(pts)
            == q * q + 1 + q * max(tvals))
        n27 = sorted(r for r in reps if rows[r]["n_lines_" + suf] == 27)
        c1 = sorted(r for r in reps if mapq[r] == "C1")
        fixed = sorted(r for r in reps
                       if literal_fixed[51 if name == "q51" else 52][
                           cls_f2[r]] == 27)
        checks[name + "_n27_orbit_lists_agree"] = (
            n27 == c1 == fixed
            == sorted(summary[
                "orbits_with_27_%s_lines" % suf]))
        checks[name + "_n27_counts_agree"] = (
            len(n27) == summary[
                "n_orbits_with_27_%s_lines" % suf]
            == len(c1))
        point_summary[name] = {
            "t_values": tvals,
            "min_points": min(pts),
            "max_points": max(pts),
            "n_27_line_orbits": n27,
        }

    # ------------------------------------------------- F8 closure data (q51)
    f8rows = {r["rep"]: r for r in f8geo["rows"]}
    f8prof = defaultdict(list)
    for rep, row in f8rows.items():
        f8prof[canon_profile(row["tangent_profile_f8"])].append(rep)
    f8_components = sorted(sorted(v) for v in f8prof.values())
    f8_collisions = sorted(sorted(v) for v in f8prof.values() if len(v) > 1)
    f8_iso_merged = sorted(sorted(g["members"])
                           for g in f8iso["merged_groups"])
    checks["f8_rows_cover_36"] = (
        len(f8geo["rows"]) == 36 and set(f8rows) == set(reps))
    checks["f8_30_distinct_tangent_profiles_from_rows"] = (
        len(f8prof) == f8geo["f8_tangent_profile"]["n_distinct"]
        == f8iso["n_f8_tangent_profiles"] == 30)
    checks["f8_collision_groups_from_profile_rows"] = (
        f8_collisions
        == sorted(sorted(v)
                  for v in f8geo["f8_tangent_profile"][
                      "collision_groups"]))
    checks["f8_merged_groups_match_profile_collisions"] = (
        f8_iso_merged == f8_collisions)
    checks["f8_iso_file_says_30_and_profile_complete"] = (
        f8iso["n_f8_isomorphism_classes"] == 30
        and f8iso["profile_complete_for_these_classes"] is True
        and f8iso["profile_groups_split_into_several_classes"] == []
        and all(f8iso["checks"].values()))
    comp51 = sorted(sorted(c)
                    for c in j51["isomorphism_closure"]["components"])
    checks["q51_closure_equals_f8_tangent_profile_classes"] = (
        comp51 == f8_components)
    val51 = validate_components(comp51, blocks51, reps)
    checks["q51_closure_is_valid_partition_inside_frob_classes"] = (
        val51["cover_ok"]
        and val51["each_component_inside_one_frobenius_class"])
    checks["q51_closure_component_count_is_30"] = (
        val51["n_components"] == 30
        == j51["isomorphism_closure"]["n_components"]
        == j51["bounds_" + s51 + "_classes"]["upper"])
    checks["q51_bounds_lower_is_12_and_matches_blocks"] = (
        j51["bounds_" + s51 + "_classes"]["lower"] == len(blocks51) == 12)
    checks["q51_bounds_upper_is_30"] = (
        j51["bounds_" + s51 + "_classes"]["upper"] == 30)
    checks["q51_subfield_F8"] = (51 % 3 == 0 and (1 << 3) == 8)
    checks["q51_subfield_F131072"] = (
        51 % 17 == 0 and (1 << 17) == 131072)
    checks["q51_F2097152_is_not_a_subfield"] = (51 % 21 != 0)
    checks["q51_F4_is_not_a_subfield"] = (51 % 2 != 0)

    # ------------------------------------------------- F4 closure data (q52)
    f4rows = {r["rep"]: r for r in f4geo["rows"]}
    f4prof = defaultdict(list)
    for rep, row in f4rows.items():
        f4prof[canon_profile(row["tangent_profile_f4"])].append(rep)
    f4_collisions = sorted(sorted(v) for v in f4prof.values() if len(v) > 1)
    f4_components = sorted(sorted(c["members"])
                           for c in f4iso["f4_isomorphism_classes"])
    checks["f4_rows_cover_36"] = (
        len(f4geo["rows"]) == 36 and set(f4rows) == set(reps))
    checks["f4_24_distinct_tangent_profiles_x_25_iso_classes"] = (
        len(f4prof) == f4iso["n_f4_tangent_profiles"] == 24
        and len(f4_components) == f4iso["n_f4_isomorphism_classes"] == 25)
    rep_to_f4iso = {rep: i for i, comp in enumerate(f4_components)
                    for rep in comp}
    f4_profile_constant = all(
        len({canon_profile(f4rows[r]["tangent_profile_f4"])
             for r in comp}) == 1 for comp in f4_components)
    # Tangent profiles collide inside later-merged classes (e.g. equal
    # square classes); the only collision spanning TWO F4-iso classes is
    # the resolved 73248 / 73250 pair.
    f4_split_profiles = sorted(
        sorted(v) for v in f4prof.values()
        if len({rep_to_f4iso[r] for r in v}) > 1)
    checks["f4_profile_constant_inside_iso_classes"] = f4_profile_constant
    checks["f4_only_unmerged_profile_collision_is_73248_73250"] = (
        f4_split_profiles == [[73248, 73250]]
        and sorted(sorted(v) for v in
                   f4iso["unmerged_profile_collisions"])
        == [[73248, 73250]])
    checks["f4_iso_resolution_evidence_is_explicit"] = (
        f4iso["checks"].get("frame_search_73248_73250_exhaustive") is True
        and f4iso["checks"].get(
            "unique_unmerged_profile_collision_is_73248_73250") is True
        and f4iso["checks"].get("all_36_orbits_covered") is True
        and f4iso["checks"].get(
            "profile_constant_inside_each_f4_class") is True)
    checks["f4_iso_classes_are_a_partition_of_36_reps"] = (
        validate_components(f4_components,
                            {"all": reps}, reps)["cover_ok"])
    comp52 = sorted(sorted(c)
                    for c in j52["isomorphism_closure"]["components"])
    checks["q52_closure_equals_f4_isomorphism_classes"] = (
        comp52 == f4_components)
    val52 = validate_components(comp52, blocks52, reps)
    checks["q52_closure_is_valid_partition_inside_frob_classes"] = (
        val52["cover_ok"]
        and val52["each_component_inside_one_frobenius_class"])
    checks["q52_closure_component_count_is_25"] = (
        val52["n_components"] == 25
        == j52["isomorphism_closure"]["n_components"]
        == j52["bounds_" + s52 + "_classes"]["upper"])
    checks["q52_bounds_lower_is_7_and_matches_blocks"] = (
        j52["bounds_" + s52 + "_classes"]["lower"] == len(blocks52) == 7)
    checks["q52_bounds_upper_is_25"] = (
        j52["bounds_" + s52 + "_classes"]["upper"] == 25)
    checks["q52_subfield_F4"] = (52 % 2 == 0 and (1 << 2) == 4)
    checks["q52_subfield_F8192"] = (
        52 % 13 == 0 and (1 << 13) == 8192)
    checks["q52_subfield_F67108864"] = (
        52 % 26 == 0 and (1 << 26) == 67108864)
    checks["q52_F17592186044416_is_not_a_subfield"] = (52 % 44 != 0)
    checks["q52_F8_is_not_a_subfield"] = (52 % 3 != 0)
    checks["Q51_is_2_pow_51"] = ((1 << 51) == Q51)
    checks["Q52_is_2_pow_52"] = ((1 << 52) == Q52)

    # ------------------------------------------------------- 52-row tower audit
    tower_rows = {r["q"]: r for r in tower["rows"]}
    checks["tower_has_52_q_values"] = (
        tower["q_values"] == QS and len(QS) == 52)
    checks["tower_has_52_rows"] = (
        len(tower["rows"]) == 52 and set(tower_rows) == set(QS))

    # Explicit mappings for all 52 fields, derived only from literal powers.
    maps = {}
    for d, q in enumerate(QS, 1):
        maps[q] = {r: powermap[d][cls_f2[r]] for r in reps}

    # Load all per-field JSONs once (q>=8; q=4 from the F4 geometry file).
    field_json = {}
    for q in QS:
        if q == 2:
            continue
        if q == 4:
            field_json[q] = None
            continue
        field_json[q] = load("f%d_base_change_geometry.json" % q)

    source_map_mismatch = []
    for d, q in enumerate(QS, 1):
        expected = maps[q]
        if q == 2:
            src = dict(cls_f2)
        elif q == 4:
            src = {}
            for e in f4geo["partition_by_square_class"]:
                for rep in e["reps"]:
                    if rep in src:
                        source_map_mismatch.append([q, "dup", rep])
                    src[rep] = e["square_class"]
        else:
            c2r = field_json[q][
                "f%d_frobenius_classes" % q]["class_to_reps"]
            src = {}
            for lab, members in c2r.items():
                for rep in members:
                    if rep in src:
                        source_map_mismatch.append([q, "dup", rep])
                    src[rep] = lab
        if src != expected:
            source_map_mismatch.append([q, "mapping_diff",
                                        sorted(set(src) ^ set(expected))])
    checks["all_52_field_class_maps_match_literal_group_powers"] = (
        not source_map_mismatch)

    # Recompute every tower row and compare it to the stored row.
    row_mismatches = []
    n27_c1_vs_lines = []
    for d, q in enumerate(QS, 1):
        m = maps[q]
        blocks = blocks_from_map(m)
        sizes = Counter(len(v) for v in blocks.values())
        labels_here = sorted(blocks)
        tvals = sorted({pc[lab]["trace"] for lab in labels_here})
        points = [q * q + 1 + q * pc[m[r]]["trace"] for r in reps]
        cc_by_class = {c: Counter(pc[c]["cycle_type_27"]) for c in labels}
        n27_by_lines = 0
        for r in reps:
            cc = cc_by_class[cls_f2[r]]
            fixed = sum(l * cnt for l, cnt in cc.items() if d % l == 0)
            if fixed == 27:
                n27_by_lines += 1
        n27_c1 = len(blocks.get("C1", []))
        if n27_c1 != n27_by_lines:
            n27_c1_vs_lines.append([q, n27_c1, n27_by_lines])
        exp = {
            "q": q,
            "degree": d,
            "n_frobenius_classes": len(blocks),
            "n_27_line_orbits": n27_c1,
            "t_values": tvals,
            "min_points": min(points),
            "max_points": max(points),
            "partition_sizes": {str(k): v for k, v in sorted(sizes.items())},
        }
        row = tower_rows.get(q)
        if row is None:
            row_mismatches.append([q, "missing_row"])
            continue
        for key, val in exp.items():
            if row.get(key) != val:
                row_mismatches.append([q, key, row.get(key), val])
    checks["all_52_tower_rows_recomputed_from_group_powers"] = (
        not row_mismatches)
    checks["tower_n27_by_C1_equals_by_fixed_27_lines"] = (
        not n27_c1_vs_lines)

    # Same-partition groups, recomputed from the independent partitions.
    sig = defaultdict(list)
    for d, q in enumerate(QS, 1):
        sig[partition_signature(blocks_from_map(maps[q]))].append(q)
    groups = sorted(sorted(v) for v in sig.values() if len(v) > 1)
    checks["tower_same_partition_groups_recomputed"] = (
        groups == tower["same_partition_groups"])
    checks["tower_same_partition_groups_equal_round46_claim"] = (
        groups == EXPECTED_GROUPS == tower["same_partition_groups"])

    # ----------------- small-q exact counts and invariant/Aut evidence
    exact_sources = {}
    exact_sources[2] = f2iso["n_iso_classes"]
    exact_sources[4] = f4iso["n_f4_isomorphism_classes"]
    exact_sources[8] = f8iso["n_f8_isomorphism_classes"]
    f16iso = load("f16_isomorphism_classes_final.json")
    exact_sources[16] = f16iso["n_f16_isomorphism_classes"]
    f32iso = load("f32_isomorphism_classes.json")
    exact_sources[32] = f32iso["n_f32_isomorphism_classes"]
    v64 = load("verify_f64_two_point.json")
    exact_sources[64] = (
        v64["bounds_f64_classes"]["value"]
        if v64["checks"].get("N_F64_exact_21") is True
        and v64["bounds_f64_classes"].get("exact") is True
        and v64["bounds_f64_classes"].get("value") == 21 else None)
    checks["exact_counts_small_q_from_sources"] = (
        exact_sources == {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21})
    checks["tower_exact_rows_match_sources"] = all(
        tower_rows[q]["iso_classes_exact"] is True
        and tower_rows[q]["n_iso_classes_lower"]
        == tower_rows[q]["n_iso_classes_upper"] == exact_sources[q]
        for q in exact_sources)
    checks["tower_exact_only_for_q_le_64"] = all(
        tower_rows[q]["iso_classes_exact"] is (q <= 64) for q in QS)
    checks["tower_exact_lower_is_exact_count_not_frob_count"] = all(
        tower_rows[q]["n_iso_classes_lower"] == exact_sources[q]
        for q in exact_sources)
    checks["tower_q_gt_64_lower_is_recomputed_frob_count"] = all(
        tower_rows[q]["n_iso_classes_lower"]
        == len(blocks_from_map(maps[q])) for q in QS if q > 64)

    # q=128: trivial upper from F2; lower from F128 Frobenius classes.
    f128 = field_json[128]
    checks["q128_source_lower_is_18"] = (
        f128["summary"]["lower_bound_f128_classes"] == 18
        == tower_rows[128]["n_iso_classes_lower"])
    checks["q128_upper_36_is_F2_bound"] = (
        tower_rows[128]["n_iso_classes_upper"] == 36
        and tower_rows[2]["n_iso_classes_upper"] == 36
        and (7 % 1 == 0))
    checks["q128_lower_matches_frob_count"] = (
        len(blocks_from_map(maps[128])) == 18)

    # Bounds for q>64: match source fields; validate every stored closure.
    bounds_bad = []
    closure_bad = []
    closure_counts = {}
    no_closure = []
    for d, q in enumerate(QS, 1):
        if q <= 64:
            continue
        row = tower_rows[q]
        if q == 128:
            continue
        j = field_json[q]
        bk = "bounds_f%d_classes" % q
        b = j.get(bk)
        if b is None:
            bounds_bad.append([q, "missing_bounds_key"])
            continue
        exp_lo = len(blocks_from_map(maps[q]))
        if row["n_iso_classes_lower"] != exp_lo or b.get("lower") != exp_lo:
            bounds_bad.append([q, "lower", row["n_iso_classes_lower"],
                               b.get("lower"), exp_lo])
        if row["n_iso_classes_upper"] != b.get("upper"):
            bounds_bad.append([q, "upper", row["n_iso_classes_upper"],
                               b.get("upper")])
        if "isomorphism_closure" in j:
            comp = j["isomorphism_closure"]["components"]
            v = validate_components(comp,
                                    blocks_from_map(maps[q]), reps)
            closure_counts[q] = v["n_components"]
            if (not v["cover_ok"]
                    or not v["each_component_inside_one_frobenius_class"]
                    or v["n_components"]
                    != j["isomorphism_closure"]["n_components"]
                    or v["n_components"] != row["n_iso_classes_upper"]):
                closure_bad.append([q, v])
        else:
            no_closure.append(q)
    checks["tower_bounds_match_source_fields_q_gt_64"] = not bounds_bad
    checks["tower_all_stored_closures_are_valid_partitions_inside_frob_blocks"] = (
        not closure_bad)

    # For fields without a stored closure, the upper bound must be a
    # subfield-inherited bound (or the trivial 36 bound from F2).  This closes
    # the induction used by the tower: F_{2^e} subset F_{2^d} iff e | d.
    inherited_bad = []
    for q in no_closure:
        d = QS.index(q) + 1
        sub = [tower_rows[1 << e]["n_iso_classes_upper"]
               for e in range(1, d) if d % e == 0]
        expected = min(sub) if sub else 36
        if tower_rows[q]["n_iso_classes_upper"] != expected:
            inherited_bad.append([q, tower_rows[q]["n_iso_classes_upper"],
                                  expected])
    checks["tower_stored_closureless_bounds_are_subfield_inherited"] = (
        not inherited_bad)
    checks["tower_closure_upper_counts_match_rows"] = all(
        tower_rows[q]["n_iso_classes_upper"] == n
        for q, n in closure_counts.items())

    # Invariants-complete strings and Aut, against earlier independent evidence.
    q2ext = load("q2_geometric_fingerprints.json")
    f4two = load("f4_two_point_invariant.json")
    f32prof = load("f32_tangent_profiles.json")
    f64prof = load("f64_tangent_profiles.json")
    inv_evidence = {
        2: (q2ext["tangent_profile_separation"]["n_distinct"] == 36
            and q2ext["checks"].get("all_36_tangent_profiles_distinct")
            is True),
        4: (f4two["n_distinct"] == 25
            and f4two["equals_f4_isomorphism_classes"] is True),
        8: (f8iso["n_f8_tangent_profiles"] == 30
            and f8iso["profile_complete_for_these_classes"] is True),
        16: (f16iso["n_f16_two_point_values"] == 22
             and f16iso["two_point_complete"] is True
             and f16iso["n_f16_tangent_profiles"] == 21
             and f16iso["tangent_profile_complete"] is False),
        32: (f32prof["summary"]["f32_profile_values"] == 35
             and f32iso["n_f32_tangent_profiles"] == 35
             and f32iso["profile_complete_for_these_classes"] is True),
        64: (f64prof["n_profile_values"] == 19
             and v64["checks"].get("N_F64_exact_21") is True),
    }
    expected_inv = {
        2: "tangent profile complete (36 values)",
        4: "two-point complete (25 values)",
        8: "tangent profile complete (30 values)",
        16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
        32: "tangent profile complete (35 values)",
        64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
    }
    checks["invariant_evidence_sources_consistent"] = all(
        inv_evidence.values())
    checks["tower_invariants_strings_match_sources"] = all(
        tower_rows[q]["invariants_complete"] == expected_inv[q]
        for q in expected_inv)
    checks["tower_invariants_none_for_q_gt_64"] = all(
        tower_rows[q]["invariants_complete"] is None for q in QS if q > 64)

    aut_evidence = {
        2: ("720" in f2iso["aut_order_histogram"]),
        4: (f4geo["identity_class_mass_argument"].get("aut_fermat_f4")
            == 25920),
        16: (load("f16_aut_count_66880.json")["n_aut_f16"] == 25920
             and load("verify_f16_aut_count.json")["verdict"].startswith(
                 "AGREES")),
        32: (load("f32_aut_count_66880.json")["n_aut_f32"] == 720
             and load("verify_f32_aut_count.json")["verdict"].startswith(
                 "AGREES")),
        64: (load("f64_aut_count_66880.json")["n_aut_f64"] == 25920
             and load("verify_f64_aut_count.json")["verdict"].startswith(
                 "AGREES")),
    }
    expected_aut = {2: 720, 4: 25920, 16: 25920, 32: 720, 64: 25920}
    checks["aut_evidence_sources_consistent"] = all(aut_evidence.values())
    checks["tower_aut_values_match_sources"] = all(
        tower_rows[q]["aut"] == expected_aut[q] for q in expected_aut)
    checks["tower_aut_none_elsewhere"] = all(
        tower_rows[q]["aut"] is None
        for q in QS if q not in expected_aut)

    # ------------------------------------------------ small-q sanity summary
    checks["q2_18_frobenius_blocks"] = (
        len(blocks_from_map(maps[2])) == 18)
    checks["q4_10_frobenius_blocks"] = (
        len(blocks_from_map(maps[4])) == 10)
    checks["q8_12_frobenius_blocks"] = (
        len(blocks_from_map(maps[8])) == 12)
    checks["q16_7_frobenius_blocks"] = (
        len(blocks_from_map(maps[16])) == 7)
    checks["q32_17_frobenius_blocks"] = (
        len(blocks_from_map(maps[32])) == 17)
    checks["q64_6_frobenius_blocks"] = (
        len(blocks_from_map(maps[64])) == 6)
    checks["q2_no_27_line_orbits_and_t_max_5"] = (
        tower_rows[2]["n_27_line_orbits"] == 0
        and tower_rows[2]["t_values"] == [-2, -1, 0, 1, 2, 3, 4, 5])

    # ----------------------------------------------------------- conclusions
    failed = sorted(k for k, v in checks.items() if not v)
    discrepancies.extend(
        {"kind": "failed_check", "check": k} for k in failed)
    if cpj_bad:
        discrepancies.append({"kind": "class_power_map_mismatch",
                              "details": cpj_bad[:20]})
    if rule_bad:
        discrepancies.append({"kind": "g51_g52_rule_mismatch",
                              "details": rule_bad[:20]})
    if trace_bad or cycle_bad or splitting_bad:
        discrepancies.append({"kind": "literal_power_class_mismatch",
                              "trace": trace_bad[:10],
                              "cycle": cycle_bad[:10],
                              "splitting": splitting_bad[:10]})
    if row_bad51 or row_bad52:
        discrepancies.append({"kind": "target_row_mismatch",
                              "q51": row_bad51[:20],
                              "q52": row_bad52[:20]})
    if source_map_mismatch:
        discrepancies.append({"kind": "field_mapping_mismatch",
                              "details": source_map_mismatch[:20]})
    if row_mismatches:
        discrepancies.append({"kind": "tower_row_mismatch",
                              "details": row_mismatches[:20]})
    if bounds_bad:
        discrepancies.append({"kind": "tower_bounds_source_mismatch",
                              "details": bounds_bad[:20]})
    if closure_bad:
        discrepancies.append({"kind": "tower_closure_invalid",
                              "details": closure_bad[:10]})
    if inherited_bad:
        discrepancies.append({"kind": "tower_closureless_bound_not_subfield_inherited",
                              "details": inherited_bad[:20]})
    if f8prof and len(f8prof) != 30:
        discrepancies.append({"kind": "f8_profiles_not_30",
                              "n": len(f8prof)})

    # Notes that are not refutations but matter for reading the result.
    concerns.append(
        "The partition equalities are numerical coincidences of the power "
        "maps, not consequences of field inclusion: F2097152=F_{2^21} is "
        "not a subfield of F_{2^51} (21 does not divide 51), nor is "
        "F17592186044416=F_{2^44} a subfield of F_{2^52} (44 does not "
        "divide 52).  They were verified literally via g^21, g^44, g^51, "
        "g^52.")
    concerns.append(
        "For F4 the relevant containment criterion is degree 2 | 52, not "
        "4 | 52 (4 is the field size, its F2-degree is 2).  F4 is indeed a "
        "subfield of F_{2^52}; F8 (degree 3) is a subfield of F_{2^51} "
        "because 3 | 51.  The other stated subfields are correct: "
        "17 | 51, 13 | 52, 26 | 52.")
    concerns.append(
        "N_Fq in this tower is the number of isomorphism classes among the "
        "base changes of the 36 F2-forms, not the number of all cubic "
        "surfaces over F_q.  The upper bounds 30 and 25 come from the F8 "
        "and F4 isomorphism classes of those base changes.")
    concerns.append(
        "The F8 upper bound uses F8 (3 | 51); F131072 (17 | 51) is another "
        "subfield but its isomorphism classes are not stored.  For F_{2^52}, "
        "F8192 (13 | 52) and F67108864 (26 | 52) are also subfields whose "
        "closures are not stored; F4 gives the recorded 25.  No stored "
        "closure is invalid, and the other upper bounds were checked to be "
        "subfield-inherited (or explicit closures).")

    out = {
        "purpose": "Independent verification of K2995 F_2 -> F_{2^51} and "
                   "F_{2^52} geometry and the extended K2977 52-row tower "
                   "summary.",
        "verdict": ("AGREES: all %d checks pass; no discrepancies found"
                    % len(checks)) if not discrepancies else
                   ("DISCREPANCIES: %d failed check(s)" % len(discrepancies)),
        "agrees": not discrepancies,
        "n_checks": len(checks),
        "n_failed_checks": len(failed),
        "failed_checks": failed,
        "discrepancies": discrepancies,
        "concerns": concerns,
        "runtime_seconds": round(time.time() - t0, 1),
        "w_e6": {
            "group_order": len(group),
            "n_classes": len(buckets),
            "class_sizes": {c: buckets[c] for c in labels},
            "identity_is_C1": elem_label.get(ident) == "C1",
            "order_mod_51_set": mod51,
            "order_mod_52_set": mod52,
            "all25_g7_eq_g": checks["all25_g7_eq_g"],
            "all25_g14_eq_g2": checks["all25_g14_eq_g2"],
            "class_power_map_json_matches_literal_k1_6":
                checks["class_power_map_json_matches_literal_powers_k1_6"],
            "power_table_all_25_classes": power_rows,
        },
        "f2251799813685248": {
            "q": Q51, "exponent": 51,
            "is_2_pow_51": Q51 == (1 << 51),
            "frobenius_classes": {
                "n": len(blocks51),
                "sizes": {k: len(v) for k, v in blocks51.items()},
                "class_to_reps": blocks51,
            },
            "partition_equals_f2097152":
                checks["q51_partition_equals_f2097152"],
            "partition_equals_f2097152_flag":
                checks["q51_partition_equals_f2097152_flag"],
            "f2097152_partition_independently_from_g21":
                blocks209,
            "point_summary": point_summary["q51"],
            "point_count_histogram": {str(k): v for k, v in
                                      Counter(
                                          Q51 * Q51 + 1 + Q51
                                          * pc[map51[r]]["trace"]
                                          for r in reps).items()},
            "line_count_histogram": j51["line_count_histogram"],
            "closure": {
                "n_components": val51["n_components"],
                "valid_partition_inside_frob_classes": (
                    val51["cover_ok"]
                    and val51["each_component_inside_one_frobenius_class"]),
                "components": comp51,
                "equals_f8_tangent_profile_classes":
                    checks["q51_closure_equals_f8_tangent_profile_classes"],
                "source": "F8-isomorphism classes (F8 subset F_{2^51}, 3|51)",
            },
            "bounds": {
                "lower": 12, "upper": 30,
                "lower_reason": "# nonzero F_{2^51}-Frobenius classes among "
                                "the 36 F2 orbits",
                "upper_reason": "F8-isomorphism classes persist under "
                                "F8 subset F_{2^51}; 30 F8 classes",
            },
            "subfields_present": {
                "F2": True, "F8": 51 % 3 == 0,
                "F131072": 51 % 17 == 0 and (1 << 17) == 131072,
            },
            "not_subfields": {
                "F4": 51 % 2 != 0,
                "F2097152": 51 % 21 != 0,
            },
            "n27_orbits": point_summary["q51"]["n_27_line_orbits"],
        },
        "f4503599627370496": {
            "q": Q52, "exponent": 52,
            "is_2_pow_52": Q52 == (1 << 52),
            "frobenius_classes": {
                "n": len(blocks52),
                "sizes": {k: len(v) for k, v in blocks52.items()},
                "class_to_reps": blocks52,
            },
            "partition_equals_f17592186044416":
                checks["q52_partition_equals_f17592186044416"],
            "partition_equals_f17592186044416_flag":
                checks["q52_partition_equals_f17592186044416_flag"],
            "f17592186044416_partition_independently_from_g44":
                blocks1759,
            "point_summary": point_summary["q52"],
            "point_count_histogram": {str(k): v for k, v in
                                      Counter(
                                          Q52 * Q52 + 1 + Q52
                                          * pc[map52[r]]["trace"]
                                          for r in reps).items()},
            "line_count_histogram": j52["line_count_histogram"],
            "closure": {
                "n_components": val52["n_components"],
                "valid_partition_inside_frob_classes": (
                    val52["cover_ok"]
                    and val52["each_component_inside_one_frobenius_class"]),
                "components": comp52,
                "equals_f4_isomorphism_classes":
                    checks["q52_closure_equals_f4_isomorphism_classes"],
                "source": "F4-isomorphism classes (F4 subset F_{2^52}, 2|52)",
            },
            "bounds": {
                "lower": 7, "upper": 25,
                "lower_reason": "# nonzero F_{2^52}-Frobenius classes among "
                                "the 36 F2 orbits",
                "upper_reason": "F4-isomorphism classes persist under "
                                "F4 subset F_{2^52}; 25 F4 classes",
            },
            "subfields_present": {
                "F2": True, "F4": 52 % 2 == 0,
                "F8192": 52 % 13 == 0 and (1 << 13) == 8192,
                "F67108864": 52 % 26 == 0 and (1 << 26) == 67108864,
            },
            "not_subfields": {
                "F8": 52 % 3 != 0,
                "F17592186044416": 52 % 44 != 0,
            },
            "n27_orbits": point_summary["q52"]["n_27_line_orbits"],
        },
        "closure_source_audit": {
            "f8": {
                "n_rows": len(f8geo["rows"]),
                "n_distinct_tangent_profiles": len(f8prof),
                "collision_groups": f8_collisions,
                "n_iso_classes": f8iso["n_f8_isomorphism_classes"],
                "profile_complete_for_these_classes":
                    f8iso["profile_complete_for_these_classes"],
                "merged_groups": f8_iso_merged,
            },
            "f4": {
                "n_rows": len(f4geo["rows"]),
                "n_distinct_tangent_profiles": len(f4prof),
                "tangent_profile_collisions": f4_collisions,
                "n_iso_classes": f4iso["n_f4_isomorphism_classes"],
                "unmerged_profile_collisions":
                    f4iso["unmerged_profile_collisions"],
                "resolution_checks": f4iso["checks"],
                "iso_classes": f4_components,
            },
        },
        "tower_summary": {
            "n_rows": len(tower["rows"]),
            "q_values": tower["q_values"],
            "row_mismatches": row_mismatches,
            "same_partition_groups": groups,
            "same_partition_groups_match": (
                checks["tower_same_partition_groups_recomputed"]),
            "same_partition_groups_equal_round46_claim": (
                checks["tower_same_partition_groups_equal_round46_claim"]),
            "bounds_audit": {
                "closure_fields": sorted(closure_counts),
                "closure_counts": {str(q): closure_counts[q]
                                   for q in sorted(closure_counts)},
                "no_closure_fields": sorted(no_closure),
                "closureless_upper_bounds_are_subfield_inherited":
                    checks[
                        "tower_stored_closureless_bounds_are_subfield_inherited"],
                "all_stored_closures_valid":
                    checks[
                        "tower_all_stored_closures_are_valid_partitions_inside_frob_blocks"],
            },
            "small_q_exact_sources": {str(q): exact_sources[q]
                                      for q in sorted(exact_sources)},
            "small_q_frobenius_block_counts": {
                str(q): len(blocks_from_map(maps[q]))
                for q in (2, 4, 8, 16, 32, 64)},
            "all_52_field_maps_match_group_powers":
                checks["all_52_field_class_maps_match_literal_group_powers"],
        },
        "checks": checks,
    }
    with open(os.path.join(
            OUT,
            "verify_f2251799813685248_f4503599627370496_geometry.json"),
            "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("verdict:", out["verdict"])
    print("checks:", len(checks), "failed:", len(failed))
    if failed:
        print("FAILED:", failed)
    print("q51 classes:", len(blocks51),
          "closure:", val51["n_components"])
    print("q52 classes:", len(blocks52),
          "closure:", val52["n_components"])
    print("tower rows:", len(tower["rows"]),
          "groups match:", checks["tower_same_partition_groups_recomputed"])
    print("runtime:", out["runtime_seconds"], "s")
    return out


if __name__ == "__main__":
    main()
