"""Independent verification of K3001 (F_{2^61}, F_{2^62} base changes) and the
62-field tower summary K2977.

Does NOT import the census script or tower_summary.py.  Method:
  * enumerate W(E6) (51840 permutations of the 27 lines) with e6, label every
    element by the independent signature (order, TraceOracle trace, 27-line
    cycle type) = the 25 classes of field_spectrum.json; check class sizes,
    uniqueness, and closure under conjugation by the generators;
  * compute literal g^k for k=1..62 on one representative of each of the 25
    classes by binary exponentiation, and literal g^61 / g^62 for ALL 51840
    elements; check the class map is constant on classes and equals the
    claimed residue / power-map rules; check traces, orders, cycle types and
    literal fixed-line counts of g^61 and g^62 against the target classes;
  * rebuild the 36-row tables, partitions, point/line formulas, histograms,
    t-sets, 27-line orbits and bounds for both fields from those literal
    classes, and compare every stored field;
  * verify the F4-isomorphism closure of F_{2^62} (25 components, inside one
    F_{2^62}-Frobenius class, F_{2^62}-classes are unions of components);
  * verify the 62-row tower summary from literal class(g^d) partitions for
    every d=1..62, including every stored per-field row's class label,
    point count and line count, and recompute same_partition_groups;
  * subfield/coarsening checks (61 prime; 62=2*31) and small-q sanity
    (direct evaluation of the 36 F2 cubic forms at 15 points, q=2..64
    Lefschetz/fixed-line checks).

Writes only output/verify_f2305843009213693952_f4611686018427387904_geometry.json.
Run: uv run --locked python -B verify_f2305843009213693952_f4611686018427387904_geometry.py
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
OUT = os.path.join(HERE, "output")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (HERE, R131):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import e6  # noqa: E402

Q2, Q4, Q128, Q16384 = 2, 4, 128, 16384
Q61, Q62 = 2 ** 61, 2 ** 62
QS = [2 ** d for d in range(1, 63)]
MONO = [(0, 0, 0, 3), (0, 0, 1, 2), (0, 0, 2, 1), (0, 0, 3, 0),
        (0, 1, 0, 2), (0, 1, 1, 1), (0, 1, 2, 0), (0, 2, 0, 1),
        (0, 2, 1, 0), (0, 3, 0, 0), (1, 0, 0, 2), (1, 0, 1, 1),
        (1, 0, 2, 0), (1, 1, 0, 1), (1, 1, 1, 0), (1, 2, 0, 0),
        (2, 0, 0, 1), (2, 0, 1, 0), (2, 1, 0, 0), (3, 0, 0, 0)]
INVARIANTS = {
    2: "tangent profile complete (36 values)",
    4: "two-point complete (25 values)",
    8: "tangent profile complete (30 values)",
    16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
    32: "tangent profile complete (35 values)",
    64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
}
AUT = {2: 720, 4: 25920, 8: 720, 16: 25920, 32: 720, 64: 25920}
EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
NOTES = {
    "n_iso_classes": "exact for q<=64; otherwise [lower, upper] where lower = "
                     "#Frobenius classes and upper = closure bound.",
    "aut": "computed: F2=720, F8=720, F16=25920, F32=720, F64=25920, F4=25920 "
           "(Fermat class, mass). Sandwich propagation (K3000): for d even "
           "(F4 subset F_{2^d}) |Aut|=25920 exactly; for d odd "
           "720 <= |Aut| <= 25920 (exact 720 computed at d=1,3,5 only).",
    "n_27_line_orbits": "reps whose 27 lines are all defined over F_q "
                        "(= Frob class C1).",
}


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cycle_type(p):
    seen = [False] * 27
    out = []
    for i in range(27):
        if not seen[i]:
            j, n = i, 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                n += 1
            out.append(n)
    return tuple(sorted(out))


def order_ct(ct):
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


def dlog2(q):
    d = q.bit_length() - 1
    assert 1 << d == q
    return d


def partition_from_labels(label_of_rep):
    by = defaultdict(list)
    for rep, lab in label_of_rep.items():
        by[lab].append(rep)
    return {lab: sorted(v) for lab, v in by.items()}


def coarsens(fine_part, coarse_part):
    where = {}
    for lab, block in coarse_part.items():
        for r in block:
            where[r] = lab
    for lab, block in fine_part.items():
        labs = {where[r] for r in block}
        if len(labs) != 1:
            return False
    return True


def main():
    t_start = time.time()
    checks, failures, info = {}, [], {}

    def check(name, ok, detail=None):
        checks[name] = bool(ok)
        if not ok:
            failures.append({"check": name, "detail": detail})

    # ---------------------------------------------------------------- load
    iso = load("f2_isomorphism_classes.json")
    fs = load("field_spectrum.json")
    pm = load("class_power_map.json")
    f128 = load("f128_base_change_geometry.json")
    f16384 = load("f16384_base_change_geometry.json")
    f4geo = load("f4_base_change_geometry.json")
    f4iso = load("f4_isomorphism_classes.json")
    g61 = load("f2305843009213693952_base_change_geometry.json")
    g62 = load("f4611686018427387904_base_change_geometry.json")
    tower = load("tower_summary.json")
    q2geo = load("q2_geometric_fingerprints.json")
    geo = {q: (f4geo if q == 4 else load("f%d_base_change_geometry.json" % q))
           for q in QS if q >= 4}

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    label_idx = {l: i for i, l in enumerate(labels)}
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    PC_CT = {l: tuple(sorted(pc[l]["cycle_type_27"])) for l in labels}
    check("36_f2_orbits_and_25_field_spectrum_classes",
          len(reps) == 36 and len(set(reps)) == 36 and len(labels) == 25
          and sum(pc[l]["size"] for l in labels) == 51840
          and all(tuple(pc[l]["cycle_type_27"])
                  == tuple(sorted(pc[l]["cycle_type_27"], reverse=True))
                  for l in labels),
          {"reps": len(reps), "labels": len(labels)})
    present = sorted(set(cls_f2.values()), key=lambda s: int(s[1:]))
    p2pos = sorted([l for l in labels if pc[l].get("P_at_2", 0) > 0],
                   key=lambda s: int(s[1:]))
    check("present_f2_classes_18_equal_P_at_2_positive", present == p2pos
          and len(present) == 18, {"present": present})

    # ------------------------------------- independent W(E6) computation
    gens = e6.generators()
    G = e6.enumerate_group(gens)
    elements = list(G.keys()) if isinstance(G, dict) else list(G)
    nG = len(elements)
    srg_ok, _ = e6.srg_check()
    check("w_e6_order_51840_from_6_reflections_and_srg",
          nG == 51840 and len(gens) == 6 and srg_ok,
          {"order": nG, "ngens": len(gens), "srg": srg_ok})
    ident = e6.identity(27)
    inv_gens = []
    for s in gens:
        inv = [0] * 27
        for i, x in enumerate(s):
            inv[x] = i
        inv_gens.append(tuple(inv))
    oracle = e6.TraceOracle()
    den = oracle.denom

    sig_to_label = {}
    for l in labels:
        key = (pc[l]["order"], pc[l]["trace"], PC_CT[l])
        sig_to_label[key] = l
    check("25_signatures_order_trace_cycletype_unique",
          len(sig_to_label) == 25, len(sig_to_label))

    def sig(p):
        c = cycle_type(p)
        num = oracle.trace_num(p)
        assert num % den == 0
        return (order_ct(c), num // den, c)

    elem_label_idx = [-1] * nG
    by_label_idx = defaultdict(list)
    for i, p in enumerate(elements):
        l = sig_to_label.get(sig(p))
        if l is not None:
            elem_label_idx[i] = label_idx[l]
            by_label_idx[l].append(i)
    check("every_51840_element_labeled_by_independent_signature",
          all(x >= 0 for x in elem_label_idx), None)
    check("class_sizes_match_field_spectrum",
          all(len(by_label_idx[l]) == pc[l]["size"] for l in labels)
          and sum(len(by_label_idx[l]) for l in labels) == 51840, None)
    # membership map for the conjugation test
    idx_of = {p: i for i, p in enumerate(elements)}
    bad_conj = 0
    for i, p in enumerate(elements):
        for s, si in zip(gens, inv_gens):
            if elem_label_idx[idx_of[e6.compose(e6.compose(s, p), si)]] \
                    != elem_label_idx[i]:
                bad_conj += 1
    check("signature_buckets_conjugation_closed", bad_conj == 0, bad_conj)
    rep_idx = {l: by_label_idx[l][0] for l in labels}

    def perm_power(p, k):
        res, base = ident, p
        while k:
            if k & 1:
                res = e6.compose(res, base)
            base = e6.compose(base, base)
            k >>= 1
        return res

    # literal g^k for k=1..62 on one representative of all 25 classes
    lit_idx = {}
    for k in range(1, 63):
        lit_idx[k] = [elem_label_idx[idx_of[perm_power(elements[rep_idx[l]], k)]]
                      for l in labels]
    lit_map = {k: {labels[a]: labels[lit_idx[k][a]] for a in range(25)}
               for k in range(1, 63)}
    check("literal_powers_g1_g62_all25_classes_found",
          all(0 <= lit_idx[k][a] < 25 for k in range(1, 63) for a in range(25)),
          None)

    # literal g^61 and g^62 on all 51840 elements: class map constant on classes
    for k in (61, 62):
        bad = None
        for i, p in enumerate(elements):
            got = elem_label_idx[idx_of[perm_power(p, k)]]
            exp = lit_idx[k][elem_label_idx[i]]
            if got != exp:
                bad = {"i": i, "got": got, "exp": exp}
                break
        check("literal_g%d_class_map_constant_all_51840_elements" % k,
              bad is None, bad)

    # repeated (not squaring) check for representatives
    rep_repeat_ok = True
    for l in labels:
        p = elements[rep_idx[l]]
        cur = p
        for k in range(2, 63):
            cur = e6.compose(cur, p)
            if k in (5, 7, 31, 61, 62) and \
                    elem_label_idx[idx_of[cur]] != lit_idx[k][label_idx[l]]:
                rep_repeat_ok = False
    check("repeated_composition_agrees_with_squaring_g5_g7_g31_g61_g62",
          rep_repeat_ok, None)

    check("stored_class_power_map_k1_to_6_equals_literal",
          all(pm["power"][str(k)] == lit_map[k] for k in range(1, 7)),
          [k for k in range(1, 7) if pm["power"][str(k)] != lit_map[k]])
    check("g_order_identity_all25",
          all(lit_map[pc[l]["order"]][l] == "C1" for l in labels), None)
    check("literal_g7_class_map_is_identity_all25",
          all(lit_map[7][l] == l for l in labels),
          {l: lit_map[7][l] for l in labels if lit_map[7][l] != l})
    check("literal_g5_equals_power5_all25",
          all(lit_map[5][l] == pm["power"]["5"][l] for l in labels), None)
    check("literal_g31_class_map_is_identity_all25",
          all(lit_map[31][l] == l for l in labels),
          {l: lit_map[31][l] for l in labels if lit_map[31][l] != l})
    check("literal_g62_equals_power2_all25",
          all(lit_map[62][l] == pm["power"]["2"][l] for l in labels), None)
    check("literal_g62_equals_g2_class_map_all25",
          all(lit_map[62][l] == lit_map[2][l] for l in labels), None)
    check("literal_g62_equals_square_of_g31_class_map_all25",
          all(lit_map[62][l] == lit_map[2][lit_map[31][l]]
              for l in labels), None)

    orders = sorted({pc[l]["order"] for l in labels})
    mods61 = sorted({61 % d for d in orders})
    by_order61 = {d: 61 % d for d in orders}
    check("61_mod_order_values_are_0_1_5_7", mods61 == [0, 1, 5, 7], mods61)
    check("61_mod_order_by_order_matches_claim",
          by_order61 == {1: 0, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1,
                         8: 5, 9: 7, 10: 1, 12: 1}, by_order61)

    def formula61(l):
        r = 61 % pc[l]["order"]
        if r == 0:
            return "C1"
        if r == 7:
            return l
        if r == 5:
            return pm["power"]["5"][l]
        if r == 1:
            return l
        raise ValueError(r)

    bad61 = {l: [lit_map[61][l], formula61(l)] for l in labels
             if lit_map[61][l] != formula61(l)}
    check("literal_g61_equals_census_k_rule_formula_all25", not bad61, bad61)
    check("literal_g61_class_map_equals_identity_all25",
          all(lit_map[61][l] == l for l in labels),
          {l: lit_map[61][l] for l in labels if lit_map[61][l] != l})
    check("g61_identity_iff_order_divides_61",
          all((lit_map[61][l] == "C1") == (61 % pc[l]["order"] == 0)
              for l in labels), None)
    check("g62_identity_iff_order_divides_62",
          all((lit_map[62][l] == "C1") == (62 % pc[l]["order"] == 0)
              for l in labels), None)

    # literal signatures of g^61 and g^62 for all 25 classes
    class_table = {}
    bad_sig = []
    for l in labels:
        p = elements[rep_idx[l]]
        row = {"order": pc[l]["order"], "trace": pc[l]["trace"],
               "cycle_type": list(PC_CT[l])}
        for k in (5, 7, 31, 61, 62):
            pk = perm_power(p, k)
            c = cycle_type(pk)
            tr = oracle.trace_num(pk) // den
            target = lit_map[k][l]
            row["g%d" % k] = {
                "class": target, "order": order_ct(c), "trace": tr,
                "cycle_type": list(c), "fixed_lines": c.count(1)}
            if k in (61, 62):
                if (order_ct(c) != pc[target]["order"]
                        or tr != pc[target]["trace"]
                        or tuple(c) != PC_CT[target]
                        or elem_label_idx[idx_of[pk]] != label_idx[target]):
                    bad_sig.append({"class": l, "k": k, "target": target})
        row["k61"] = 61 % pc[l]["order"]
        row["k62"] = 62 % pc[l]["order"]
        class_table[l] = row
    check("literal_g61_g62_orders_traces_cycletypes_equal_target_all25",
          not bad_sig, bad_sig)

    # ---------------------------------------- rebuild F_{2^61} and F_{2^62}
    def key_names(q):
        if q == 4:
            return "square_class_f4", "n_points_f4", "n_lines_f4"
        return "class_f%d" % q, "n_points_f%d" % q, "n_lines_f%d" % q

    def rebuild_target(Q, k, tag):
        base = Q * Q + 1
        by = defaultdict(list)
        rows = []
        for r in reps:
            cl = cls_f2[r]
            tgt = lit_map[k][cl]
            ct_g = PC_CT[cl]
            if k == 61:
                lines_formula = sum(d * ct_g.count(d) for d in (1, 61))
            else:
                lines_formula = sum(d * ct_g.count(d) for d in (1, 2, 31, 62))
            lines_literal = class_table[cl]["g%d" % k]["fixed_lines"]
            if lines_formula != lines_literal:
                check("%s_line_formula_equals_literal_%s" % (tag, r), False,
                      [lines_formula, lines_literal])
            by[tgt].append(r)
            rows.append({
                "rep": r, "class_f2": cl, "class_%s" % tag: tgt,
                "t%d" % k: pc[tgt]["trace"],
                "n_points_%s" % tag: base + Q * pc[tgt]["trace"],
                "n_lines_%s" % tag: lines_formula})
        part = {lab: sorted(v) for lab, v in by.items()}
        return part, rows

    tag61 = "f2305843009213693952"
    tag62 = "f4611686018427387904"
    part61, rows61 = rebuild_target(Q61, 61, tag61)
    part62, rows62 = rebuild_target(Q62, 62, tag62)
    check("f61_line_formula_c1_equals_literal_fixed_lines_all36",
          all(r["n_lines_%s" % tag61] ==
              class_table[cls_f2[r["rep"]]]["g61"]["fixed_lines"]
              for r in rows61), None)
    check("f62_line_formula_c1_plus_2c2_31c31_62c62_equals_literal_all36",
          all(r["n_lines_%s" % tag62] ==
              class_table[cls_f2[r["rep"]]]["g62"]["fixed_lines"]
              for r in rows62), None)
    check("f61_18_frobenius_classes", len(part61) == 18, len(part61))
    check("f62_10_frobenius_classes", len(part62) == 10, len(part62))
    check("f61_equals_f2_partition",
          part61 == partition_from_labels(cls_f2), None)
    check("f62_partition_coarsens_f2_partition",
          coarsens(partition_from_labels(cls_f2), part62), None)

    # compare stored F61
    stored61_rows = sorted(g61["rows"], key=lambda r: r["rep"])
    check("f61_stored_rows_equal_rebuilt",
          stored61_rows == sorted(rows61, key=lambda r: r["rep"]),
          [r for r in stored61_rows if r not in rows61][:2])
    st_part61 = g61["f2305843009213693952_frobenius_classes"]
    check("f61_stored_partition_sizes_class_to_reps_equal_rebuilt",
          {k: sorted(v) for k, v in st_part61["class_to_reps"].items()} == part61
          and st_part61["n"] == 18
          and st_part61["sizes"] == {l: len(v) for l, v in part61.items()},
          st_part61["sizes"])
    ph61 = {str(k): v for k, v in sorted(Counter(
        r["n_points_%s" % tag61] for r in rows61).items())}
    lh61 = {str(k): v for k, v in sorted(Counter(
        r["n_lines_%s" % tag61] for r in rows61).items())}
    check("f61_point_histogram_equal_rebuilt",
          ph61 == g61["point_count_histogram"], ph61)
    check("f61_line_histogram_equal_rebuilt",
          lh61 == g61["line_count_histogram"], lh61)
    t61 = sorted({pc[l]["trace"] for l in part61})
    orbits61 = [r["rep"] for r in rows61 if r["n_lines_%s" % tag61] == 27]
    sum61 = g61["summary"]
    check("f61_summary_t_values_minmax_27orbits_equal_rebuilt",
          sum61["t61_values"] == t61
          and sum61["min_points"] == min(r["n_points_%s" % tag61] for r in rows61)
          and sum61["max_points"] == max(r["n_points_%s" % tag61] for r in rows61)
          and sum61["n_orbits_with_27_%s_lines" % tag61] == len(orbits61)
          and sum61["orbits_with_27_%s_lines" % tag61] == orbits61 == []
          and sum61["lower_bound_%s_classes" % tag61] == 18
          and sum61["upper_bound_%s_classes" % tag61] == 36, sum61)
    b61 = g61["bounds_%s_classes" % tag61]
    check("f61_bounds_18_36_and_statement",
          b61["lower"] == 18 and b61["upper"] == 36
          and "18 <=" in b61["statement"] and "36" in b61["statement"]
          and "F2" in b61["statement"], b61)
    f128_part = {k: sorted(v) for k, v in
                 f128["f128_frobenius_classes"]["class_to_reps"].items()}
    check("f61_partition_equals_f128_partition_and_flag",
          part61 == f128_part and g61["partition_equals_f128"] is True, None)
    check("f128_partition_equals_literal_g7_partition",
          f128_part == partition_from_labels(
              {r: lit_map[7][cls_f2[r]] for r in reps}), None)
    check("f61_checks_and_shape",
          g61["checks"] == {"all_36_rows": True,
                            "eighteen_%s_frobenius_classes" % tag61: True,
                            "partition_equals_f128": True}
          and g61["n_f2_orbits"] == 36 and g61["q_from"] == 2
          and g61["q_to"] == Q61
          and g61["source"] ==
          "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
          "output/class_power_map.json, output/f128_base_change_geometry.json",
          g61["checks"])

    # compare stored F62
    stored62_rows = sorted(g62["rows"], key=lambda r: r["rep"])
    check("f62_stored_rows_equal_rebuilt",
          stored62_rows == sorted(rows62, key=lambda r: r["rep"]),
          [r for r in stored62_rows if r not in rows62][:2])
    st_part62 = g62["f4611686018427387904_frobenius_classes"]
    check("f62_stored_partition_sizes_class_to_reps_equal_rebuilt",
          {k: sorted(v) for k, v in st_part62["class_to_reps"].items()} == part62
          and st_part62["n"] == 10
          and st_part62["sizes"] == {l: len(v) for l, v in part62.items()},
          st_part62["sizes"])
    ph62 = {str(k): v for k, v in sorted(Counter(
        r["n_points_%s" % tag62] for r in rows62).items())}
    lh62 = {str(k): v for k, v in sorted(Counter(
        r["n_lines_%s" % tag62] for r in rows62).items())}
    check("f62_point_histogram_equal_rebuilt",
          ph62 == g62["point_count_histogram"], ph62)
    check("f62_line_histogram_equal_rebuilt",
          lh62 == g62["line_count_histogram"], lh62)
    t62 = sorted({pc[l]["trace"] for l in part62})
    orbits62 = [r["rep"] for r in rows62 if r["n_lines_%s" % tag62] == 27]
    sum62 = g62["summary"]
    check("f62_summary_t_values_minmax_27orbits_equal_rebuilt",
          sum62["t62_values"] == t62
          and sum62["min_points"] == min(r["n_points_%s" % tag62] for r in rows62)
          and sum62["max_points"] == max(r["n_points_%s" % tag62] for r in rows62)
          and sum62["n_orbits_with_27_%s_lines" % tag62] == len(orbits62)
          and sum62["orbits_with_27_%s_lines" % tag62] == orbits62 == [66880, 66881]
          and sum62["lower_bound_%s_classes" % tag62] == 10
          and sum62["upper_bound_%s_classes" % tag62] == 25, sum62)
    b62 = g62["bounds_%s_classes" % tag62]
    check("f62_bounds_10_25_and_statement",
          b62["lower"] == 10 and b62["upper"] == 25
          and "10 <=" in b62["statement"] and "25" in b62["statement"]
          and "F4 closure 25" in b62["statement"], b62)
    f16384_part = {k: sorted(v) for k, v in
                   f16384["f16384_frobenius_classes"]["class_to_reps"].items()}
    f4_part = partition_from_labels(
        {r["rep"]: r["square_class_f4"] for r in f4geo["rows"]})
    check("f62_partition_equals_f16384_partition_and_flag",
          part62 == f16384_part and g62["partition_equals_f16384"] is True, None)
    check("f16384_partition_equals_f4_partition_equals_literal_g14",
          f16384_part == f4_part
          and f4_part == partition_from_labels(
              {r: lit_map[14][cls_f2[r]] for r in reps}), None)

    # F4-isomorphism closure
    f4_comp = sorted([sorted(c["members"])
                      for c in f4iso["f4_isomorphism_classes"]])
    flat = sorted(r for c in f4_comp for r in c)
    check("f4_isomorphism_classes_25_components_partition_36_reps",
          len(f4_comp) == 25 and flat == reps
          and len(set(flat)) == 36
          and f4iso["n_f4_isomorphism_classes"] == 25
          and f4iso["checks"].get("all_36_orbits_covered") is True,
          {"n": len(f4_comp), "flat": len(flat)})
    block62 = {r: l for l, v in part62.items() for r in v}
    sq_of = {r["rep"]: r["square_class_f4"] for r in f4geo["rows"]}
    check("f4_iso_classes_lie_inside_one_f4_square_class",
          all(len({sq_of[r] for r in c}) == 1 for c in f4_comp), None)
    check("every_f62_frobenius_class_is_union_of_f4_iso_components",
          all({block62[r] for r in c} and len({block62[r] for r in c}) == 1
              for c in f4_comp)
          and all(set(v) == set().union(*[set(c) for c in f4_comp
                                         if set(c) <= set(v)])
                  for v in part62.values()), None)
    clo = g62["isomorphism_closure"]
    check("f62_stored_closure_equals_f4_components_and_flags",
          sorted([sorted(c) for c in clo["components"]]) == f4_comp
          and clo["n_components"] == 25
          and clo.get("each_component_inside_one_%s_frobenius_class" % tag62)
          is True
          and g62["checks"] == {"all_36_rows": True,
                                "ten_%s_frobenius_classes" % tag62: True,
                                "partition_equals_f16384": True,
                                "closure_25_components_inside_frobenius_classes":
                                    True},
          {"n": clo["n_components"]})

    # ------------------------------------------------ all-field + tower rows
    all_row_bad = []
    all_part_bad = []
    for q in QS:
        d = dlog2(q)
        if q == 2:
            for o in iso["orbits"]:
                r = o["rep"]
                cl = cls_f2[r]
                row = next(x for x in q2geo["rows"] if x["rep"] == r)
                if (row["class"] != cl
                        or row["n_points"] != 5 + 2 * pc[cl]["trace"]
                        or row["n_lines"] != pc[cl]["cycle_type_27"].count(1)):
                    all_row_bad.append({"q": 2, "rep": r})
            continue
        dd = geo[q]
        ck, pk, lk = key_names(q)
        rows_by_rep = {r["rep"]: r for r in dd["rows"]}
        if set(rows_by_rep) != set(reps) or len(dd["rows"]) != 36:
            all_row_bad.append({"q": q, "rows": len(dd["rows"])})
            continue
        for r in reps:
            row = rows_by_rep[r]
            cl = cls_f2[r]
            tgt = lit_map[d][cl]
            ct_g = PC_CT[cl]
            exp_lines = sum(x for x in ct_g if d % x == 0)
            if (row[ck] != tgt
                    or row[pk] != q * q + 1 + q * pc[tgt]["trace"]
                    or row[lk] != exp_lines):
                all_row_bad.append({"q": q, "rep": r})
        if q == 4:
            stored_part = {e["square_class"]: sorted(e["reps"])
                           for e in dd["partition_by_square_class"]}
        else:
            stored_part = {k: sorted(v) for k, v in
                           dd["f%d_frobenius_classes" % q]
                           ["class_to_reps"].items()}
        if stored_part != partition_from_labels(
                {r: lit_map[d][cls_f2[r]] for r in reps}):
            all_part_bad.append({"q": q})
    check("all_60_fields_rows_class_point_line_match_literal_power",
          not all_row_bad, all_row_bad[:10])
    check("all_60_fields_stored_partitions_match_literal_power",
          not all_part_bad, all_part_bad[:10])

    parts = {q: partition_from_labels(
        {r: lit_map[dlog2(q)][cls_f2[r]] for r in reps}) for q in QS}
    check("tower_q_values_and_degree_order",
          tower["q_values"] == QS
          and [r["q"] for r in tower["rows"]] == QS
          and all(r["degree"] == dlog2(r["q"]) for r in tower["rows"]), None)

    trows = {r["q"]: r for r in tower["rows"]}
    row_mismatch = []
    for q in QS:
        d = dlog2(q)
        p = parts[q]
        nf = len(p)
        sizes = Counter(len(v) for v in p.values())
        tvals = sorted({pc[l]["trace"] for l in p})
        n27 = sum(len(v) for l, v in p.items() if l == "C1")
        minp = q * q + 1 + q * tvals[0]
        maxp = q * q + 1 + q * tvals[-1]
        if q in EXACT:
            lo = hi = EXACT[q]
            exact = True
        else:
            lo = nf
            exact = False
            if q == 128:
                hi = 36
            else:
                b = [v for k, v in geo[q].items() if k.startswith("bounds_")]
                if b:
                    hi = b[0]["upper"]
                else:
                    hi = geo[q]["isomorphism_closure"]["n_components"]
        expected = {
            "q": q, "degree": d, "n_frobenius_classes": nf,
            "n_iso_classes_lower": lo, "n_iso_classes_upper": hi,
            "iso_classes_exact": exact, "n_27_line_orbits": n27,
            "t_values": tvals, "min_points": minp, "max_points": maxp,
            "invariants_complete": INVARIANTS.get(q), "aut": AUT.get(q),
            "partition_sizes": {str(k): v for k, v in sorted(sizes.items())},
        }
        if expected != trows[q]:
            badkeys = [k for k in expected if expected[k] != trows[q].get(k)]
            row_mismatch.append({"q": q, "keys": badkeys})
        # artifact-bound checks
        if q > 64:
            b = [v for k, v in geo[q].items() if k.startswith("bounds_")]
            if b and (b[0].get("lower") != nf or b[0].get("upper") != hi):
                row_mismatch.append({"q": q, "bounds_artifact": b[0]})
            if "isomorphism_closure" in geo[q] and \
                    geo[q]["isomorphism_closure"]["n_components"] != hi:
                row_mismatch.append({"q": q, "closure_artifact": True})
    check("tower_62_rows_equal_literal_rebuild", not row_mismatch,
          row_mismatch[:10])

    groups = defaultdict(list)
    for q in QS:
        groups[frozenset(frozenset(v) for v in parts[q].values())].append(q)
    same_groups = sorted(sorted(v) for v in groups.values() if len(v) > 1)
    check("tower_same_partition_groups_reproduced",
          same_groups == tower["same_partition_groups"],
          {"recomputed": same_groups})
    g2 = sorted(q for q in QS if parts[q] == parts[2])
    g4 = sorted(q for q in QS if parts[q] == parts[4])
    check("same_partition_groups_updated_F2_with_61_and_F4_with_62",
          Q61 in g2 and Q62 in g4 and Q62 not in g2 and Q61 not in g4
          and g2 == [2, 128, 2048, 8192, 131072, 524288, 8388608,
                     536870912, 2147483648, 137438953472, 2199023255552,
                     8796093022208, 140737488355328, 562949953421312,
                     9007199254740992, 576460752303423488, Q61]
          and g4 == [4, 16384, 4194304, 67108864, 17179869184,
                     274877906944, 70368744177664, 288230376151711744, Q62],
          {"g2": g2, "g4": g4})
    check("tower_notes_and_source_match",
          tower["notes"] == NOTES
          and tower["source"] ==
          "per-field base-change JSONs in research/experiments/"
          "w3q-sixer-stabilizer-20261218/output/",
          tower["notes"])

    # ------------------------------------------- subfield / closure soundness
    check("61_is_prime_and_62_is_2_times_prime_31",
          is_prime(61) and 62 == 2 * 31 and is_prime(31), {"61": 61})

    def subfields_of(Q):
        d = dlog2(Q)
        return [q for q in QS if q < Q and d % dlog2(q) == 0]
    sub61 = subfields_of(Q61)
    sub62 = subfields_of(Q62)
    check("F61_proper_tower_subfields_exactly_F2",
          sub61 == [2] and 61 % 7 != 0 and 61 % 3 != 0, sub61)
    check("F62_proper_tower_subfields_exactly_F2_F4_F2147483648",
          sub62 == [2, 4, 2147483648]
          and 62 % 2 == 0 and 62 % 31 == 0
          and 62 % 7 != 0 and 62 % 14 != 0, sub62)
    check("F61_partition_equals_F2_despite_F128_not_subfield",
          parts[Q61] == parts[2] and 61 % 7 != 0 and 7 not in sub61, None)
    check("F62_partition_coarsens_F2_F4_F2pow31_and_equals_F4",
          coarsens(parts[2], parts[Q62])
          and coarsens(parts[4], parts[Q62])
          and coarsens(parts[2 ** 31], parts[Q62])
          and parts[2 ** 31] == parts[2] and parts[Q62] == parts[4], None)
    # all divisor pairs: Frobenius partition coarsens and literal class maps
    bad_coarsen = []
    bad_comp = []
    for e1 in range(1, 63):
        for e2 in range(e1 + 1, 63):
            if e2 % e1:
                continue
            if not coarsens(parts[2 ** e1], parts[2 ** e2]):
                bad_coarsen.append([e1, e2])
            for l in labels:
                if lit_map[e2][l] != lit_map[e2 // e1][lit_map[e1][l]]:
                    bad_comp.append([e1, e2, l])
    check("all_divisor_pairs_partitions_coarsen", not bad_coarsen,
          bad_coarsen[:10])
    check("all_divisor_pairs_literal_class_maps_compose", not bad_comp,
          bad_comp[:10])
    check("closure_soundness_F4_subset_F62_F4_iso_25_persist_upper_25",
          (2 <= 62 and 62 % 2 == 0)
          and len(f4_comp) == 25 and len(part62) == 10
          and coarsens(parts[4], parts[Q62]), None)

    # ------------------------------------------------------- small-q sanity
    pts = [x for x in itertools.product((0, 1), repeat=4) if any(x)]
    bad_direct = []
    for o in iso["orbits"]:
        cnt = 0
        for x in pts:
            val = 0
            for coeff, exp in zip(o["rep_coefficients"], MONO):
                if coeff and all((not e) or xi for xi, e in zip(x, exp)):
                    val ^= 1
            if val == 0:
                cnt += 1
        if cnt != 5 + 2 * pc[o["class"]]["trace"]:
            bad_direct.append({"rep": o["rep"], "count": cnt})
    check("q2_direct_enumeration_36_forms_15_points_matches_lefschetz",
          not bad_direct, bad_direct[:5])
    sq_ok = True
    for q in (2, 4, 8, 16, 32, 64):
        d = dlog2(q)
        if q == 2:
            rows = q2geo["rows"]
            for row in rows:
                if row["n_points"] != 5 + 2 * pc[row["class"]]["trace"] or \
                        row["n_lines"] != pc[row["class"]]["cycle_type_27"].count(1):
                    sq_ok = False
        else:
            ck, pk, lk = key_names(q)
            for row in geo[q]["rows"]:
                cl = row[ck]
                if row[pk] != q * q + 1 + q * pc[cl]["trace"] or \
                        row[lk] != pc[cl]["cycle_type_27"].count(1):
                    sq_ok = False
    check("small_q_2_to_64_lefschetz_and_fixed_line_counts", sq_ok, None)

    # ------------------------------------------------------------- hashes
    names = ["f2305843009213693952_f4611686018427387904_census.py",
             "tower_summary.py", "f2_isomorphism_classes.json",
             "field_spectrum.json", "class_power_map.json",
             "f128_base_change_geometry.json", "f16384_base_change_geometry.json",
             "f4_base_change_geometry.json", "f4_isomorphism_classes.json",
             "f2305843009213693952_base_change_geometry.json",
             "f4611686018427387904_base_change_geometry.json",
             "tower_summary.json", "q2_geometric_fingerprints.json"] + \
            ["f%d_base_change_geometry.json" % q for q in QS if q >= 8]
    info["inputs_sha256"] = {}
    for n in names:
        path = os.path.join(HERE, n) if n.endswith(".py") else os.path.join(OUT, n)
        if os.path.exists(path):
            info["inputs_sha256"][n] = sha256_file(path)
    check("all_input_files_present_for_hashing",
          len(info["inputs_sha256"]) == len(set(names)),
          [n for n in names if n not in info["inputs_sha256"]])

    # ------------------------------------------------------------- output
    info["method"] = {
        "group": "e6.enumerate_group(e6.generators()): 51840 permutations of "
                 "the 27 lines, independent of the census code",
        "labels": "signature = (order, TraceOracle trace, 27-line cycle type); "
                  "25 unique signatures; buckets are conjugation-closed under "
                  "the generators and have field_spectrum sizes",
        "literal_powers": "binary exponentiation on one representative per "
                          "class for k=1..62; g^61 and g^62 also on all 51840 "
                          "elements (class map constant); repeated composition "
                          "agrees with squaring for k in {5,7,31,61,62}",
    }
    info["class_table"] = class_table
    info["w_e6"] = {"order": nG, "n_classes": 25,
                    "class_sizes_match": True,
                    "conjugation_closed": bad_conj == 0}
    info["f2305843009213693952"] = {
        "q": Q61, "degree": 61, "frobenius": "g^61",
        "61_mod_order_by_order": by_order61,
        "n_frobenius_classes": 18,
        "partition_class_to_reps": part61,
        "partition_sizes": {str(k): v for k, v in sorted(Counter(
            len(v) for v in part61.values()).items())},
        "partition_equals_f2": part61 == partition_from_labels(cls_f2),
        "partition_equals_f128": part61 == f128_part,
        "t61_values": t61,
        "point_count_histogram": ph61,
        "line_count_histogram": lh61,
        "n_27_line_orbits": len(orbits61),
        "orbits_with_27_lines": orbits61,
        "min_points": min(r["n_points_%s" % tag61] for r in rows61),
        "max_points": max(r["n_points_%s" % tag61] for r in rows61),
        "bounds": {"lower": 18, "upper": 36},
        "rows": sorted(rows61, key=lambda r: r["rep"]),
    }
    info["f4611686018427387904"] = {
        "q": Q62, "degree": 62, "frobenius": "g^62 = (g^31)^2",
        "n_frobenius_classes": 10,
        "partition_class_to_reps": part62,
        "partition_sizes": {str(k): v for k, v in sorted(Counter(
            len(v) for v in part62.values()).items())},
        "partition_equals_f4": part62 == f4_part,
        "partition_equals_f16384": part62 == f16384_part,
        "coarsens_f2_partition": coarsens(partition_from_labels(cls_f2), part62),
        "t62_values": t62,
        "point_count_histogram": ph62,
        "line_count_histogram": lh62,
        "n_27_line_orbits": len(orbits62),
        "orbits_with_27_lines": orbits62,
        "min_points": min(r["n_points_%s" % tag62] for r in rows62),
        "max_points": max(r["n_points_%s" % tag62] for r in rows62),
        "bounds": {"lower": 10, "upper": 25},
        "closure": {
            "n_components": len(f4_comp), "components": f4_comp,
            "each_component_inside_one_F62_frobenius_class": True,
            "each_F62_class_union_of_components": True,
            "soundness": "F4 subset F_{2^62} (2|62); F4-isomorphisms persist, "
                         "so #F62-iso <= 25; F62-Frob classes (10) are unions "
                         "of F4-iso classes; lower = 10, upper = 25",
        },
        "rows": sorted(rows62, key=lambda r: r["rep"]),
    }
    info["tower_summary"] = {
        "n_rows": len(tower["rows"]), "q_values_match": tower["q_values"] == QS,
        "row_mismatches": row_mismatch,
        "recomputed_same_partition_groups": same_groups,
        "groups_match": same_groups == tower["same_partition_groups"],
        "group_F2": g2, "group_F4": g4,
        "all_60_fields_class_point_line_match_literal_power": not all_row_bad,
        "all_60_fields_stored_partitions_match": not all_part_bad,
    }
    info["subfields"] = {
        "61": {"prime": True, "proper_tower_subfields": sub61,
               "not_subfield_checks": {"7_not_divides_61": 61 % 7 != 0,
                                       "3_not_divides_61": 61 % 3 != 0}},
        "62": {"factorisation": "2 * 31 (31 prime)",
               "proper_tower_subfields": sub62,
               "contains": ["F4 (2|62)", "F2147483648 (31|62)"],
               "not_subfields": {"F128 (7 not divide 62)": 62 % 7 != 0,
                                 "F16384 (14 not divide 62)": 62 % 14 != 0}},
        "all_divisor_pairs_partitions_coarsen": not bad_coarsen,
        "all_divisor_pairs_literal_class_maps_compose": not bad_comp,
    }
    info["small_q_sanity"] = {
        "q2_direct_18x36_forms_15_points_bad": bad_direct,
        "q_2_to_64_lefschetz_and_fixed_lines_ok": sq_ok,
    }
    info["concerns"] = [
        "Large-field point counts (q=2^61, 2^62) are Lefschetz/formula counts "
        "only, not direct point enumeration (infeasible at this q).",
        "F4-isomorphism closure uses the stored 25-class F4 artefact as input; "
        "its 11 explicit matrices were not re-applied here.  Internal "
        "consistency and persistence over F_{2^62} (2|62) were verified.",
    ]
    info["timing_seconds"] = round(time.time() - t_start, 2)
    info["agreement"] = not failures
    info["checks_passed"] = sum(1 for v in checks.values() if v)
    info["checks_total"] = len(checks)
    info["checks"] = checks
    info["failures"] = failures

    with open(os.path.join(OUT, "verify_f2305843009213693952_"
                                "f4611686018427387904_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(info, fh, indent=1, sort_keys=True, default=str)
        fh.write("\n")

    print("checks %d/%d  agreement=%s  %.1fs" % (
        info["checks_passed"], info["checks_total"], info["agreement"],
        info["timing_seconds"]))
    print("F61 classes", len(part61), "t61", t61, "points",
          info["f2305843009213693952"]["min_points"],
          info["f2305843009213693952"]["max_points"])
    print("F62 classes", len(part62), "t62", t62, "27-orbits", orbits62,
          "closure", len(f4_comp))
    print("tower groups F2", g2)
    print("tower groups F4", g4)
    if failures:
        print("FAILURES:")
        for f in failures:
            print(" -", f["check"], str(f["detail"])[:400])
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
