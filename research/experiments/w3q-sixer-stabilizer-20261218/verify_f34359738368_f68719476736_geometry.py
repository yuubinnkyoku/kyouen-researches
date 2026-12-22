"""Independent verification of Round-37: F34359738368 and F68719476736 base changes.

Verifies, without importing f34359738368_f68719476736_census.py or
tower_summary.py:
  output/f34359738368_base_change_geometry.json (K2986),
  output/f68719476736_base_change_geometry.json (K2986),
  output/tower_summary.json (K2977, 36 rows).

Method
------
1. Enumerate W(E6) directly from e6.generators()/e6.enumerate_group() (51840
   permutations of the 27 lines) and label EVERY element by the independent
   signature (order, exact trace from e6.TraceOracle, 27-line cycle type)
   taken from field_spectrum.json.  Check the 25 signatures are unique and
   every class size equals field_spectrum.json's `size`.
2. For every one of the 51840 elements compute literal g^1,...,g^36 by
   repeated composition (no power-map lookup), and verify that the class of
   g^k depends only on the class of g (class map constant on every class).
   In particular verify literally on all 25 classes:
       g^35 = g^(35 mod order): 35 mod order in {0,1,2,3,5,8,11},
           k=0 -> C1, k=1 -> g, k=2 -> g^2, k=3 -> g^3, k=5 -> g^5,
           k=8 -> g^8 = (g^4)^2 = power[2][power[4][c]], k=11 -> g,
       g^36 = (g^18)^2, g^18 = (g^9)^2, g^9 = (g^3)^3,
           i.e. class(g^36)=power[2][power[2][power[2][power[3][power[3][c]]]]]
           (the census writes cls9=power[3][power[3][c]],
            cls18=power[2][cls9], cls36=power[2][cls18]),
       literal traces, orders and 27-line cycle types of g^35/g^36,
       g^order = 1 for every class.
3. Rebuild all 36 rows, partitions, point/line histograms, t-value sets,
   27-line orbit lists, closures and bounds for both fields, and compare
   every block against the stored JSONs and against hard-coded Round-37
   constants.  F34359738368 partition is compared with literal g^25 and
   stored F33554432, and also with literal g^5 and stored F32.  F32
   isomorphism closure (35 components) gives 17 <= N_F34359738368 <= 35;
   the F16/F64 -> F4096 closure (19 components) gives
   3 <= N_F68719476736 <= 19.
4. Rebuild all 36 tower_summary rows from the literal class maps g^e
   (q = 2^e, e = 1..36), comparing every field: q, degree, #Frobenius
   classes, exact/bounded iso counts, #27-line orbits, t-values, point range,
   partition sizes, metadata; and recompute same_partition_groups.
5. Small-q sanity: direct evaluation of the 36 stored F2 cubic forms at all
   15 nonzero points of F2^4 and at all 85 points of P^3(F4), checking
   5+2*t1 and 17+4*t2 against stored q=2/F4 geometry; and compare literal
   g^e partitions with every stored per-field partition for all 36 fields.

Writes only output/verify_f34359738368_f68719476736_geometry.json.
Run with:  uv run --locked python verify_f34359738368_f68719476736_geometry.py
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
Q35 = 34359738368             # 2^35
Q36 = 68719476736             # 2^36
BASE35 = Q35 * Q35 + 1        # 1180591620717411303425
BASE36 = Q36 * Q36 + 1        # 4722366482869645213697
QS = [2 ** e for e in range(1, 37)]   # 36 values, q=2^e, e=1..36

# Round-37 claimed constants, hard-coded so changed JSONs cannot move them.
EXPECTED_SIZES_35 = {
    "C1": 2, "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4,
    "C14": 2, "C16": 3, "C17": 1, "C18": 2, "C19": 1, "C20": 6,
    "C21": 1, "C22": 2, "C23": 2, "C24": 2,
}
EXPECTED_POINT_HIST_35 = {
    1180591620648691826689: 1, 1180591620683051565057: 3,
    1180591620717411303425: 6, 1180591620751771041793: 11,
    1180591620786130780161: 7, 1180591620820490518529: 2,
    1180591620854850256897: 1, 1180591620889209995265: 3,
    1180591620957929472001: 2,
}
EXPECTED_LINE_HIST_35 = {0: 12, 1: 11, 3: 5, 5: 2, 9: 1, 15: 3, 27: 2}
EXPECTED_T35 = [-2, -1, 0, 1, 2, 3, 4, 5, 7]
EXPECTED_ORBITS_35 = [69936, 73248]

EXPECTED_SIZES_36 = {"C1": 26, "C3": 6, "C15": 4}
EXPECTED_POINT_HIST_36 = {
    4722366482800925736961: 6,
    4722366483007084167169: 4,
    4722366483350681550849: 26,
}
EXPECTED_LINE_HIST_36 = {2: 4, 3: 6, 27: 26}
EXPECTED_T36 = [-1, 2, 7]
EXPECTED_ORBITS_36 = [
    66880, 66881, 66882, 66891, 66912, 66913, 66920, 66921,
    67144, 67145, 67176, 67194, 67195, 67920, 68121, 68125,
    68169, 68173, 68185, 68189, 69968, 69969, 70178, 70179,
    70193, 72226,
]

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648],
    [4, 16384, 4194304, 67108864, 17179869184],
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

STMT35 = ("17 <= N_F34359738368 <= 35 (F34359738368-Frobenius classes; "
          "F32 closure 35)")
STMT36 = ("3 <= N_F68719476736 <= 19 (F68719476736-Frobenius classes; "
          "F4096 closure 19)")
CLOSURE35 = ("F32-isomorphism classes (35, tangent-profile complete; "
             "persist since F32 subset F34359738368); F128 iso classes "
             "are not computed")
CLOSURE36 = ("F16/F64 (F4096) isomorphisms (19 components; persist "
             "since F16, F64 subset F68719476736); F8/F512/F262144 "
             "iso relations give no finer closure")

INPUT_FIELDS = [
    "f2_isomorphism_classes.json", "field_spectrum.json",
    "class_power_map.json", "f32_isomorphism_classes.json",
    "f33554432_base_change_geometry.json", "f4096_base_change_geometry.json",
    "f16_isomorphism_classes_final.json", "f64_base_change_geometry.json",
    "f8_isomorphism_classes.json", "f262144_base_change_geometry.json",
    "f4_base_change_geometry.json", "q2_geometric_fingerprints.json",
    "f34359738368_base_change_geometry.json",
    "f68719476736_base_change_geometry.json", "tower_summary.json",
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


def union_closure(blocks):
    """Transitive closure of a relation given as a list of member lists."""
    parent = {}

    def find(x):
        parent.setdefault(x, x)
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
            find(x)
        for x in block[1:]:
            union(block[0], x)
    return sorted([sorted(v) for v in
                   _groups(parent).values()],
                  key=lambda v: (-len(v), v))


def _groups(parent):
    out = defaultdict(list)
    for x in list(parent):
        out[find_root(parent, x)].append(x)
    return out


def find_root(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def normalize_blocks(blocks):
    return sorted([sorted(int(x) for x in b) for b in blocks],
                  key=lambda v: (-len(v), v))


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
    g335 = load_json("f33554432_base_change_geometry.json")
    g35 = load_json("f34359738368_base_change_geometry.json")
    g36 = load_json("f68719476736_base_change_geometry.json")
    f4096 = load_json("f4096_base_change_geometry.json")
    f16_final = load_json("f16_isomorphism_classes_final.json")
    f64_geo = load_json("f64_base_change_geometry.json")
    f8_iso = load_json("f8_isomorphism_classes.json")
    f262 = load_json("f262144_base_change_geometry.json")
    f4_geo = load_json("f4_base_change_geometry.json")
    q2_geo = load_json("q2_geometric_fingerprints.json")
    tower = load_json("tower_summary.json")
    field_geo = {q: load_json("f%d_base_change_geometry.json" % q)
                 for q in QS if q >= 8}

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    label_to_idx = {l: i for i, l in enumerate(labels)}
    idx_to_label = labels
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    coeffs = {o["rep"]: o["rep_coefficients"] for o in iso["orbits"]}
    NREPS = len(reps)
    NCLS = len(labels)

    input_names = ["f34359738368_f68719476736_census.py", "tower_summary.py"] \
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
          NCLS == 25 and sum(pc[l]["size"] for l in labels) == 51840,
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

    sig_to_idx = {}
    for l in labels:
        key = (pc[l]["order"], pc[l]["trace"],
               tuple(sorted(pc[l]["cycle_type_27"], reverse=True)))
        if key in sig_to_idx:
            check("class_signature_distinct_%s_vs_%s"
                  % (idx_to_label[sig_to_idx[key]], l), False, key)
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

    # -------------------- literal g^1..g^36 over ALL 51840 elements
    powers = {k: [-1] * nG for k in range(1, 37)}
    for i, p in enumerate(elements):
        powers[1][i] = elem_label_idx[i]
        cur = p
        for k in range(2, 37):
            cur = e6.compose(cur, p)
            powers[k][i] = elem_label_idx[perm_to_index[cur]]
    check("literal_powers_g1_to_g36_all_51840_stay_in_25_classes",
          all(0 <= powers[k][i] for k in range(1, 37)
              for i in range(nG)), None)

    # class map per k from class representatives; constancy on all elements
    lit_idx = {}
    for k in range(1, 37):
        row = [powers[k][rep_element_index[l]] for l in labels]
        lit_idx[k] = row
    const_bad = []
    for k in range(1, 37):
        row = powers[k]
        lk = lit_idx[k]
        for i in range(nG):
            if row[i] != lk[elem_label_idx[i]]:
                const_bad.append({"k": k, "i": i})
                if len(const_bad) >= 5:
                    break
        if len(const_bad) >= 5:
            break
    check("literal_power_class_map_constant_on_all_51840_elements_k1_36",
          not const_bad, const_bad)
    lit_map = {k: {labels[a]: labels[lit_idx[k][a]] for a in range(NCLS)}
               for k in range(1, 37)}

    # cross-check the stored power maps k=1..6 against literal computation
    for k in range(1, 7):
        check("stored_class_power_map_k%d_equals_literal" % k,
              pm["power"][str(k)] == lit_map[k], pm["power"][str(k)])
    check("g_order_identity_for_all_25_classes",
          all(lit_map[pc[l]["order"]][l] == "C1" for l in labels),
          {l: lit_map[pc[l]["order"]][l] for l in labels
           if lit_map[pc[l]["order"]][l] != "C1"})

    # --------------------- literal g^k table for the 25 classes
    rep_k = (3, 4, 5, 8, 9, 11, 18, 35, 36)
    literal_table = {}
    for l in labels:
        p = elements[rep_element_index[l]]
        row = {"class": l, "order": pc[l]["order"],
               "trace": pc[l]["trace"],
               "cycle_type": list(pc[l]["cycle_type_27"])}
        cur = p
        for k in range(2, 37):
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
        for k in (35, 36):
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
    check("literal_g35_g36_traces_orders_cycletypes_equal_target_class",
          not bad_trace, bad_trace[:5])

    # --------------------- literal chain for g^36
    chain_bad = []
    for l in labels:
        c3 = lit_map[3][l]
        c9 = lit_map[3][c3]
        c18 = lit_map[2][c9]
        c36 = lit_map[2][c18]
        if (lit_map[9][l] != c9 or lit_map[18][l] != c18
                or lit_map[36][l] != c36):
            chain_bad.append({"class": l, "g3": c3, "g9": c9,
                              "g18": c18, "g36": c36,
                              "literal": [lit_map[9][l], lit_map[18][l],
                                          lit_map[36][l]]})
    check("literal_g36_chain_g9_g18_g36_equals_power_map_composition",
          not chain_bad, chain_bad[:5])
    # (g^18)^2 literal permutation = g^36
    square_bad = []
    for l in labels:
        pg18 = literal_table[l]["g18"]
        p18 = elements[rep_element_index[l]]
        cur = p18
        for _ in range(2, 19):
            cur = e6.compose(cur, p18)
        sq = e6.compose(cur, cur)
        ct = cycle_type(sq)
        tr = oracle.trace_num(sq) // den
        target = lit_map[36][l]
        if (lit_map[18][l] != pg18["class"]
                or order_of_ct(ct) != pc[target]["order"]
                or tr != pc[target]["trace"]
                or ct != tuple(sorted(pc[target]["cycle_type_27"],
                                      reverse=True))):
            square_bad.append({"class": l})
    check("literal_square_of_g18_equals_g36_trace_cycletype_all25",
          not square_bad, square_bad[:5])

    # --------------------- order / power-map claim checks
    orders = {l: pc[l]["order"] for l in labels}
    mods35 = sorted({35 % orders[l] for l in labels})
    mods36 = sorted({36 % orders[l] for l in labels})
    check("35_mod_order_values_are_0_1_2_3_5_8_11",
          mods35 == [0, 1, 2, 3, 5, 8, 11], mods35)
    def lit_gpow(k, l):
        return "C1" if k == 0 else lit_map[k][l]

    check("g35_equals_g_k_with_k_35_mod_order_all25",
          all(lit_map[35][l] == lit_gpow(35 % orders[l], l)
              for l in labels),
          {l: [lit_map[35][l], lit_gpow(35 % orders[l], l)]
           for l in labels
           if lit_map[35][l] != lit_gpow(35 % orders[l], l)})
    # k=11 -> class(g) (only orders with 35 mod order == 11)
    bad11 = {l: [lit_map[11][l], l] for l in labels
             if 35 % orders[l] == 11 and lit_map[11][l] != l}
    check("g11_class_equals_g_class_for_k11_classes", not bad11, bad11)
    # k=8 -> class(g^8) = (g^4)^2 = power[2][power[4][c]]
    bad8 = {l: [lit_map[8][l], lit_map[2][lit_map[4][l]]] for l in labels
            if lit_map[8][l] != lit_map[2][lit_map[4][l]]}
    check("literal_g8_equals_g4_squared_all25", not bad8, bad8)
    bad8pm = {l: [lit_map[8][l], pm["power"]["2"][pm["power"]["4"][l]]]
              for l in labels
              if 35 % orders[l] == 8
              and lit_map[8][l] != pm["power"]["2"][pm["power"]["4"][l]]}
    check("k8_formula_power2_power4_c_matches_literal_for_order9",
          not bad8pm, bad8pm)
    # literal g^35 equals the census k-rule using the stored power map
    def formula35(l):
        d = orders[l]
        k = 35 % d
        if k == 0:
            return "C1"
        if k == 11:
            return l
        if k == 8:
            return pm["power"]["2"][pm["power"]["4"][l]]
        return pm["power"][str(k)][l]

    bad_formula35 = {l: [lit_map[35][l], formula35(l)] for l in labels
                     if lit_map[35][l] != formula35(l)}
    check("literal_g35_equals_census_k_rule_formula_all25",
          not bad_formula35, bad_formula35)
    # literal g^36 equals the census power-map composition
    def formula36(l):
        cls9 = pm["power"]["3"][pm["power"]["3"][l]]
        cls18 = pm["power"]["2"][cls9]
        return pm["power"]["2"][cls18]

    bad_formula36 = {l: [lit_map[36][l], formula36(l)] for l in labels
                     if lit_map[36][l] != formula36(l)}
    check("literal_g36_equals_census_power_map_formula_all25",
          not bad_formula36, bad_formula36)

    info["class_power_maps_literal"] = {
        str(k): lit_map[k] for k in
        (1, 2, 3, 4, 5, 8, 9, 11, 18, 25, 35, 36)}
    info["order_and_moduli"] = {
        "orders": orders,
        "35_mod_order_set": mods35,
        "36_mod_order_set": mods36,
        "g35_equals_g_k": True,
        "g36_equals_square_g18": True,
    }
    info["literal_g35_g36_representatives"] = literal_table

    # =================================================== F34359738368
    rows35 = []
    row35_bad = []
    divisors35 = (1, 5, 7, 35)
    for rep in reps:
        l = cls_f2[rep]
        c35 = lit_map[35][l]
        t = pc[c35]["trace"]
        npts = BASE35 + Q35 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nlines_formula = sum(d * cc.get(d, 0) for d in divisors35)
        nlines_lit = literal_table[l]["g35"]["cycle_type"].count(1)
        if nlines_lit != nlines_formula:
            row35_bad.append({"rep": rep, "literal_fixed_lines": nlines_lit,
                              "formula": nlines_formula})
        rows35.append({
            "rep": rep, "class_f2": l, "class_f34359738368": c35,
            "t35": t, "n_points_f34359738368": npts,
            "n_lines_f34359738368": nlines_formula,
        })
    check("f3435_line_formula_c1_5c5_7c7_35c35_equals_literal_fixed_lines",
          not row35_bad, row35_bad[:5])
    # line formula identity for all 25 classes (not only present reps)
    line35_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors35)
        fixed = literal_table[l]["g35"]["cycle_type"].count(1)
        if nl != fixed:
            line35_all_bad.append({"class": l, "formula": nl,
                                   "fixed": fixed})
    check("f3435_line_formula_equals_fixed_lines_all_25_classes",
          not line35_all_bad, line35_all_bad[:5])
    check("f3435_rebuilt_rows_equal_stored_rows",
          rows35 == g35["rows"],
          [i for i, (a, b) in enumerate(zip(rows35, g35["rows"]))
           if a != b][:5])
    check("f3435_row_count_36", len(rows35) == 36 == len(g35["rows"]),
          len(rows35))

    by35 = defaultdict(list)
    for r in rows35:
        by35[r["class_f34359738368"]].append(r["rep"])
    sizes35 = {k: len(v) for k, v in sorted(
        by35.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps35 = {k: sorted(v) for k, v in sorted(
        by35.items(), key=lambda kv: int(kv[0][1:]))}
    check("f3435_17_frobenius_classes", len(by35) == 17, len(by35))
    check("f3435_frobenius_class_sizes_equal_claim",
          sizes35 == EXPECTED_SIZES_35, sizes35)
    check("f3435_stored_frobenius_block_equals_recomputed",
          g35["f34359738368_frobenius_classes"]["n"] == len(by35)
          and g35["f34359738368_frobenius_classes"]["sizes"] == sizes35
          and g35["f34359738368_frobenius_classes"]["class_to_reps"]
          == class_to_reps35,
          g35["f34359738368_frobenius_classes"])

    point_hist35 = dict(Counter(r["n_points_f34359738368"] for r in rows35))
    line_hist35 = dict(Counter(r["n_lines_f34359738368"] for r in rows35))
    check("f3435_point_histogram_equals_claim",
          point_hist35 == EXPECTED_POINT_HIST_35, point_hist35)
    check("f3435_line_histogram_equals_claim",
          line_hist35 == EXPECTED_LINE_HIST_35, line_hist35)
    check("f3435_stored_point_histogram_equals_recomputed",
          {int(k): v for k, v in g35["point_count_histogram"].items()}
          == point_hist35, g35["point_count_histogram"])
    check("f3435_stored_line_histogram_equals_recomputed",
          {int(k): v for k, v in g35["line_count_histogram"].items()}
          == line_hist35, g35["line_count_histogram"])
    check("f3435_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f34359738368"]
              == Q35 * Q35 + 1 + Q35 * r["t35"] for r in rows35)
          and all(r["n_points_f34359738368"] > 0 for r in rows35), None)

    orbits27_35 = sorted(r["rep"] for r in rows35
                         if r["n_lines_f34359738368"] == 27)
    reps_C1_35 = sorted(rep for rep in reps
                        if lit_map[35][cls_f2[rep]] == "C1")
    check("f3435_27_line_orbits_equal_claim",
          orbits27_35 == EXPECTED_ORBITS_35, orbits27_35)
    check("f3435_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_35 == reps_C1_35,
          {"n_lines": orbits27_35, "C1": reps_C1_35})
    tvals35 = sorted({r["t35"] for r in rows35})
    check("f3435_t35_values_equal_claim",
          tvals35 == EXPECTED_T35, tvals35)

    # F33554432 (g^25), F32 (g^5), stored F32 partition
    parts35 = {k: sorted(v) for k, v in by35.items()}
    f335_stored = {k: sorted(v) for k, v in
                   g335["f33554432_frobenius_classes"]["class_to_reps"].items()}
    f32_geo_part = {k: sorted(v) for k, v in
                    _partition_lit(lit_map[5], iso).items()}
    f32_geo_stored = {k: sorted(v) for k, v in
                      field_geo[32]["f32_frobenius_classes"]
                      ["class_to_reps"].items()}
    check("f3435_partition_equals_f33554432_partition",
          parts35 == f335_stored, {"f3435": parts35,
                                   "f335": f335_stored})
    check("f3435_partition_equals_literal_g25_partition",
          parts35 == _partition_lit(lit_map[25], iso), None)
    check("f3435_partition_equals_f32_g5_partition",
          parts35 == f32_geo_part, None)
    check("f3435_partition_equals_stored_f32_partition",
          parts35 == f32_geo_stored, f32_geo_stored)
    check("f32_stored_partition_equals_literal_g5",
          f32_geo_stored == f32_geo_part, None)
    check("f335_stored_partition_equals_literal_g25",
          f335_stored == _partition_lit(lit_map[25], iso), None)

    # F32 isomorphism closure (35 classes)
    f32_classes = normalize_blocks(f32_iso["isomorphism_classes"])
    flat35 = [x for c in f32_classes for x in c]
    check("f32_closure_35_components_cover_36_reps",
          len(f32_classes) == 35 and sorted(flat35) == reps
          and len(flat35) == len(set(flat35)),
          {"n_components": len(f32_classes), "n_flat": len(flat35)})
    comp_bad35 = []
    for c in f32_classes:
        cs = {lit_map[35][cls_f2[r]] for r in c}
        cs5 = {lit_map[5][cls_f2[r]] for r in c}
        if len(cs) != 1 or len(cs5) != 1:
            comp_bad35.append({"component": c, "classes35": sorted(cs),
                               "classes5": sorted(cs5)})
    check("each_f32_iso_component_inside_one_f3435_frobenius_class",
          not comp_bad35, comp_bad35[:5])
    union_bad35 = []
    for lab in labels:
        part = set(rep for rep in reps
                   if lit_map[35][cls_f2[rep]] == lab)
        got = set()
        for c in f32_classes:
            if lit_map[35][cls_f2[c[0]]] == lab:
                got.update(c)
        if got != part:
            union_bad35.append({"class": lab})
    check("every_f3435_frobenius_class_is_union_of_f32_components",
          not union_bad35, union_bad35[:3])

    closure35 = g35["isomorphism_closure"]
    check("f3435_stored_closure_components_equal_f32_iso_classes",
          normalize_blocks(closure35["components"]) == f32_classes, None)
    check("f3435_stored_closure_metadata_correct",
          closure35["n_components"] == 35
          and closure35["each_component_inside_one_f34359738368_frobenius_class"]
          is True
          and closure35["closure_of"] == CLOSURE35,
          {k: v for k, v in closure35.items() if k != "components"})
    check("f3435_bounds_block_equals_claim",
          g35["bounds_f34359738368_classes"]
          == {"lower": 17, "upper": 35, "statement": STMT35},
          g35["bounds_f34359738368_classes"])
    check("f3435_bounds_valid_17_le_N_le_35",
          17 == len(by35) <= len(f32_classes) == 35, None)

    summary35 = {
        "t35_values": tvals35,
        "min_points": min(r["n_points_f34359738368"] for r in rows35),
        "max_points": max(r["n_points_f34359738368"] for r in rows35),
        "n_orbits_with_27_f34359738368_lines":
            sum(1 for r in rows35 if r["n_lines_f34359738368"] == 27),
        "orbits_with_27_f34359738368_lines": orbits27_35,
        "lower_bound_f34359738368_classes": len(by35),
        "upper_bound_f34359738368_classes": len(f32_classes),
        "partition_equals_f33554432": parts35 == f335_stored,
    }
    check("f3435_summary_block_equals_recomputed",
          g35["summary"] == summary35, g35["summary"])
    checks35 = {
        "all_36_rows": len(rows35) == 36,
        "seventeen_f34359738368_frobenius_classes": len(by35) == 17,
        "partition_equals_f33554432": parts35 == f335_stored,
        "closure_35_components_inside_frobenius_classes":
            not comp_bad35 and not union_bad35,
    }
    check("f3435_checks_block_equals_recomputed",
          g35["checks"] == checks35, g35["checks"])
    check("f3435_header_fields_correct",
          g35["q_from"] == 2 and g35["q_to"] == Q35
          and g35["n_f2_orbits"] == 36, None)

    info["f34359738368"] = {
        "n_frobenius_classes": len(by35),
        "frobenius_class_sizes": sizes35,
        "frobenius_class_to_reps": class_to_reps35,
        "point_histogram": {str(k): v for k, v in sorted(point_hist35.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist35.items())},
        "t35_values": tvals35,
        "min_points": summary35["min_points"],
        "max_points": summary35["max_points"],
        "orbits_with_27_lines": orbits27_35,
        "partition_equals_f33554432": parts35 == f335_stored,
        "partition_equals_f32": parts35 == f32_geo_stored,
        "closure_n_components": len(f32_classes),
        "bounds": [17, 35],
    }

    # =================================================== F68719476736
    rows36 = []
    row36_bad = []
    divisors36 = (1, 2, 3, 4, 6, 9, 12, 18, 36)
    for rep in reps:
        l = cls_f2[rep]
        c36 = lit_map[36][l]
        t = pc[c36]["trace"]
        npts = BASE36 + Q36 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nlines_formula = sum(d * cc.get(d, 0) for d in divisors36)
        nlines_lit = literal_table[l]["g36"]["cycle_type"].count(1)
        if nlines_lit != nlines_formula:
            row36_bad.append({"rep": rep, "literal_fixed_lines": nlines_lit,
                              "formula": nlines_formula})
        rows36.append({
            "rep": rep, "class_f2": l, "class_f68719476736": c36,
            "t36": t, "n_points_f68719476736": npts,
            "n_lines_f68719476736": nlines_formula,
        })
    check("f687_line_formula_divisors36_equals_literal_fixed_lines",
          not row36_bad, row36_bad[:5])
    line36_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in divisors36)
        fixed = literal_table[l]["g36"]["cycle_type"].count(1)
        if nl != fixed:
            line36_all_bad.append({"class": l, "formula": nl,
                                   "fixed": fixed})
    check("f687_line_formula_equals_fixed_lines_all_25_classes",
          not line36_all_bad, line36_all_bad[:5])
    check("f687_rebuilt_rows_equal_stored_rows",
          rows36 == g36["rows"],
          [i for i, (a, b) in enumerate(zip(rows36, g36["rows"]))
           if a != b][:5])
    check("f687_row_count_36", len(rows36) == 36 == len(g36["rows"]),
          len(rows36))

    by36 = defaultdict(list)
    for r in rows36:
        by36[r["class_f68719476736"]].append(r["rep"])
    sizes36 = {k: len(v) for k, v in sorted(
        by36.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps36 = {k: sorted(v) for k, v in sorted(
        by36.items(), key=lambda kv: int(kv[0][1:]))}
    check("f687_3_frobenius_classes", len(by36) == 3, len(by36))
    check("f687_frobenius_class_sizes_equal_claim",
          sizes36 == EXPECTED_SIZES_36, sizes36)
    check("f687_stored_frobenius_block_equals_recomputed",
          g36["f68719476736_frobenius_classes"]["n"] == len(by36)
          and g36["f68719476736_frobenius_classes"]["sizes"] == sizes36
          and g36["f68719476736_frobenius_classes"]["class_to_reps"]
          == class_to_reps36,
          g36["f68719476736_frobenius_classes"])

    point_hist36 = dict(Counter(r["n_points_f68719476736"] for r in rows36))
    line_hist36 = dict(Counter(r["n_lines_f68719476736"] for r in rows36))
    check("f687_point_histogram_equals_claim",
          point_hist36 == EXPECTED_POINT_HIST_36, point_hist36)
    check("f687_line_histogram_equals_claim",
          line_hist36 == EXPECTED_LINE_HIST_36, line_hist36)
    check("f687_stored_point_histogram_equals_recomputed",
          {int(k): v for k, v in g36["point_count_histogram"].items()}
          == point_hist36, g36["point_count_histogram"])
    check("f687_stored_line_histogram_equals_recomputed",
          {int(k): v for k, v in g36["line_count_histogram"].items()}
          == line_hist36, g36["line_count_histogram"])
    check("f687_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f68719476736"]
              == Q36 * Q36 + 1 + Q36 * r["t36"] for r in rows36)
          and all(r["n_points_f68719476736"] > 0 for r in rows36), None)

    orbits27_36 = sorted(r["rep"] for r in rows36
                         if r["n_lines_f68719476736"] == 27)
    reps_C1_36 = sorted(rep for rep in reps
                        if lit_map[36][cls_f2[rep]] == "C1")
    check("f687_27_line_orbits_equal_claim",
          orbits27_36 == EXPECTED_ORBITS_36 and len(orbits27_36) == 26,
          orbits27_36)
    check("f687_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_36 == reps_C1_36,
          {"n_lines": orbits27_36, "C1": reps_C1_36})
    tvals36 = sorted({r["t36"] for r in rows36})
    check("f687_t36_values_equal_claim", tvals36 == EXPECTED_T36, tvals36)

    # ---------------- F4096 closure from F16/F64 isomorphisms
    f16_classes = normalize_blocks(f16_final["isomorphism_classes"])
    f64_classes = normalize_blocks(f64_geo["isomorphism_closure"]["components"])
    f4096_closure = normalize_blocks(
        f4096["isomorphism_closure"]["components"])
    union_blocks = union_closure(f16_classes + f64_classes)
    check("f4096_closure_19_components_from_F16_F64_union",
          union_blocks == f4096_closure and len(f4096_closure) == 19,
          {"n_union": len(union_blocks), "n_f4096": len(f4096_closure)})
    # F8 / F262144 relations do not refine the 19 components
    f8_classes = normalize_blocks(
        [e["members"] for e in f8_iso["f8_isomorphism_classes"]])
    f262_classes = normalize_blocks(
        f262["isomorphism_closure"]["components"])
    union_with_f8 = union_closure(f16_classes + f64_classes + f8_classes)
    union_with_f262 = union_closure(f16_classes + f64_classes + f262_classes)
    check("adding_f8_or_f262144_iso_relations_does_not_refine_19_closure",
          union_with_f8 == f4096_closure
          and union_with_f262 == f4096_closure,
          {"n_with_f8": len(union_with_f8),
           "n_with_f262": len(union_with_f262)})

    comp_bad36 = []
    for c in f4096_closure:
        cs = {lit_map[36][cls_f2[r]] for r in c}
        if len(cs) != 1:
            comp_bad36.append({"component": c, "classes": sorted(cs)})
    check("each_f4096_closure_component_inside_one_f687_frobenius_class",
          not comp_bad36, comp_bad36[:5])
    union_bad36 = []
    for lab in labels:
        part = set(rep for rep in reps
                   if lit_map[36][cls_f2[rep]] == lab)
        got = set()
        for c in f4096_closure:
            if lit_map[36][cls_f2[c[0]]] == lab:
                got.update(c)
        if got != part:
            union_bad36.append({"class": lab})
    check("every_f687_frobenius_class_is_union_of_f4096_components",
          not union_bad36, union_bad36[:3])

    closure36 = g36["isomorphism_closure"]
    check("f687_stored_closure_components_equal_f4096_closure",
          normalize_blocks(closure36["components"]) == f4096_closure, None)
    check("f687_stored_closure_metadata_correct",
          closure36["n_components"] == 19
          and closure36["each_component_inside_one_f68719476736_frobenius_class"]
          is True
          and closure36["closure_of"] == CLOSURE36,
          {k: v for k, v in closure36.items() if k != "components"})
    check("f687_bounds_block_equals_claim",
          g36["bounds_f68719476736_classes"]
          == {"lower": 3, "upper": 19, "statement": STMT36},
          g36["bounds_f68719476736_classes"])
    check("f687_bounds_valid_3_le_N_le_19",
          3 == len(by36) <= len(f4096_closure) == 19, None)

    summary36 = {
        "t36_values": tvals36,
        "min_points": min(r["n_points_f68719476736"] for r in rows36),
        "max_points": max(r["n_points_f68719476736"] for r in rows36),
        "n_orbits_with_27_f68719476736_lines":
            sum(1 for r in rows36 if r["n_lines_f68719476736"] == 27),
        "orbits_with_27_f68719476736_lines": orbits27_36,
        "lower_bound_f68719476736_classes": len(by36),
        "upper_bound_f68719476736_classes": len(f4096_closure),
    }
    check("f687_summary_block_equals_recomputed",
          g36["summary"] == summary36, g36["summary"])
    checks36 = {
        "all_36_rows": len(rows36) == 36,
        "three_f68719476736_frobenius_classes": len(by36) == 3,
        "closure_19_components_inside_frobenius_classes":
            not comp_bad36 and not union_bad36,
    }
    check("f687_checks_block_equals_recomputed",
          g36["checks"] == checks36, g36["checks"])
    check("f687_header_fields_correct",
          g36["q_from"] == 2 and g36["q_to"] == Q36
          and g36["n_f2_orbits"] == 36, None)

    # subfield statements
    check("f3435_is_2_to_35_contains_f32_and_f128",
          Q35 == 2 ** 35 and 32 == 2 ** 5 and 128 == 2 ** 7
          and 35 % 5 == 0 and 35 % 7 == 0,
          {"35_mod_5": 35 % 5, "35_mod_7": 35 % 7})
    check("f687_is_2_to_36_contains_f4_f8_f16_f64_f512_f4096_f262144",
          Q36 == 2 ** 36
          and all(36 % d == 0 for d in (2, 3, 4, 6, 9, 12, 18))
          and [2 ** d for d in (2, 3, 4, 6, 9, 12, 18)]
          == [4, 8, 16, 64, 512, 4096, 262144], None)

    info["f68719476736"] = {
        "n_frobenius_classes": len(by36),
        "frobenius_class_sizes": sizes36,
        "frobenius_class_to_reps": class_to_reps36,
        "point_histogram": {str(k): v for k, v in sorted(point_hist36.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist36.items())},
        "t36_values": tvals36,
        "min_points": summary36["min_points"],
        "max_points": summary36["max_points"],
        "orbits_with_27_lines": orbits27_36,
        "closure_n_components": len(f4096_closure),
        "f16_F64_union_components": len(union_blocks),
        "bounds": [3, 19],
    }

    # =================================================== tower_summary
    parts_by_e = {e: _partition_lit(lit_map[e], iso)
                  for e in range(1, 37)}
    check("tower_q_values_36_rows_all_powers_2_to_2pow36",
          tower["q_values"] == QS and len(tower["rows"]) == 36
          and all(q == 2 ** (q.bit_length() - 1) for q in QS), None)

    # per-field stored partitions agree with literal g^e for all 36 fields
    f4_stored = {e["square_class"]: sorted(e["reps"])
                 for e in f4_geo["partition_by_square_class"]}
    partition_mismatch = []
    for q in QS:
        e = q.bit_length() - 1
        if q == 2:
            stored = _partition_lit(lit_map[1], iso)
        elif q == 4:
            stored = f4_stored
        else:
            stored = {k: sorted(v) for k, v in
                      field_geo[q]["f%d_frobenius_classes" % q]
                      ["class_to_reps"].items()}
        if stored != parts_by_e[e]:
            partition_mismatch.append({"q": q, "e": e})
    check("all_36_stored_per_field_partitions_equal_literal_g_e",
          not partition_mismatch, partition_mismatch)

    # bound consistency for fields with stored closure / bounds blocks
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

    # exact counts consistent with prior-round artifacts
    f4_iso = load_json("f4_isomorphism_classes.json")
    exact_artifacts = {
        2: iso.get("n_iso_classes") == 36,
        4: (f4_iso.get("n_f4_isomorphism_classes") == 25
            and len(f4_iso.get("f4_isomorphism_classes", [])) == 25),
        8: (f8_iso.get("n_f8_isomorphism_classes") == 30),
        16: (f16_final.get("n_f16_isomorphism_classes") == 22
             and len(f16_final.get("isomorphism_classes", [])) == 22),
        32: (f32_iso.get("n_f32_isomorphism_classes") == 35
             and len(f32_iso.get("isomorphism_classes", [])) == 35),
        64: (f64_geo["isomorphism_closure"]["n_components"] == 21),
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
    check("all_36_tower_rows_equal_independent_rebuild",
          not row_mismatch and len(tower["rows"]) == 36,
          [{"i": i, "q": expected_rows[i]["q"],
            "expected": expected_rows[i],
            "stored": tower["rows"][i]} for i in row_mismatch[:5]])
    check("tower_n27_C1_reps_equivalent_to_27_fixed_lines_all_36",
          not n27_equiv_bad, n27_equiv_bad)

    new35 = next(r for r in tower["rows"] if r["q"] == Q35)
    new36 = next(r for r in tower["rows"] if r["q"] == Q36)
    check("tower_new_row_34359738368_exact",
          new35 == expected_rows[QS.index(Q35)]
          and new35["n_frobenius_classes"] == 17
          and new35["n_iso_classes_lower"] == 17
          and new35["n_iso_classes_upper"] == 35
          and new35["n_27_line_orbits"] == 2
          and new35["t_values"] == EXPECTED_T35
          and new35["min_points"] == 1180591620648691826689
          and new35["max_points"] == 1180591620957929472001
          and new35["partition_sizes"] == {"1": 6, "2": 7, "3": 2,
                                           "4": 1, "6": 1},
          new35)
    check("tower_new_row_68719476736_exact",
          new36 == expected_rows[QS.index(Q36)]
          and new36["n_frobenius_classes"] == 3
          and new36["n_iso_classes_lower"] == 3
          and new36["n_iso_classes_upper"] == 19
          and new36["n_27_line_orbits"] == 26
          and new36["t_values"] == EXPECTED_T36
          and new36["min_points"] == 4722366482800925736961
          and new36["max_points"] == 4722366483350681550849
          and new36["partition_sizes"] == {"4": 1, "6": 1, "26": 1},
          new36)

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
    check("tower_34359738368_joins_32_33554432_group",
          [32, 33554432, Q35] in groups, groups)
    check("tower_68719476736_partition_is_a_new_singleton_group",
          all(Q36 not in g for g in groups)
          and sum(1 for q in QS
                  if parts_by_e[q.bit_length() - 1] == parts_by_e[36]) == 1
          and parts_by_e[36] != parts_by_e[4]
          and parts_by_e[36] != parts_by_e[6]
          and parts_by_e[36] != parts_by_e[12],
          {"in_groups": [g for g in groups if Q36 in g],
           "equals_f16": parts_by_e[36] == parts_by_e[4],
           "equals_f64": parts_by_e[36] == parts_by_e[6],
           "equals_f4096": parts_by_e[36] == parts_by_e[12]})
    def in_same_group(a, b):
        return any(a in g and b in g for g in groups)

    check("tower_new_group_memberships_all_correct",
          in_same_group(2, 536870912)
          and in_same_group(4, 17179869184)
          and in_same_group(8, 8589934592)
          and in_same_group(256, 4294967296)
          and [32, 33554432, Q35] in groups
          and all(Q36 not in g for g in groups),
          groups)

    info["tower_summary"] = {
        "n_rows": len(expected_rows),
        "n_frobenius_classes": nfrob_list,
        "n_27_line_orbits": n27_list,
        "t_values": {str(QS[i]): tvals_list[i] for i in range(36)},
        "same_partition_groups": groups,
        "row_mismatches": row_mismatch,
        "geo_bounds": {str(k): list(v) for k, v in geo_bounds.items()},
        "new_rows": {str(Q35): new35, str(Q36): new36},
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
                  "per-field partition (all 36 fields)",
    }
    check("step5_literal_class_map_method_matches_every_stored_field",
          not partition_mismatch, partition_mismatch[:5])

    # ------------------------------------------------------ concerns / verdict
    concerns = [
        "The upper bounds 35 (F34359738368) and 19 (F68719476736) rest on "
        "stored prior-round isomorphism classifications: the 35 F32 "
        "isomorphism classes (from the tangent-profile classification) and "
        "the 19-component F16/F64 -> F4096 closure.  This verifier "
        "recomputes the F4096 closure as the transitive closure of the "
        "stored F16 and F64 isomorphism classes (19 components) and checks "
        "F8/F262144 relations do not refine it, and checks the 35 F32 "
        "components against the stored F32 partition, but does not "
        "re-derive those classifications from the cubic forms.  The F512 "
        "isomorphism relation is not stored in this experiment, so the "
        "'F512' part of the closure_of sentence is not independently "
        "checked here (F512 = 2^9 is a subfield of 2^36).",
        "17 <= N_F34359738368 <= 35 and 3 <= N_F68719476736 <= 19 are "
        "bounds only; neither JSON claims the lower or upper bound is "
        "attained.  The lower bounds are literal Frobenius-class counts.",
        "The equality of the F34359738368 and F33554432 Frobenius "
        "partitions is a class-map coincidence (g^35 and g^25 induce the "
        "same partition of the 18 F2-present classes); 25 does not divide "
        "35, so it is not a subfield persistence argument.  The upper "
        "bound 35 instead uses F32 (5 | 35) isomorphism classes, and the "
        "partition equals the F32/g^5 partition as well.",
        "F34359738368's Frobenius class C1 consists of the two F2 classes "
        "of order-5 Frobenius (F2 class C15, 2 reps), consistent with "
        "35 mod 5 = 0; F68719476736's C15 block combines the order-5 "
        "classes C15 and the order-10 class C25 (g^36 = (g^10)^? -> g^6, "
        "which has cycle type of C15), and its C3 block is the order-8 "
        "class C20.  All were verified literally.  The F68719476736 "
        "partition (26,6,4) is a new singleton group: it is not shared "
        "with F16, F64, F4096 or any other field in the 36-row tower "
        "(the updated same_partition_groups list adds F34359738368 to "
        "[32,33554432], while F68719476736 stands alone).",
        "The q=2..64 exact iso counts, invariants_complete/aut metadata "
        "and the non-closure old upper bounds (256, 512, 2048, 8192, "
        "131072, 524288, 67108864, 134217728, 536870912, 2147483648) are "
        "prior-round results; this verifier checks them against stored "
        "artifacts/row values and the literal Frobenius partitions, but "
        "does not redo those classifications.",
    ]

    elapsed = time.time() - t0
    agreement = not failures
    out = {
        "verifier": os.path.basename(__file__),
        "subject": "Round-37 independent verification: F34359738368 and "
                   "F68719476736 base changes (K2986), 36-field "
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
    with open(os.path.join(OUT, "verify_f34359738368_f68719476736_geometry.json"),
              "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("agreement:", agreement, "checks:", len(checks),
          "passed:", sum(1 for v in checks.values() if v),
          "elapsed:", round(elapsed, 2))
    if failures:
        for f in failures:
            print("FAIL:", f["check"], f["detail"][:400])
    return out


def _partition_lit(lm, iso):
    by = defaultdict(list)
    for o in iso["orbits"]:
        by[lm[o["class"]]].append(o["rep"])
    return {k: sorted(v) for k, v in by.items()}


if __name__ == "__main__":
    main()
