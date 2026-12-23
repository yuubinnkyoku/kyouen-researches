"""Independent verification of K3002 (F_{2^63}, F_{2^64} base changes) and of
the 64-field tower summary K2977.

Does NOT import the census script or tower_summary.py.  Method:
  * enumerate W(E6) (51840 permutations of the 27 lines) with e6, label every
    element by the independent signature (order, TraceOracle trace, 27-line
    cycle type) = the 25 classes of field_spectrum.json; check class sizes,
    uniqueness, and closure under conjugation by the generators;
  * compute literal g^k for k=1..64 on one representative of each of the 25
    classes by binary exponentiation (plus repeated composition for every k),
    and literal g^63 / g^64 for ALL 51840 elements; check the class map is
    constant on classes and equals the claimed residue / power-map rules;
    check traces, orders, cycle types and literal fixed-line counts of g^63
    and g^64 against the target classes, and that the cycle type of g^k
    follows from powering the original cycle type;
  * rebuild the 36-row tables, partitions, point/line formulas, histograms,
    t-sets, 27-line orbits and bounds for both fields from those literal
    classes, compare every stored field and reconcile with the claimed
    constants;
  * verify the F63 closure (F8 tangent-profile collision groups union
    F2097152 closure) and the F64 closure (F4/F16/F65536/F4294967296
    isomorphism partitions): partitions of the 36 reps, 30 / 22 components,
    refinement of the Frobenius partition, union arithmetic, and which of
    these subfield closures are actually valid (e | 63 or e | 64);
  * rebuild ALL 64 fields from literal class(g^d) partitions for d=1..64,
    check every stored per-field row's class/point/line data, check every
    tower row's counts/partition_sizes/t-values/min-max points/27-line
    orbits/bounds/exact flags, and recompute same_partition_groups;
  * subfield/coarsening and composition checks for all divisor pairs in the
    64-field tower, plus small-q sanity (direct evaluation of the 36 F2
    cubic forms at 15 points; q=2..64 Lefschetz and fixed-line checks).

Writes only output/verify_f9223372036854775808_f18446744073709551616_geometry.json.
Run: uv run --locked python -B verify_f9223372036854775808_f18446744073709551616_geometry.py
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

Q63 = 2 ** 63
Q64 = 2 ** 64
QS = [2 ** d for d in range(1, 65)]
T63 = "f9223372036854775808"
T64 = "f18446744073709551616"
TAG = {63: T63, 64: T64}
QOF = {63: Q63, 64: Q64}

# ---- claimed constants from the round-53 message (K3002 / K2977) ----------
CLAIM63_SIZES = {"C1": 4, "C2": 2, "C3": 4, "C4": 4, "C15": 2, "C16": 4,
                 "C17": 3, "C18": 2, "C19": 3, "C20": 6, "C25": 2}
CLAIM64_SIZES = {"C1": 11, "C6": 9, "C9": 4, "C11": 6, "C14": 2,
                 "C15": 4}
CLAIM63_T = [-1, 0, 1, 2, 3, 5, 7]
CLAIM64_T = [-2, 1, 2, 4, 7]
CLAIM63_ORBITS = [66912, 67195, 70193, 72226]
CLAIM64_ORBITS = [66880, 66881, 66882, 66891, 66904, 67920, 67928, 68105,
                  68109, 70192, 78091]
CLAIM63_POINT_HIST = {
    85070591730234615856620279821087277057: 7,
    85070591730234615865843651857942052865: 2,
    85070591730234615875067023894796828673: 9,
    85070591730234615884290395931651604481: 2,
    85070591730234615893513767968506380289: 8,
    85070591730234615911960512042215931905: 4,
    85070591730234615930407256115925483521: 4,
}
CLAIM63_LINE_HIST = {0: 2, 1: 9, 2: 2, 3: 11, 5: 2, 7: 2, 15: 4, 27: 4}
CLAIM64_POINT_HIST = {
    340282366920938463426481119284349108225: 6,
    340282366920938463481821351505477763073: 6,
    340282366920938463500268095579187314689: 4,
    340282366920938463537161583726606417921: 9,
    340282366920938463592501815947735072769: 11,
}
CLAIM64_LINE_HIST = {0: 12, 2: 4, 9: 9, 27: 11}

# metadata rows of the tower summary (unchanged from the 62-field version)
EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
INVARIANTS = {
    2: "tangent profile complete (36 values)",
    4: "two-point complete (25 values)",
    8: "tangent profile complete (30 values)",
    16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
    32: "tangent profile complete (35 values)",
    64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
}
AUT = {2: 720, 4: 25920, 8: 720, 16: 25920, 32: 720, 64: 25920}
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
SOURCE = ("per-field base-change JSONs in research/experiments/"
          "w3q-sixer-stabilizer-20261218/output/")

MONO = [(0, 0, 0, 3), (0, 0, 1, 2), (0, 0, 2, 1), (0, 0, 3, 0),
        (0, 1, 0, 2), (0, 1, 1, 1), (0, 1, 2, 0), (0, 2, 0, 1),
        (0, 2, 1, 0), (0, 3, 0, 0), (1, 0, 0, 2), (1, 0, 1, 1),
        (1, 0, 2, 0), (1, 1, 0, 1), (1, 1, 1, 0), (1, 2, 0, 0),
        (2, 0, 0, 1), (2, 0, 1, 0), (2, 1, 0, 0), (3, 0, 0, 0)]


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def dlog2(q):
    d = q.bit_length() - 1
    assert 1 << d == q
    return d


def divisors(n):
    return [e for e in range(1, n + 1) if n % e == 0]


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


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


def powered_ct(ct, k):
    """Cycle type of the k-th power of a permutation with cycle type ct."""
    out = []
    for d in ct:
        g = gcd(d, k)
        out.extend([d // g] * g)
    return tuple(sorted(out))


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
    for block in fine_part.values():
        if len({where[r] for r in block}) != 1:
            return False
    return True


def canon(components):
    return sorted([sorted(c) for c in components])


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
    q2geo = load("q2_geometric_fingerprints.json")
    f4geo = load("f4_base_change_geometry.json")
    f8geo = load("f8_base_change_geometry.json")
    f16geo = load("f16_base_change_geometry.json")
    f512 = load("f512_base_change_geometry.json")
    f2097 = load("f2097152_base_change_geometry.json")
    f256 = load("f256_base_change_geometry.json")
    f65536 = load("f65536_base_change_geometry.json")
    f4294 = load("f4294967296_base_change_geometry.json")
    f4iso = load("f4_isomorphism_classes.json")
    f16iso = load("f16_isomorphism_classes_final.json")
    g63 = load("f9223372036854775808_base_change_geometry.json")
    g64 = load("f18446744073709551616_base_change_geometry.json")
    tower = load("tower_summary.json")
    f32tp = load("f32_tangent_profiles.json")
    f64tp = load("f64_tangent_profiles.json")
    f64two = load("f64_two_point_candidates.json")
    vf64 = load("verify_f64_geometry.json")
    geo = {}
    for q in QS:
        if q == 2:
            continue
        if q == 4:
            geo[q] = f4geo
        else:
            geo[q] = load("f%d_base_change_geometry.json" % q)

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    label_idx = {l: i for i, l in enumerate(labels)}
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    PC_CT = {l: tuple(sorted(pc[l]["cycle_type_27"])) for l in labels}
    check("36_f2_orbits_and_25_field_spectrum_classes",
          len(reps) == 36 and len(set(reps)) == 36 and len(labels) == 25
          and sum(pc[l]["size"] for l in labels) == 51840,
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
        sig_to_label[(pc[l]["order"], pc[l]["trace"], PC_CT[l])] = l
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

    # literal g^k for k=1..64 on one representative of all 25 classes
    lit_idx = {}
    for k in range(1, 65):
        lit_idx[k] = [elem_label_idx[idx_of[perm_power(elements[rep_idx[l]], k)]]
                      for l in labels]
    lit_map = {k: {labels[a]: labels[lit_idx[k][a]] for a in range(25)}
               for k in range(1, 65)}
    check("literal_powers_g1_g64_all25_classes_found",
          all(0 <= lit_idx[k][a] < 25 for k in range(1, 65) for a in range(25)),
          None)
    check("literal_g1_class_map_is_identity_all25",
          all(lit_map[1][l] == l for l in labels), None)
    check("g_order_identity_all25",
          all(lit_map[pc[l]["order"]][l] == "C1" for l in labels), None)

    # literal g^63 and g^64 on all 51840 elements: class map constant on classes
    for k in (63, 64):
        bad = None
        for i, p in enumerate(elements):
            got = elem_label_idx[idx_of[perm_power(p, k)]]
            exp = lit_idx[k][elem_label_idx[i]]
            if got != exp:
                bad = {"i": i, "got": got, "exp": exp}
                break
        check("literal_g%d_class_map_constant_all_51840_elements" % k,
              bad is None, bad)

    # repeated composition (not squaring) for every k=2..64 on representatives
    rep_repeat_ok = True
    for l in labels:
        p = elements[rep_idx[l]]
        cur = p
        for k in range(2, 65):
            cur = e6.compose(cur, p)
            if elem_label_idx[idx_of[cur]] != lit_idx[k][label_idx[l]]:
                rep_repeat_ok = False
    check("repeated_composition_agrees_with_squaring_all_k_2_to_64",
          rep_repeat_ok, None)
    check("class_power_maps_compose_lit_map_a_of_b_equals_a_times_b",
          all(lit_map[a][lit_map[b][l]] == lit_map[a * b][l]
              for a in range(1, 65) for b in range(1, 64 // a + 1)
              for l in labels), None)

    check("stored_class_power_map_k1_to_6_equals_literal",
          all(pm["power"][str(k)] == lit_map[k] for k in range(1, 7)),
          [k for k in range(1, 7) if pm["power"][str(k)] != lit_map[k]])

    orders = sorted({pc[l]["order"] for l in labels})
    by_order63 = {d: 63 % d for d in orders}
    by_order64 = {d: 64 % d for d in orders}
    check("orders_are_W_E6_element_orders_1_2_3_4_5_6_8_9_10_12",
          orders == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12], orders)
    check("63_mod_order_values_are_0_1_3_7",
          sorted(set(by_order63.values())) == [0, 1, 3, 7], by_order63)
    check("63_mod_order_by_order_matches_claim",
          by_order63 == {1: 0, 2: 1, 3: 0, 4: 3, 5: 3, 6: 3, 8: 7, 9: 0,
                         10: 3, 12: 3}, by_order63)
    check("64_mod_order_values_are_0_1_4",
          sorted(set(by_order64.values())) == [0, 1, 4], by_order64)
    check("64_mod_order_by_order_matches_claim",
          by_order64 == {1: 0, 2: 0, 3: 1, 4: 0, 5: 4, 6: 4, 8: 0, 9: 1,
                         10: 4, 12: 4}, by_order64)

    def rule63(l):
        r = 63 % pc[l]["order"]
        if r == 0:
            return "C1"
        if r == 7:
            return l
        return pm["power"][str(r)][l]

    def rule64(l):
        r = 64 % pc[l]["order"]
        if r == 0:
            return "C1"
        if r == 1:
            return l
        return pm["power"][str(r)][l]

    bad63 = {l: [lit_map[63][l], rule63(l)] for l in labels
             if lit_map[63][l] != rule63(l)}
    bad64 = {l: [lit_map[64][l], rule64(l)] for l in labels
             if lit_map[64][l] != rule64(l)}
    check("literal_g63_equals_census_k_rule_formula_all25", not bad63, bad63)
    check("literal_g64_equals_census_k_rule_formula_all25", not bad64, bad64)
    check("literal_g7_class_map_is_identity_all25",
          all(lit_map[7][l] == l for l in labels),
          {l: lit_map[7][l] for l in labels if lit_map[7][l] != l})
    check("literal_g3_equals_power3_all25",
          all(lit_map[3][l] == pm["power"]["3"][l] for l in labels), None)
    check("literal_g4_equals_power4_all25",
          all(lit_map[4][l] == pm["power"]["4"][l] for l in labels), None)
    check("g63_identity_iff_order_divides_63",
          all((lit_map[63][l] == "C1") == (63 % pc[l]["order"] == 0)
              for l in labels), None)
    check("g64_identity_iff_order_divides_64",
          all((lit_map[64][l] == "C1") == (64 % pc[l]["order"] == 0)
              for l in labels), None)

    # literal signatures of g^3,g^7,g^9,g^21,g^32,g^63,g^64 for all 25 classes
    SIG_KS = (3, 7, 9, 21, 32, 63, 64)
    class_table = {}
    bad_sig, bad_powct = [], []
    for l in labels:
        p = elements[rep_idx[l]]
        row = {"order": pc[l]["order"], "trace": pc[l]["trace"],
               "cycle_type": list(PC_CT[l])}
        for k in SIG_KS:
            pk = perm_power(p, k)
            c = cycle_type(pk)
            tr = oracle.trace_num(pk) // den
            target = lit_map[k][l]
            row["g%d" % k] = {
                "class": target, "order": order_ct(c), "trace": tr,
                "cycle_type": list(c), "fixed_lines": c.count(1)}
            if (order_ct(c) != pc[target]["order"]
                    or tr != pc[target]["trace"]
                    or c != PC_CT[target]
                    or elem_label_idx[idx_of[pk]] != label_idx[target]):
                bad_sig.append({"class": l, "k": k, "target": target})
            if c != powered_ct(PC_CT[l], k):
                bad_powct.append({"class": l, "k": k})
        row["k63"] = 63 % pc[l]["order"]
        row["k64"] = 64 % pc[l]["order"]
        class_table[l] = row
    check("literal_g3_g7_g9_g21_g32_g63_g64_signatures_equal_target_all25",
          not bad_sig, bad_sig)
    check("cycle_type_of_gk_equals_powered_original_cycletype_all25",
          not bad_powct, bad_powct)

    # ---------------------------------------- rebuild F_{2^63}, F_{2^64}
    def rebuild_target(Q, k):
        d = k
        divs = divisors(d)
        base = Q * Q + 1
        by = defaultdict(list)
        rows = []
        for r in reps:
            cl = cls_f2[r]
            ctg = PC_CT[cl]
            tgt = lit_map[k][cl]
            lines_formula = sum(e * ctg.count(e) for e in divs)
            lines_literal = class_table[cl]["g%d" % k]["fixed_lines"]
            if lines_formula != lines_literal:
                check("f%d_line_formula_equals_literal_%d" % (k, r), False,
                      [lines_formula, lines_literal])
            by[tgt].append(r)
            rows.append({
                "rep": r, "class_f2": cl, "class_%s" % TAG[k]: tgt,
                "t%d" % k: pc[tgt]["trace"],
                "n_points_%s" % TAG[k]: base + Q * pc[tgt]["trace"],
                "n_lines_%s" % TAG[k]: lines_formula})
        return {lab: sorted(v) for lab, v in by.items()}, sorted(
            rows, key=lambda r: r["rep"])

    part63, rows63 = rebuild_target(Q63, 63)
    part64, rows64 = rebuild_target(Q64, 64)
    check("f63_line_formula_c1_3c3_7c7_9c9_21c21_63c63_equals_literal_all36",
          all(r["n_lines_f9223372036854775808"]
              == class_table[r["class_f2"]]["g63"]["fixed_lines"]
              for r in rows63), None)
    check("f64_line_formula_c1_2c2_4c4_8c8_16c16_32c32_64c64_equals_literal_all36",
          all(r["n_lines_f18446744073709551616"]
              == class_table[r["class_f2"]]["g64"]["fixed_lines"]
              for r in rows64), None)
    check("f63_line_counts_equal_1_cycles_of_literal_g63_all36",
          all(r["n_lines_f9223372036854775808"]
              == class_table[r["class_f2"]]["g63"]["cycle_type"].count(1)
              for r in rows63), None)
    check("f64_line_counts_equal_1_cycles_of_literal_g64_all36",
          all(r["n_lines_f18446744073709551616"]
              == class_table[r["class_f2"]]["g64"]["cycle_type"].count(1)
              for r in rows64), None)

    # --------------------------------------- compare stored F63 artifact
    st63_rows = sorted(g63["rows"], key=lambda r: r["rep"])
    check("f63_stored_rows_equal_rebuilt", st63_rows == rows63,
          [r for r in st63_rows if r not in rows63][:2])
    st63 = g63["f9223372036854775808_frobenius_classes"]
    st63p = {k: sorted(v) for k, v in st63["class_to_reps"].items()}
    check("f63_stored_partition_sizes_class_to_reps_equal_rebuilt",
          st63p == part63 and st63["n"] == len(part63) == 11
          and st63["sizes"] == {l: len(v) for l, v in part63.items()},
          st63["sizes"])
    check("f63_partition_equals_claimed_sizes",
          {l: len(v) for l, v in part63.items()} == CLAIM63_SIZES, CLAIM63_SIZES)
    ph63 = {str(k): v for k, v in sorted(Counter(
        r["n_points_f9223372036854775808"] for r in rows63).items())}
    lh63 = {str(k): v for k, v in sorted(Counter(
        r["n_lines_f9223372036854775808"] for r in rows63).items())}
    check("f63_point_histogram_equal_rebuilt_and_claim",
          ph63 == g63["point_count_histogram"]
          and {int(k): v for k, v in ph63.items()} == CLAIM63_POINT_HIST, ph63)
    check("f63_line_histogram_equal_rebuilt_and_claim",
          lh63 == g63["line_count_histogram"]
          and {int(k): v for k, v in lh63.items()} == CLAIM63_LINE_HIST, lh63)
    t63 = sorted({pc[l]["trace"] for l in part63})
    orbits63 = [r["rep"] for r in rows63
                if r["n_lines_f9223372036854775808"] == 27]
    sum63 = g63["summary"]
    check("f63_t_values_match_claim",
          sum63["t63_values"] == t63 == CLAIM63_T, t63)
    check("f63_27_orbits_match_claim_and_literal_C1",
          orbits63 == CLAIM63_ORBITS
          and sum63["orbits_with_27_f9223372036854775808_lines"] == orbits63
          and sum63["n_orbits_with_27_f9223372036854775808_lines"] == 4
          and orbits63 == sorted(part63.get("C1", [])), orbits63)
    check("f63_summary_minmax_lower_upper_equal_rebuilt",
          sum63["min_points"] == min(r["n_points_f9223372036854775808"]
                                     for r in rows63)
          and sum63["max_points"] == max(r["n_points_f9223372036854775808"]
                                         for r in rows63)
          and sum63["lower_bound_f9223372036854775808_classes"] == 11
          and sum63["upper_bound_f9223372036854775808_classes"] == 30,
          sum63)

    # F63 closure: F8 tangent-profile collision groups U F2097152 closure
    f8groups = [sorted(g) for g in f8geo["f8_tangent_profile"]["collision_groups"]]

    def groups_are_disjoint_within_reps(groups):
        flat = [x for g in groups for x in g]
        return len(flat) == len(set(flat)) and set(flat) <= set(reps)

    def union_components(groups):
        par = {r: r for r in reps}

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x

        for grp in groups:
            gg = list(grp)
            if not gg:
                continue
            rg = find(gg[0])
            for x in gg[1:]:
                rx = find(x)
                if rx != rg:
                    par[rx] = rg
        out = defaultdict(list)
        for r in reps:
            out[find(r)].append(r)
        return canon(out.values())

    check("f8_tangent_collision_groups_are_disjoint_subsets_of_reps",
          groups_are_disjoint_within_reps(f8groups), f8groups)
    f8comp = union_components(f8groups)
    f8hist = Counter(len(c) for c in f8comp)
    check("f8_tangent_collision_partition_30_components_sizes_hist",
          len(f8comp) == 30
          and f8geo["f8_tangent_profile"]["n_distinct"] == 30
          and {str(k): v for k, v in sorted(f8hist.items())}
          == f8geo["f8_tangent_profile"]["sizes_histogram"]
          and f8geo["f8_two_point_profile"].get(
              "same_partition_as_tangent_profile") is True
          and f8geo["checks"].get("thirty_distinct_f8_tangent_profiles")
          is True, {"n": len(f8comp), "hist": dict(f8hist)})
    f2097comp = canon(f2097["isomorphism_closure"]["components"])
    check("f2097152_closure_30_components_cover_reps",
          len(f2097comp) == 30 and sorted(r for c in f2097comp for r in c) == reps
          and f2097["isomorphism_closure"]["n_components"] == 30, None)
    check("f2097152_closure_equals_f8_tangent_collision_components",
          f2097comp == f8comp, None)
    union63 = union_components(f8groups + f2097comp)
    check("f63_closure_union_of_f8_and_f2097152_is_30_components",
          len(union63) == 30, len(union63))
    stored63comp = canon(g63["isomorphism_closure"]["components"])
    check("f63_stored_closure_equals_union_30_components",
          stored63comp == union63
          and g63["isomorphism_closure"]["n_components"] == 30
          and g63["isomorphism_closure"].get(
              "each_component_inside_one_f9223372036854775808_frobenius_class")
          is True, None)
    block63 = {r: lit_map[63][cls_f2[r]] for r in reps}
    inside63 = all(len({block63[r] for r in c}) == 1 for c in union63)
    check("f63_closure_components_inside_one_frobenius_class", inside63, None)
    union_of_comps63 = defaultdict(list)
    for c in union63:
        union_of_comps63[block63[c[0]]].extend(c)
    check("every_f63_frobenius_class_is_union_of_closure_components",
          all(sorted(union_of_comps63[l]) == sorted(v)
              for l, v in part63.items()), None)
    comps_per_class63 = {l: sum(1 for c in union63 if block63[c[0]] == l)
                         for l in part63}
    check("f63_bounds_11_30_and_statement",
          g63["bounds_f9223372036854775808_classes"]["lower"] == 11
          and g63["bounds_f9223372036854775808_classes"]["upper"] == 30
          and "11 <=" in g63["bounds_f9223372036854775808_classes"]["statement"]
          and "30" in g63["bounds_f9223372036854775808_classes"]["statement"],
          g63["bounds_f9223372036854775808_classes"])
    check("f63_checks_source_shape",
          g63["checks"] == {
              "all_36_rows": True,
              "eleven_f9223372036854775808_frobenius_classes": True,
              "closure_30_components_inside_frobenius_classes": True}
          and g63["n_f2_orbits"] == 36 and g63["q_from"] == 2
          and g63["q_to"] == Q63
          and g63["source"] ==
          "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
          "output/class_power_map.json, output/f8_base_change_geometry.json, "
          "output/f2097152_base_change_geometry.json",
          g63["checks"])

    # F63 partition = F512 partition (and literal g^9 partition)
    f512p = {k: sorted(v) for k, v in
             f512["f512_frobenius_classes"]["class_to_reps"].items()}
    part_g9 = partition_from_labels(
        {r: lit_map[9][cls_f2[r]] for r in reps})
    check("f63_partition_equals_f512_partition_and_literal_g9",
          part63 == f512p == part_g9, None)
    f128p = {k: sorted(v) for k, v in
             load("f128_base_change_geometry.json")["f128_frobenius_classes"]
             ["class_to_reps"].items()}
    check("f63_partition_equals_f512_and_differs_from_f128",
          part63 == f512p and part63 != f128p, None)

    # --------------------------------------- compare stored F64 artifact
    st64_rows = sorted(g64["rows"], key=lambda r: r["rep"])
    check("f64_stored_rows_equal_rebuilt", st64_rows == rows64,
          [r for r in st64_rows if r not in rows64][:2])
    st64 = g64["f18446744073709551616_frobenius_classes"]
    st64p = {k: sorted(v) for k, v in st64["class_to_reps"].items()}
    check("f64_stored_partition_sizes_class_to_reps_equal_rebuilt",
          st64p == part64 and st64["n"] == len(part64) == 6
          and st64["sizes"] == {l: len(v) for l, v in part64.items()},
          st64["sizes"])
    check("f64_partition_equals_claimed_sizes",
          {l: len(v) for l, v in part64.items()} == CLAIM64_SIZES,
          CLAIM64_SIZES)
    ph64 = {str(k): v for k, v in sorted(Counter(
        r["n_points_f18446744073709551616"] for r in rows64).items())}
    lh64 = {str(k): v for k, v in sorted(Counter(
        r["n_lines_f18446744073709551616"] for r in rows64).items())}
    check("f64_point_histogram_equal_rebuilt_and_claim",
          ph64 == g64["point_count_histogram"]
          and {int(k): v for k, v in ph64.items()} == CLAIM64_POINT_HIST, ph64)
    check("f64_line_histogram_equal_rebuilt_and_claim",
          lh64 == g64["line_count_histogram"]
          and {int(k): v for k, v in lh64.items()} == CLAIM64_LINE_HIST, lh64)
    t64 = sorted({pc[l]["trace"] for l in part64})
    orbits64 = [r["rep"] for r in rows64
                if r["n_lines_f18446744073709551616"] == 27]
    sum64 = g64["summary"]
    check("f64_t_values_match_claim",
          sum64["t64_values"] == t64 == CLAIM64_T, t64)
    check("f64_27_orbits_match_claim_and_literal_C1",
          orbits64 == CLAIM64_ORBITS
          and sum64["orbits_with_27_f18446744073709551616_lines"] == orbits64
          and sum64["n_orbits_with_27_f18446744073709551616_lines"] == 11
          and orbits64 == sorted(part64.get("C1", [])), orbits64)
    check("f64_summary_minmax_lower_upper_equal_rebuilt",
          sum64["min_points"] == min(r["n_points_f18446744073709551616"]
                                     for r in rows64)
          and sum64["max_points"] == max(r["n_points_f18446744073709551616"]
                                         for r in rows64)
          and sum64["lower_bound_f18446744073709551616_classes"] == 6
          and sum64["upper_bound_f18446744073709551616_classes"] == 22,
          sum64)

    # F64 closure: F4 U F16 U F65536 U F4294967296 isomorphism closures
    f4comp = canon([c["members"] for c in
                    f4iso["f4_isomorphism_classes"]])
    f16comp = canon([c if isinstance(c, list) else c["members"]
                     for c in f16iso["isomorphism_classes"]])
    f65536comp = canon(f65536["isomorphism_closure"]["components"])
    f4294comp = canon(f4294["isomorphism_closure"]["components"])
    check("f4_iso_25_components_cover_36_reps",
          len(f4comp) == 25
          and sorted(r for c in f4comp for r in c) == reps
          and f4iso["n_f4_isomorphism_classes"] == 25, None)
    check("f16_iso_22_components_cover_36_reps_two_point_complete",
          len(f16comp) == 22
          and sorted(r for c in f16comp for r in c) == reps
          and f16iso["n_f16_isomorphism_classes"] == 22
          and f16iso.get("two_point_complete") is True
          and f16iso["n_f16_two_point_values"] == 22, None)
    check("f4_iso_partition_refines_f16_iso_partition",
          coarsens({l: b for l, b in enumerate(f4comp)},
                   {l: b for l, b in enumerate(f16comp)}), None)
    check("f65536_and_f4294967296_closures_22_components_equal_f16_iso",
          len(f65536comp) == len(f4294comp) == 22
          and f65536comp == f16comp == f4294comp
          and f65536["isomorphism_closure"]["n_components"] == 22
          and f4294["isomorphism_closure"]["n_components"] == 22, None)
    union64 = union_components(f4comp + f16comp + f65536comp + f4294comp)
    check("f64_closure_union_of_f4_f16_f65536_f4294967296_is_22_components",
          len(union64) == 22 and union64 == f16comp, len(union64))
    stored64comp = canon(g64["isomorphism_closure"]["components"])
    check("f64_stored_closure_equals_union_22_components",
          stored64comp == union64
          and g64["isomorphism_closure"]["n_components"] == 22
          and g64["isomorphism_closure"].get(
              "each_component_inside_one_f18446744073709551616_frobenius_class")
          is True, None)
    block64 = {r: lit_map[64][cls_f2[r]] for r in reps}
    inside64 = all(len({block64[r] for r in c}) == 1 for c in union64)
    check("f64_closure_components_inside_one_frobenius_class", inside64, None)
    union_of_comps64 = defaultdict(list)
    for c in union64:
        union_of_comps64[block64[c[0]]].extend(c)
    check("every_f64_frobenius_class_is_union_of_closure_components",
          all(sorted(union_of_comps64[l]) == sorted(v)
              for l, v in part64.items()), None)
    comps_per_class64 = {l: sum(1 for c in union64 if block64[c[0]] == l)
                         for l in part64}
    check("f64_bounds_6_22_and_statement",
          g64["bounds_f18446744073709551616_classes"]["lower"] == 6
          and g64["bounds_f18446744073709551616_classes"]["upper"] == 22
          and "6 <=" in g64["bounds_f18446744073709551616_classes"]["statement"]
          and "22" in g64["bounds_f18446744073709551616_classes"]["statement"],
          g64["bounds_f18446744073709551616_classes"])
    check("f64_checks_source_shape",
          g64["checks"] == {
              "all_36_rows": True,
              "six_f18446744073709551616_frobenius_classes": True,
              "partition_equals_f4294967296": True,
              "closure_22_components_inside_frobenius_classes": True}
          and g64["n_f2_orbits"] == 36 and g64["q_from"] == 2
          and g64["q_to"] == Q64
          and g64["partition_equals_f4294967296"] is True
          and g64["source"] ==
          "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
          "output/class_power_map.json, output/f4294967296_base_change_geometry.json, "
          "output/f4_isomorphism_classes.json, output/f16_isomorphism_classes_final.json, "
          "output/f65536_base_change_geometry.json",
          g64["checks"])

    # F64 partition = F4294967296 partition (and literal g^32 partition)
    f4294p = {k: sorted(v) for k, v in
              f4294["f4294967296_frobenius_classes"]["class_to_reps"].items()}
    part_g32 = partition_from_labels(
        {r: lit_map[32][cls_f2[r]] for r in reps})
    check("f64_partition_equals_f4294967296_partition_and_literal_g32",
          part64 == f4294p == part_g32, None)
    f256p = {k: sorted(v) for k, v in
             f256["f256_frobenius_classes"]["class_to_reps"].items()}
    check("f64_partition_equals_f256_partition_too", part64 == f256p, None)

    # ------------------------------------------------ all 64 fields + tower
    all_row_bad = []
    all_part_bad = []
    for q in QS:
        d = dlog2(q)
        if q == 2:
            rows_by_rep = {r["rep"]: r for r in q2geo["rows"]}
            if set(rows_by_rep) != set(reps) or len(q2geo["rows"]) != 36:
                all_row_bad.append({"q": q, "rows": len(q2geo["rows"])})
                continue
            for r in reps:
                cl = cls_f2[r]
                row = rows_by_rep[r]
                if (row["class"] != cl
                        or row["n_points"] != 5 + 2 * pc[cl]["trace"]
                        or row["n_lines"] != PC_CT[cl].count(1)):
                    all_row_bad.append({"q": q, "rep": r})
            continue
        if q == 4:
            rows_by_rep = {r["rep"]: r for r in f4geo["rows"]}
            ck, pk, lk = "square_class_f4", "n_points_f4", "n_lines_f4"
            stored_part = {e["square_class"]: sorted(e["reps"])
                           for e in f4geo["partition_by_square_class"]}
        else:
            rows_by_rep = {r["rep"]: r for r in geo[q]["rows"]}
            ck = "class_f%d" % q
            pk = "n_points_f%d" % q
            lk = "n_lines_f%d" % q
            stored_part = {k: sorted(v) for k, v in
                           geo[q]["f%d_frobenius_classes" % q]
                           ["class_to_reps"].items()}
        if set(rows_by_rep) != set(reps) or len(geo[q]["rows"]) != 36:
            all_row_bad.append({"q": q, "rows": len(geo[q]["rows"])})
            continue
        divs = divisors(d)
        for r in reps:
            cl = cls_f2[r]
            tgt = lit_map[d][cl]
            ctg = PC_CT[cl]
            row = rows_by_rep[r]
            exp_lines = sum(e * ctg.count(e) for e in divs)
            if (row[ck] != tgt
                    or row[pk] != q * q + 1 + q * pc[tgt]["trace"]
                    or row[lk] != exp_lines):
                all_row_bad.append({"q": q, "rep": r})
        if stored_part != partition_from_labels(
                {r: lit_map[d][cls_f2[r]] for r in reps}):
            all_part_bad.append({"q": q})
    check("all_64_fields_rows_class_point_line_match_literal_power",
          not all_row_bad, all_row_bad[:10])
    check("all_64_fields_stored_partitions_match_literal_power",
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
        n27 = len(p.get("C1", []))
        minp = q * q + 1 + q * tvals[0]
        maxp = q * q + 1 + q * tvals[-1]
        if q in EXACT:
            lo = hi = EXACT[q]
            exact = True
        else:
            lo = nf
            exact = False
            b = [v for k, v in geo[q].items() if k.startswith("bounds_")]
            if b:
                hi = b[0]["upper"]
                if b[0].get("lower") != nf:
                    row_mismatch.append({"q": q, "bounds_lower": b[0].get("lower"),
                                         "nf": nf})
            elif "isomorphism_closure" in geo[q]:
                hi = geo[q]["isomorphism_closure"]["n_components"]
            elif q == 128:
                hi = 36
            else:
                hi = None
                row_mismatch.append({"q": q, "no_upper_source": True})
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
        if q > 64:
            b = [v for k, v in geo[q].items() if k.startswith("bounds_")]
            if b and (b[0].get("lower") != nf
                      or b[0].get("upper") != hi):
                row_mismatch.append({"q": q, "bounds_artifact": b[0]})
            if "isomorphism_closure" in geo[q] and \
                    geo[q]["isomorphism_closure"]["n_components"] != hi:
                row_mismatch.append({"q": q, "closure_artifact": True})
        # n27 must equal reps whose literal g^d class is C1
        lit27 = sum(1 for r in reps if lit_map[d][cls_f2[r]] == "C1")
        if lit27 != n27:
            row_mismatch.append({"q": q, "lit27": lit27, "n27": n27})
    check("tower_64_rows_equal_literal_rebuild", not row_mismatch,
          row_mismatch[:10])

    groups = defaultdict(list)
    for q in QS:
        groups[frozenset(frozenset(v) for v in parts[q].values())].append(q)
    same_groups = sorted(sorted(v) for v in groups.values() if len(v) > 1)
    check("tower_same_partition_groups_reproduced",
          same_groups == tower["same_partition_groups"],
          {"recomputed": same_groups})
    g63grp = sorted(q for q in QS if parts[q] == parts[Q63])
    g64grp = sorted(q for q in QS if parts[q] == parts[Q64])
    check("F63_joins_same_partition_group_as_F512_and_F134217728",
          g63grp == [512, 134217728, Q63]
          and 512 in g63grp and len(g63grp) == 3
          and Q63 not in sorted(q for q in QS if parts[q] == parts[2]),
          g63grp)
    check("F64_joins_same_partition_group_F256_F65536_F4294967296_F72057594037927936",
          g64grp == [256, 65536, 4294967296, 72057594037927936, Q64],
          g64grp)
    g2 = sorted(q for q in QS if parts[q] == parts[2])
    g4 = sorted(q for q in QS if parts[q] == parts[4])
    check("F2_group_and_F4_group_correct_without_F63_or_F64",
          g2 == [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                 2147483648, 137438953472, 2199023255552, 8796093022208,
                 140737488355328, 562949953421312, 9007199254740992,
                 576460752303423488, 2305843009213693952]
          and g4 == [4, 16384, 4194304, 67108864, 17179869184,
                     274877906944, 70368744177664, 288230376151711744,
                     4611686018427387904],
          {"g2": g2, "g4": g4})
    check("tower_notes_source_and_q_values_match",
          tower["notes"] == NOTES and tower["source"] == SOURCE
          and tower["q_values"] == QS, None)

    # ------------------------------------------- subfields / closure soundness
    check("63_factorisation_3_squared_times_7_and_64_equals_2_to_6",
          63 == 3 * 3 * 7 and is_prime(3) and is_prime(7)
          and 64 == 2 ** 6, {"63": "3^2 * 7", "64": "2^6"})

    def proper_subfield_degrees(d):
        return [e for e in range(1, d) if d % e == 0]

    sub63 = [2 ** e for e in proper_subfield_degrees(63)]
    sub64 = [2 ** e for e in proper_subfield_degrees(64)]
    check("F63_proper_tower_subfields_exactly_F2_F8_F128_F512_F2097152",
          sub63 == [2, 8, 128, 512, 2097152], sub63)
    check("F64_proper_tower_subfields_exactly_F2_F4_F16_F256_F65536_F4294967296",
          sub64 == [2, 4, 16, 256, 65536, 4294967296], sub64)

    # all divisor pairs: Frobenius partitions coarsen, literal class maps compose
    bad_coarsen = []
    bad_comp = []
    for e1 in range(1, 65):
        for e2 in range(e1 + 1, 65):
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
    check("F63_partition_coarsens_F8_F128_F512_F2097152_partitions",
          all(coarsens(parts[q], parts[Q63])
              for q in (8, 128, 512, 2097152)), None)
    check("F64_partition_coarsens_F4_F16_F256_F65536_F4294967296_partitions",
          all(coarsens(parts[q], parts[Q64])
              for q in (4, 16, 256, 65536, 4294967296)), None)

    # availability of iso-class artifacts for each proper subfield
    iso_avail63 = {
        "F2": {"source": "f2_isomorphism_classes.json", "components": 36},
        "F8": {"source": "f8 tangent profile collision groups",
               "components": 30},
        "F128": {"source": None, "components": None},
        "F512": {"source": None, "components": None},
        "F2097152": {"source": "f2097152 isomorphism_closure (from F8)",
                     "components": 30},
    }
    iso_avail64 = {
        "F2": {"source": "f2_isomorphism_classes.json", "components": 36},
        "F4": {"source": "f4_isomorphism_classes.json", "components": 25},
        "F16": {"source": "f16_isomorphism_classes_final.json",
                "components": 22},
        "F256": {"source": None, "components": None},
        "F65536": {"source": "f65536 isomorphism_closure (from F16)",
                   "components": 22},
        "F4294967296": {"source": "f4294967296 isomorphism_closure (from F16)",
                        "components": 22},
    }
    check("iso_closure_artifacts_available_exactly_for_F8_F2097152_and_F4_F16_F65536_F4294967296",
          "isomorphism_closure" in f2097 and "isomorphism_closure" in f65536
          and "isomorphism_closure" in f4294
          and "isomorphism_closure" not in f8geo
          and "isomorphism_closure" not in geo[128]
          and "isomorphism_closure" not in geo[512]
          and "isomorphism_closure" not in f256
          and iso_avail63["F8"]["components"] == 30
          and iso_avail63["F2097152"]["components"] == 30
          and iso_avail64["F4"]["components"] == 25
          and iso_avail64["F16"]["components"] == 22, None)
    # valid closures: source degree must divide the target degree
    valid63 = {"F8": 3, "F2097152": 21}
    valid64 = {"F4": 2, "F16": 4, "F65536": 16, "F4294967296": 32}
    check("F63_valid_subfield_closures_source_degrees_divide_63",
          all(63 % e == 0 for e in valid63.values())
          and 63 % 7 == 0 and 63 % 9 == 0
          and all(63 % e == 0 for e in proper_subfield_degrees(63)), valid63)
    check("F64_valid_subfield_closures_source_degrees_divide_64",
          all(64 % e == 0 for e in valid64.values())
          and all(64 % e == 0 for e in proper_subfield_degrees(64)), valid64)
    # each valid closure relation refines the target Frobenius partition
    check("F63_valid_closures_refine_f63_frobenius_partition",
          all(len({block63[r] for r in c}) == 1
              for c in f8comp + f2097comp), None)
    check("F64_valid_closures_refine_f64_frobenius_partition",
          all(len({block64[r] for r in c}) == 1
              for c in f4comp + f16comp + f65536comp + f4294comp), None)
    check("closure_upper_bounds_sound_lower_le_components_eq_F63_30_F64_22",
          11 == len(part63) <= len(union63) == 30
          and 6 == len(part64) <= len(union64) == 22
          and len(part63) == len(part63)
          and all(len({block63[r] for r in c}) == 1 for c in union63)
          and all(len({block64[r] for r in c}) == 1 for c in union64), None)
    # subfield closure soundness: finer equivalence -> upper bound only.
    # F8-isomorphic reps are in one F63 Frob class, so 30 is an upper bound;
    # F16-isomorphic reps are in one F64 Frob class, so 22 is an upper bound.
    check("F63_upper_30_persists_because_F8_is_subfield_and_30_closed_refinement",
          3 in proper_subfield_degrees(63) and len(f8comp) == 30
          and all(len({block63[r] for r in c}) == 1 for c in f8comp), None)
    check("F64_upper_22_persists_because_F16_is_subfield_and_22_closed_refinement",
          4 in proper_subfield_degrees(64) and len(f16comp) == 22
          and all(len({block64[r] for r in c}) == 1 for c in f16comp), None)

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
    for q in QS:
        d = dlog2(q)
        if q == 2:
            for row in q2geo["rows"]:
                if (row["n_points"] != 5 + 2 * pc[row["class"]]["trace"]
                        or row["n_lines"]
                        != PC_CT[row["class"]].count(1)):
                    sq_ok = False
        else:
            for row in geo[q]["rows"]:
                if q == 4:
                    tgt, np_, nl_ = (row["square_class_f4"], row["n_points_f4"],
                                     row["n_lines_f4"])
                else:
                    tgt = row["class_f%d" % q]
                    np_ = row["n_points_f%d" % q]
                    nl_ = row["n_lines_f%d" % q]
                cl0 = cls_f2[row["rep"]]
                if (tgt != lit_map[d][cl0]
                        or np_ != q * q + 1 + q * pc[tgt]["trace"]
                        or nl_ != sum(e * PC_CT[cl0].count(e)
                                      for e in divisors(d))):
                    sq_ok = False
    check("small_q_2_to_64_lefschetz_and_fixed_line_counts", sq_ok, None)

    # exact-count evidence artifacts (q<=64)
    exact_evidence = {
        "F2": len(iso["orbits"]) == 36,
        "F4": f4iso["n_f4_isomorphism_classes"] == 25,
        "F8": f8geo["f8_tangent_profile"]["n_distinct"] == 30,
        "F16": f16iso["n_f16_isomorphism_classes"] == 22,
        "F32": f32tp["summary"]["f32_profile_values"] == 35
               and f32tp["f32_two_point_profile"]["n_distinct"] == 35,
        "F64": f64tp["summary"]["n_closure_components"] == 21
               and f64two["checks"]["all_6_reps_present"] is True
               and vf64.get("all_lead_claims_ok") is True,
    }
    check("exact_iso_counts_q_le_64_supported_by_artifacts",
          all(exact_evidence.values()), exact_evidence)
    check("F64_q64_bounds_artifact_lower_6_upper_21_vs_tower_exact_21",
          geo[64]["bounds_f64_classes"]["lower"] == 6
          and geo[64]["bounds_f64_classes"]["upper"] == 21
          and trows[64]["n_iso_classes_lower"] == 21
          and trows[64]["n_iso_classes_upper"] == 21
          and trows[64]["iso_classes_exact"] is True, None)

    # ------------------------------------------------------------- hashes
    names = ["f9223372036854775808_f18446744073709551616_census.py",
             "tower_summary.py", "f2_isomorphism_classes.json",
             "field_spectrum.json", "class_power_map.json",
             "f4_isomorphism_classes.json", "f16_isomorphism_classes_final.json",
             "f8_base_change_geometry.json", "f2097152_base_change_geometry.json",
             "f4_base_change_geometry.json", "f512_base_change_geometry.json",
             "f4294967296_base_change_geometry.json",
             "f65536_base_change_geometry.json",
             "f9223372036854775808_base_change_geometry.json",
             "f18446744073709551616_base_change_geometry.json",
             "tower_summary.json", "q2_geometric_fingerprints.json"]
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
                          "class for k=1..64; repeated composition agrees for "
                          "every k; g^63 and g^64 also on all 51840 elements "
                          "(class map constant)",
        "closure": "F63: F8 tangent-profile collision groups + F2097152 "
                   "closure; F64: F4 + F16 + F65536 + F4294967296 "
                   "isomorphism closures; recomputed union-find components "
                   "and checked refinement of the Frobenius partition",
    }
    info["w_e6"] = {"order": nG, "n_classes": 25,
                    "class_sizes_match": True,
                    "conjugation_closed": bad_conj == 0,
                    "literal_g63_all_elements_constant": checks[
                        "literal_g63_class_map_constant_all_51840_elements"],
                    "literal_g64_all_elements_constant": checks[
                        "literal_g64_class_map_constant_all_51840_elements"]}
    info["class_table"] = class_table
    info["f9223372036854775808"] = {
        "q": Q63, "degree": 63, "frobenius": "g^63",
        "63_mod_order_by_order": by_order63,
        "n_frobenius_classes": 11,
        "partition_class_to_reps": part63,
        "partition_sizes": {str(k): v for k, v in sorted(Counter(
            len(v) for v in part63.values()).items())},
        "partition_equals_f512": part63 == f512p,
        "partition_equals_f128": part63 == f128p,
        "t63_values": t63,
        "point_count_histogram": ph63,
        "line_count_histogram": lh63,
        "n_27_line_orbits": len(orbits63),
        "orbits_with_27_lines": orbits63,
        "min_points": min(r["n_points_f9223372036854775808"] for r in rows63),
        "max_points": max(r["n_points_f9223372036854775808"] for r in rows63),
        "bounds": {"lower": 11, "upper": 30},
        "closure": {
            "n_components": len(union63), "components": union63,
            "f8_tangent_collision_groups": f8groups,
            "components_per_frobenius_class": comps_per_class63,
            "each_component_inside_one_F63_frobenius_class": inside63,
            "each_F63_class_union_of_components": True,
            "available_subfield_closures": iso_avail63,
            "valid_subfield_closures": ["F8 (3|63)", "F2097152 (21|63)"],
            "unavailable_subfield_closures": ["F128 (7|63)",
                                              "F512 (9|63)"],
            "soundness": "3|63 and 21|63, so F8/F2097152 are subfields of "
                         "F_{2^63}; F8-isomorphisms persist over F_{2^63}; "
                         "the 30 F8 components refine the 11 F63 Frobenius "
                         "classes, so 11 <= N <= 30.  F128/F512 closures "
                         "not stored -> not usable as further bounds.",
        },
        "rows": rows63,
    }
    info["f18446744073709551616"] = {
        "q": Q64, "degree": 64, "frobenius": "g^64",
        "64_mod_order_by_order": by_order64,
        "n_frobenius_classes": 6,
        "partition_class_to_reps": part64,
        "partition_sizes": {str(k): v for k, v in sorted(Counter(
            len(v) for v in part64.values()).items())},
        "partition_equals_f4294967296": part64 == f4294p,
        "partition_equals_f256": part64 == f256p,
        "t64_values": t64,
        "point_count_histogram": ph64,
        "line_count_histogram": lh64,
        "n_27_line_orbits": len(orbits64),
        "orbits_with_27_lines": orbits64,
        "min_points": min(r["n_points_f18446744073709551616"] for r in rows64),
        "max_points": max(r["n_points_f18446744073709551616"] for r in rows64),
        "bounds": {"lower": 6, "upper": 22},
        "closure": {
            "n_components": len(union64), "components": union64,
            "f4_iso_components": 25, "f16_iso_components": 22,
            "f65536_closure_components": 22,
            "f4294967296_closure_components": 22,
            "components_per_frobenius_class": comps_per_class64,
            "each_component_inside_one_F64_frobenius_class": inside64,
            "each_F64_class_union_of_components": True,
            "available_subfield_closures": iso_avail64,
            "valid_subfield_closures": ["F4 (2|64)", "F16 (4|64)",
                                       "F65536 (16|64)",
                                       "F4294967296 (32|64)"],
            "unavailable_subfield_closures": ["F256 (8|64)"],
            "soundness": "2,4,16,32 divide 64, so F4/F16/F65536/"
                         "F4294967296 are subfields of F_{2^64}; their "
                         "isomorphisms persist; F16 gives 22 components "
                         "refining the 6 F64 Frobenius classes, so "
                         "6 <= N <= 22.  F256 iso data not stored.",
            "partition_equals_f4294967296": part64 == f4294p,
        },
        "rows": rows64,
    }
    info["tower_summary"] = {
        "n_rows": len(tower["rows"]), "q_values_match": tower["q_values"] == QS,
        "row_mismatches": row_mismatch,
        "recomputed_same_partition_groups": same_groups,
        "groups_match": same_groups == tower["same_partition_groups"],
        "group_F63": g63grp, "group_F64": g64grp,
        "group_F2": g2, "group_F4": g4,
        "F63_not_in_F2_group": Q63 not in g2,
        "F63_joins_F512_group": g63grp == [512, 134217728, Q63],
        "F64_joins_F256_group": g64grp == [256, 65536, 4294967296,
                                          72057594037927936, Q64],
        "all_64_fields_class_point_line_match_literal_power": not all_row_bad,
        "all_64_fields_stored_partitions_match": not all_part_bad,
        "tower_notes_match_prior_62_field_values": tower["notes"] == NOTES,
        "exact_evidence_q_le_64": exact_evidence,
        "F64_q64_tower_exact_21_vs_geometry_bounds_lower_6_upper_21": {
            "geometry_bounds": geo[64]["bounds_f64_classes"],
            "tower_row": {k: trows[64][k] for k in
                          ("n_frobenius_classes", "n_iso_classes_lower",
                           "n_iso_classes_upper", "iso_classes_exact")},
            "note": "expected: tower uses the exact value 21 for q<=64; "
                    "the artifact bounds lower=6 is the Frobenius-class "
                    "lower bound, upper=21 matches the exact count.",
        },
    }
    info["subfields"] = {
        "63": {"factorisation": "3^2 * 7", "prime_factors": [3, 7],
               "proper_tower_subfields": sub63,
               "contains": ["F8 (3|63)", "F128 (7|63)", "F512 (9|63)",
                            "F2097152 (21|63)"],
               "not_subfields": {"F4 (2 not divide 63)": 63 % 2 != 0,
                                 "F16 (4 not divide 63)": 63 % 4 != 0,
                                 "F64 (6 not divide 63)": 63 % 6 != 0}},
        "64": {"factorisation": "2^6", "prime_factors": [2],
               "proper_tower_subfields": sub64,
               "contains": ["F4 (2|64)", "F16 (4|64)", "F256 (8|64)",
                            "F65536 (16|64)", "F4294967296 (32|64)"],
               "not_subfields": {"F8 (3 not divide 64)": 64 % 3 != 0,
                                 "F128 (7 not divide 64)": 64 % 7 != 0,
                                 "F512 (9 not divide 64)": 64 % 9 != 0}},
        "all_divisor_pairs_partitions_coarsen": not bad_coarsen,
        "all_divisor_pairs_literal_class_maps_compose": not bad_comp,
    }
    info["small_q_sanity"] = {
        "q2_direct_36_forms_15_points_bad": bad_direct,
        "q_2_to_64_lefschetz_and_fixed_lines_ok": sq_ok,
    }
    info["claims_reconciliation"] = {
        "F63_partition_sizes_claimed": CLAIM63_SIZES,
        "F64_partition_sizes_claimed": CLAIM64_SIZES,
        "F63_t63_claimed": CLAIM63_T,
        "F64_t64_claimed": CLAIM64_T,
        "F63_27_orbits_claimed": CLAIM63_ORBITS,
        "F64_27_orbits_claimed": CLAIM64_ORBITS,
        "F63_point_hist_claimed": {str(k): v for k, v in
                                   sorted(CLAIM63_POINT_HIST.items())},
        "F64_point_hist_claimed": {str(k): v for k, v in
                                   sorted(CLAIM64_POINT_HIST.items())},
        "F63_line_hist_claimed": {str(k): v for k, v in
                                  sorted(CLAIM63_LINE_HIST.items())},
        "F64_line_hist_claimed": {str(k): v for k, v in
                                  sorted(CLAIM64_LINE_HIST.items())},
        "all_claimed_f63_constants_reproduced": (
            {l: len(v) for l, v in part63.items()} == CLAIM63_SIZES
            and t63 == CLAIM63_T and orbits63 == CLAIM63_ORBITS
            and {int(k): v for k, v in ph63.items()} == CLAIM63_POINT_HIST
            and {int(k): v for k, v in lh63.items()} == CLAIM63_LINE_HIST),
        "all_claimed_f64_constants_reproduced": (
            {l: len(v) for l, v in part64.items()} == CLAIM64_SIZES
            and t64 == CLAIM64_T and orbits64 == CLAIM64_ORBITS
            and {int(k): v for k, v in ph64.items()} == CLAIM64_POINT_HIST
            and {int(k): v for k, v in lh64.items()} == CLAIM64_LINE_HIST),
        "same_partition_groups_actual_matches_recomputed":
            same_groups == tower["same_partition_groups"],
        "lead_message_same_partition_groups_note":
            "The message's quoted group list puts F63 (9223372036854775808) "
            "at the end of the F2 group AND in [512,134217728,"
            "9223372036854775808].  The stored tower_summary.json and the "
            "independent recomputation put F63 only in the F512 group; the "
            "F2 group ends at 2305843009213693952.  F63 partition = F512 "
            "partition, as the message also states.  Message transcription "
            "slip only; artifact is consistent.",
        "F63_appears_in_both_message_groups":
            sum(g.count(Q63) for g in same_groups) == 1,
    }
    info["concerns"] = [
        "Point counts at q=2^63,2^64 are Lefschetz/formula counts "
        "(q^2+1+q*t), not direct point enumeration (infeasible at this q).",
        "Line counts are fixed lines of literal g^63/g^64 via the cycle-type "
        "divisor formula; verified against literal 1-cycle counts, not by "
        "direct line enumeration.",
        "Closure upper bounds reuse stored subfield isomorphism artefacts "
        "(F8 tangent-profile collision groups; F4/F16 explicit isomorphism "
        "classes; F2097152/F65536/F4294967296 closures derived from those). "
        "Their internals were not recomputed here; refinement and union "
        "arithmetic were verified.  F128/F512 (for F63) and F256 (for F64) "
        "isomorphism data are not stored, so the bounds are not tightened.",
        "The exact counts q<=64 rely on prior complete-invariant artefacts "
        "(q=2,4,8,16,32,64); this script checks their stored values and "
        "the rows/partitions, not the invariant completeness proofs.",
    ]
    info["timing_seconds"] = round(time.time() - t_start, 2)
    info["agreement"] = not failures
    info["checks_passed"] = sum(1 for v in checks.values() if v)
    info["checks_total"] = len(checks)
    info["checks"] = checks
    info["failures"] = failures

    dst = os.path.join(OUT, "verify_f9223372036854775808_"
                            "f18446744073709551616_geometry.json")
    with open(dst, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(info, fh, indent=1, sort_keys=True, default=str)
        fh.write("\n")

    print("checks %d/%d  agreement=%s  %.1fs" % (
        info["checks_passed"], info["checks_total"], info["agreement"],
        info["timing_seconds"]))
    print("F63 classes", len(part63), "t63", t63, "points",
          info["f9223372036854775808"]["min_points"],
          info["f9223372036854775808"]["max_points"], "27-orbits", orbits63)
    print("F64 classes", len(part64), "t64", t64, "points",
          info["f18446744073709551616"]["min_points"],
          info["f18446744073709551616"]["max_points"], "27-orbits", orbits64)
    print("closure F63", len(union63), "F64", len(union64))
    print("F63 group", g63grp)
    print("F64 group", g64grp)
    print("tower groups", same_groups)
    if failures:
        print("FAILURES:")
        for f in failures:
            print(" -", f["check"], str(f["detail"])[:400])
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
