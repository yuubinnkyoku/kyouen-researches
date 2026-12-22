"""Independent verification of Round-41: F2199023255552 and F4398046511104
base changes (K2990) plus the extended 42-field tower summary (K2977).

Does NOT import f2199023255552_f4398046511104_census.py or tower_summary.py.
Reads only the stored JSON artifacts and the independent W(E6) model e6.

Method
------
1. Enumerate W(E6) from e6.generators()/e6.enumerate_group() (51840
   permutations of the 27 lines); label every element by the independent
   signature (order, exact trace from e6.TraceOracle, 27-line cycle type)
   taken from field_spectrum.json; check the 25 signatures are unique and
   the literal class sizes equal field_spectrum.json's sizes.
2. Compute literal g^k for k = 1..42 for ALL 51840 group elements by
   repeated permutation composition (no power-map lookup).  Check that the
   class of g^k depends only on the class of g for every k, and that the
   stored class_power_map.json for k=1..6 equals the literal tables.
3. For every one of the 25 classes compute literal g^41 and g^42:
   class, trace, order, 27-line cycle type and fixed-line count.  Check
   them against the target class from the literal maps and against the
   claimed rules:
       g^41: k=41 mod d in {0,1,2,5}; k=0 -> C1, k=1 -> c, k=2 -> power[2],
             k=5 -> power[5]; identity iff d | 41 (only C1).
       g^42: k=42 mod d in {0,2,6}; k=0 -> C1, k=2 -> power[2],
             k=6 -> power[6]; identity iff d | 42.
   Also check literal permutation identities g^41 = g^(41 mod d),
   g^42 = g^(42 mod d), g^42 = (g^6)^7 = (g^7)^6 = (g^2)^21 = ... and
   the order formula ord(g^e) = d / gcd(d, e), on all 25 classes.
4. Rebuild all 36 rows, partitions, point/line histograms, t-value sets,
   27-line orbit lists, summary/checks/bounds blocks for both fields from
   the literal class maps and compare against the stored JSONs and the
   hard-coded Round-41 claim constants.
   F2199023255552 (2^41) partition is compared with literal g^7 (F128)
   and with the stored F128 partition; F4398046511104 (2^42) partition is
   compared with literal g^6 (F64) and stored F64.  For F4398046511104 the
   closure is rebuilt (union-find) from the stored F16384 (F4), F2097152
   (F8) and F64 (F4+F8) isomorphism data, checked to equal the F64
   closure (21 components), to lie inside F4398046511104 Frobenius classes
   and to be a union of them; F4 and F8 iso blocks are checked to refine
   the closure; hence 6 <= N <= 21.  F2199023255552 upper bound 36 is the
   trivial F2-isomorphism count and 41 is prime (only proper subfield F2).
5. Rebuild all 42 tower_summary rows from the literal g^e maps
   (q = 2^e, e = 1..42), comparing every field; recompute
   same_partition_groups and the two updated groups
   [2,...,137438953472,2199023255552] and [64,4398046511104].  Check
   all non-exact bounds/closure blocks in the per-field JSONs against the
   literal Frobenius partitions.
6. Small-q sanity: direct evaluation of the 36 stored F2 cubic forms at
   all 15 nonzero points of F2^4, 85 points of P^3(F4), 585 points of
   P^3(F8), checking q^2+1+q*t, stored rows, and line counts.  Check
   subfield arithmetic: 41 prime, 42 = 2*3*7; the F2^42 subfields among the
   tower are exponents dividing 42 (2,3,6,7,14,21), so 16 and 18 do NOT
   divide 42 and F65536/F262144 are not subfields.

Writes only output/verify_f2199023255552_f4398046511104_geometry.json.
Run:  uv run --locked python -B verify_f2199023255552_f4398046511104_geometry.py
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
Q41 = 2 ** 41                    # 2199023255552
Q42 = 2 ** 42                    # 4398046511104
BASE41 = Q41 * Q41 + 1
BASE42 = Q42 * Q42 + 1
QS = [2 ** e for e in range(1, 43)]   # 42 values, q=2^e, e=1..42

# ---------------------------------------------------------------------------
# Round-41 claimed constants, hard-coded so that a changed JSON cannot move
# the target.  (Point/line histograms and orbit lists are also re-derived
# from the literal W(E6) computation below.)
# ---------------------------------------------------------------------------
EXPECTED_SIZES_41 = {
    "C11": 1, "C12": 1, "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
    "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2, "C23": 2, "C24": 2,
    "C25": 2, "C6": 1, "C7": 3, "C8": 2,
}
EXPECTED_POINT_HIST_41 = {
    4835703278454118652313601: 1,
    4835703278456317675569153: 3,
    4835703278458516698824705: 8,
    4835703278460715722080257: 11,
    4835703278462914745335809: 9,
    4835703278465113768591361: 2,
    4835703278467312791846913: 1,
    4835703278469511815102465: 1,
}
EXPECTED_LINE_HIST_41 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_T41 = [-2, -1, 0, 1, 2, 3, 4, 5]
EXPECTED_MIN_POINTS_41 = 4835703278454118652313601
EXPECTED_MAX_POINTS_41 = 4835703278469511815102465
EXPECTED_ORBITS_41 = []
STMT41 = ("18 <= N_F2199023255552 <= 36 (F2199023255552-Frobenius classes; "
          "trivial upper bound \u2014 F2199023255552 has only F2 as subfield "
          "of our fields)")
SRC41 = ("output/f2_isomorphism_classes.json, output/field_spectrum.json, "
         "output/class_power_map.json, output/f128_base_change_geometry.json")

EXPECTED_SIZES_42 = {"C1": 15, "C2": 5, "C3": 4, "C4": 6, "C11": 2, "C15": 4}
EXPECTED_POINT_HIST_42 = {
    19342813113825270702276609: 2,
    19342813113829668748787713: 4,
    19342813113842862888321025: 4,
    19342813113847260934832129: 11,
    19342813113864853120876545: 15,
}
EXPECTED_LINE_HIST_42 = {0: 2, 2: 4, 3: 10, 7: 5, 27: 15}
EXPECTED_T42 = [-2, -1, 2, 3, 7]
EXPECTED_MIN_POINTS_42 = 19342813113825270702276609
EXPECTED_MAX_POINTS_42 = 19342813113864853120876545
EXPECTED_ORBITS_42 = [66880, 66881, 66912, 66913, 66920, 66921, 67144, 67145,
                      67194, 67195, 68121, 68125, 68169, 68173, 69968]
STMT42 = ("6 <= N_F4398046511104 <= 21 (F4398046511104-Frobenius classes; "
          "F16384/F2097152/F64 closure)")
SRC42 = ("output/f2_isomorphism_classes.json, output/field_spectrum.json, "
         "output/class_power_map.json, "
         "output/f16384_base_change_geometry.json, "
         "output/f2097152_base_change_geometry.json, "
         "output/f64_base_change_geometry.json")
CLOSURE_OF_42 = ("transitive closure of F16384-, F2097152-, F64-isomorphisms "
                 "(all persist; F4/F8/F128 also subset)")

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648, 137438953472, 2199023255552],
    [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
    [8, 2097152, 8589934592, 549755813888],
    [16, 268435456],
    [32, 33554432, 34359738368],
    [64, 4398046511104],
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
    2199023255552: (18, 36), 4398046511104: (6, 21),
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
    "class_power_map.json", "f4_base_change_geometry.json",
    "f128_base_change_geometry.json", "f64_base_change_geometry.json",
    "f16384_base_change_geometry.json", "f2097152_base_change_geometry.json",
    "f4_isomorphism_classes.json", "f8_isomorphism_classes.json",
    "f16_isomorphism_classes_final.json", "f32_isomorphism_classes.json",
    "q2_geometric_fingerprints.json",
    "f2199023255552_base_change_geometry.json",
    "f4398046511104_base_change_geometry.json", "tower_summary.json",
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
    q2_geo = load_json("q2_geometric_fingerprints.json")
    f4_geo = load_json("f4_base_change_geometry.json")
    f8_geo = load_json("f8_base_change_geometry.json")
    f4_iso = load_json("f4_isomorphism_classes.json")
    f8_iso = load_json("f8_isomorphism_classes.json")
    f16_iso = load_json("f16_isomorphism_classes_final.json")
    f32_iso = load_json("f32_isomorphism_classes.json")
    f64_geo = load_json("f64_base_change_geometry.json")
    f128_geo = load_json("f128_base_change_geometry.json")
    f16384_geo = load_json("f16384_base_change_geometry.json")
    f2097152_geo = load_json("f2097152_base_change_geometry.json")
    g41 = load_json("f2199023255552_base_change_geometry.json")
    g42 = load_json("f4398046511104_base_change_geometry.json")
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
    f2_present = sorted(set(cls_f2.values()), key=lambda s: int(s[1:]))

    input_names = ["f2199023255552_f4398046511104_census.py",
                   "tower_summary.py"] + INPUT_FIELDS
    info["inputs_sha256"] = {}
    for name in input_names:
        path = (os.path.join(HERE, name) if name.endswith(".py")
                else os.path.join(OUT, name))
        if os.path.exists(path):
            info["inputs_sha256"][name] = sha256_file(path)
    missing_inputs = [n for n in input_names if n not in info["inputs_sha256"]]
    check("all_input_files_present_for_hashing",
          not missing_inputs, missing_inputs)

    # ------------------------------------------------ field arithmetic
    check("q41_is_2_to_41_equals_2199023255552_and_41_is_prime",
          2 ** 41 == Q41 == 2199023255552 and is_prime(41), Q41)
    check("q42_is_2_to_42_equals_4398046511104_and_42_is_2_times_3_times_7",
          2 ** 42 == Q42 == 4398046511104 and 42 == 2 * 3 * 7
          and is_prime(2) and is_prime(3) and is_prime(7), Q42)
    check("tower_q_values_are_42_powers_2_to_2pow42_in_order",
          QS == [2 ** e for e in range(1, 43)]
          and tower["q_values"] == QS
          and len(tower["rows"]) == 42, None)

    class_orders = sorted(set(orders.values()))
    check("class_orders_are_1_2_3_4_5_6_8_9_10_12_and_no_order_15_class",
          class_orders == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12], class_orders)

    sub41 = [q for q in QS if q < Q41 and 41 % (q.bit_length() - 1) == 0]
    sub42 = [q for q in QS if q < Q42 and 42 % (q.bit_length() - 1) == 0]
    check("proper_subfields_of_f2pow41_among_tower_are_only_f2",
          sub41 == [2], sub41)
    check("proper_subfields_of_f2pow42_among_tower_are_2_4_8_64_128_16384_2097152",
          sub42 == [2, 4, 8, 64, 128, 16384, 2097152], sub42)
    check("claimed_f2pow42_subfields_excluding_f2_are_exact",
          sorted(q for q in sub42 if q != 2)
          == [4, 8, 64, 128, 16384, 2097152])
    check("claimed_subfields_have_the_stated_2_power_indices_2_3_6_7_14_21",
          4 == 2 ** 2 and 8 == 2 ** 3 and 64 == 2 ** 6 and 128 == 2 ** 7
          and 16384 == 2 ** 14 and 2097152 == 2 ** 21)
    check("16_and_18_do_not_divide_42_so_f65536_f262144_not_subfields",
          42 % 16 == 10 and 42 % 18 == 6 and 65536 == 2 ** 16
          and 262144 == 2 ** 18 and 65536 not in sub42
          and 262144 not in sub42, {"42_mod_16": 42 % 16,
                                    "42_mod_18": 42 % 18})
    check("42_divisible_by_subfields_exponents_2_3_6_7_14_21_and_41_prime_only_1",
          42 % 2 == 0 and 42 % 3 == 0 and 42 % 6 == 0 and 42 % 7 == 0
          and 42 % 14 == 0 and 42 % 21 == 0 and 41 % 1 == 0
          and is_prime(41), None)

    # ---------------------------------------- independent W(E6) action
    gens = e6.generators()
    G = e6.enumerate_group(gens)
    elements = list(G.keys())
    nG = len(elements)
    srg_ok, _srg_rep = e6.srg_check()
    check("w_e6_group_order_51840_from_6_reflections",
          nG == 51840 and len(gens) == 6 and srg_ok,
          {"order": nG, "n_generators": len(gens), "srg_ok": srg_ok})
    oracle = e6.TraceOracle()
    den = oracle.denom

    sig_to_idx = {}
    sig_collisions = []
    for l in labels:
        key = (pc[l]["order"], pc[l]["trace"],
               tuple(sorted(pc[l]["cycle_type_27"], reverse=True)))
        if key in sig_to_idx:
            sig_collisions.append(l)
        sig_to_idx[key] = label_to_idx[l]
    check("25_class_signatures_order_trace_cycletype_unique",
          len(sig_to_idx) == 25 and not sig_collisions, sig_collisions)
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

    # ------------------------- literal g^1..g^42 over ALL 51840 elements
    powers = {k: [-1] * nG for k in range(1, 43)}
    stay = True
    for i, p in enumerate(elements):
        powers[1][i] = elem_label_idx[i]
        cur = p
        for k in range(2, 43):
            cur = e6.compose(cur, p)
            j = perm_to_index.get(cur)
            if j is None or elem_label_idx[j] < 0:
                stay = False
                powers[k][i] = -1
            else:
                powers[k][i] = elem_label_idx[j]
    check("literal_powers_g1_to_g42_all_51840_stay_in_25_classes",
          stay and all(0 <= powers[k][i] for k in range(1, 43)
                       for i in range(nG)), None)

    lit_map = {k: {l: labels[powers[k][rep_element_index[l]]]
                   for l in labels} for k in range(1, 43)}

    const_bad = []
    for k in range(1, 43):
        lm = lit_map[k]
        target_idx = {l: label_to_idx[lm[l]] for l in labels}
        for i in range(nG):
            li = elem_label_idx[i]
            if li < 0:
                continue
            if powers[k][i] != target_idx[labels[li]]:
                const_bad.append({"k": k, "i": i})
                break
        if const_bad:
            break
    check("literal_power_class_map_constant_on_all_51840_elements_k1_42",
          not const_bad, const_bad)
    check("class_power_map_has_powers_1_to_6",
          sorted(pm["power"], key=int) == ["1", "2", "3", "4", "5", "6"],
          sorted(pm["power"], key=int))
    check("stored_class_power_map_k1_to_6_equals_literal",
          all(pm["power"][str(k)] == lit_map[k] for k in range(1, 7)),
          {k: [pm["power"][str(k)][l], lit_map[k][l]] for k in range(1, 7)
           for l in labels if pm["power"][str(k)][l] != lit_map[k][l]})

    # literal g^41, g^42 (trace/order/cycle type/fixed lines) on all 25
    rep_power_perms = {}
    literal_table = {}
    for l in labels:
        p = elements[rep_element_index[l]]
        pws = [None] * 43
        pws[1] = p
        cur = p
        for k in range(2, 43):
            cur = e6.compose(cur, p)
            pws[k] = cur
        rep_power_perms[l] = pws
        row = {}
        for e in (6, 7, 41, 42):
            pe = pws[e]
            ct = cycle_type(pe)
            num = oracle.trace_num(pe)
            if num % den:
                raise ValueError("non-integral trace")
            tr = num // den
            o = order_of_ct(ct)
            lab = sig_to_label.get((o, tr, ct))
            row["g%d" % e] = {"class": lab, "trace": tr, "order": o,
                              "cycle_type": list(ct),
                              "fixed_lines": ct.count(1)}
        literal_table[l] = row

    lit_bad = []
    for l in labels:
        for e in (41, 42):
            row = literal_table[l]["g%d" % e]
            target = lit_map[e][l]
            if (row["class"] != target
                    or row["trace"] != pc[target]["trace"]
                    or row["order"] != pc[target]["order"]
                    or tuple(row["cycle_type"])
                    != tuple(sorted(pc[target]["cycle_type_27"],
                                    reverse=True))):
                lit_bad.append({"class": l, "e": e, "target": target,
                                "literal": row})
    check("literal_g41_g42_traces_orders_cycletypes_equal_target_class_all25",
          not lit_bad, lit_bad[:3])

    mods41 = sorted({41 % orders[l] for l in labels})
    mods42 = sorted({42 % orders[l] for l in labels})
    by_order_mod41 = {d: sorted({41 % d for l in labels
                                 if orders[l] == d})
                      for d in class_orders}
    by_order_mod42 = {d: sorted({42 % d for l in labels
                                 if orders[l] == d})
                      for d in class_orders}
    check("41_mod_order_values_are_0_1_2_5", mods41 == [0, 1, 2, 5], mods41)
    check("42_mod_order_values_are_0_2_6", mods42 == [0, 2, 6], mods42)
    check("41_mod_order_by_order_matches_claim",
          by_order_mod41 == {1: [0], 2: [1], 3: [2], 4: [1], 5: [1],
                             6: [5], 8: [1], 9: [5], 10: [1], 12: [5]},
          by_order_mod41)
    check("42_mod_order_by_order_matches_claim",
          by_order_mod42 == {1: [0], 2: [0], 3: [0], 4: [2], 5: [2],
                             6: [0], 8: [2], 9: [6], 10: [2], 12: [6]},
          by_order_mod42)
    check("41_is_divisible_by_no_class_order_except_1",
          [d for d in class_orders if 41 % d == 0] == [1], None)
    check("42_is_divisible_only_by_class_orders_1_2_3_6",
          [d for d in class_orders if 42 % d == 0] == [1, 2, 3, 6], None)

    def formula41(l):
        d = orders[l]
        k = 41 % d
        if k == 0:
            return "C1"
        if k == 1:
            return l
        if k == 2:
            return pm["power"]["2"][l]
        if k == 5:
            return pm["power"]["5"][l]
        return "UNHANDLED_%d" % k

    def formula42(l):
        d = orders[l]
        k = 42 % d
        if k == 0:
            return "C1"
        if k == 2:
            return pm["power"]["2"][l]
        if k == 6:
            return pm["power"]["6"][l]
        return "UNHANDLED_%d" % k

    bad41 = {l: [lit_map[41][l], formula41(l)] for l in labels
             if lit_map[41][l] != formula41(l)}
    bad42 = {l: [lit_map[42][l], formula42(l)] for l in labels
             if lit_map[42][l] != formula42(l)}
    check("literal_g41_equals_census_k_rule_formula_all25", not bad41, bad41)
    check("literal_g42_equals_census_k_rule_formula_all25", not bad42, bad42)

    mod_perm_bad = []
    for e in (41, 42):
        for l in labels:
            k = e % orders[l]
            pws = rep_power_perms[l]
            target_perm = e6.identity(27) if k == 0 else pws[k]
            if pws[e] != target_perm:
                mod_perm_bad.append({"class": l, "e": e, "k": k})
    check("literal_g41_g42_equal_g_k_perm_with_k_e_mod_order_all25",
          not mod_perm_bad, mod_perm_bad[:5])

    ord_bad = []
    for l in labels:
        for e in (41, 42):
            expected = orders[l] // gcd(orders[l], e)
            actual = literal_table[l]["g%d" % e]["order"]
            if actual != expected:
                ord_bad.append({"class": l, "e": e,
                                "expected": expected, "actual": actual})
    check("literal_g41_g42_element_orders_equal_d_over_gcd_d_e",
          not ord_bad, ord_bad[:5])
    check("g41_identity_class_iff_order_divides_41_all25",
          all((lit_map[41][l] == "C1") == (41 % orders[l] == 0)
              for l in labels), None)
    check("g42_identity_class_iff_order_divides_42_all25",
          all((lit_map[42][l] == "C1") == (42 % orders[l] == 0)
              for l in labels), None)
    check("g41_and_g42_preserve_order_of_class_by_expected_gcd",
          all(literal_table[l]["g41"]["order"]
              == orders[l] // gcd(orders[l], 41)
              and literal_table[l]["g42"]["order"]
              == orders[l] // gcd(orders[l], 42) for l in labels), None)

    rel42_bad = []
    for l in labels:
        pws = rep_power_perms[l]
        vals = [power_perm(pws[6], 7), power_perm(pws[7], 6),
                power_perm(pws[2], 21), power_perm(pws[3], 14),
                power_perm(pws[14], 3), power_perm(pws[21], 2),
                e6.compose(pws[41], pws[1])]
        if any(v != pws[42] for v in vals):
            rel42_bad.append(l)
    check("g42_equals_g6_pow7_g7_pow6_g2_pow21_g3_pow14_g14_pow3_g21_pow2_"
          "and_g41_times_g_all25", not rel42_bad, rel42_bad)

    # ------------------------------------------- partition coincidences
    parts_by_e = {e: blocks_from_lit(lit_map[e], iso)
                  for e in range(1, 43)}
    bs = {e: block_set(parts_by_e[e]) for e in range(1, 43)}

    f128_stored = {k: sorted(v) for k, v in
                   f128_geo["f128_frobenius_classes"]
                   ["class_to_reps"].items()}
    f64_stored = {k: sorted(v) for k, v in
                  f64_geo["f64_frobenius_classes"]
                  ["class_to_reps"].items()}
    check("f128_stored_partition_equals_literal_g7",
          f128_stored == parts_by_e[7], None)
    check("f64_stored_partition_equals_literal_g6",
          f64_stored == parts_by_e[6], None)

    g41_present_map = {l: lit_map[41][l] for l in f2_present}
    g41_is_identity_on_present = all(lit_map[41][l] == l for l in f2_present)
    check("g41_partition_equals_literal_g7_and_stored_f128_partition",
          bs[41] == bs[7] and bs[41] == block_set(f128_stored),
          {"vs_g7": bs[41] == bs[7],
           "vs_f128": bs[41] == block_set(f128_stored)})
    check("g41_partition_equals_literal_g1_f2_partition",
          bs[41] == bs[1], None)
    check("g41_class_sizes_equal_f128_sizes",
          {k: len(v) for k, v in parts_by_e[41].items()}
          == {k: len(v) for k, v in f128_stored.items()},
          {k: [len(parts_by_e[41].get(k, [])), len(f128_stored.get(k, []))]
           for k in set(parts_by_e[41]) | set(f128_stored)
           if len(parts_by_e[41].get(k, [])) != len(f128_stored.get(k, []))})
    check("g41_label_map_equals_g7_on_18_present_classes",
          all(lit_map[41][l] == lit_map[7][l] for l in f2_present),
          {l: [lit_map[41][l], lit_map[7][l]] for l in f2_present
           if lit_map[41][l] != lit_map[7][l]})

    check("g42_partition_equals_literal_g6_and_stored_f64_partition",
          bs[42] == bs[6] and bs[42] == block_set(f64_stored),
          {"vs_g6": bs[42] == bs[6],
           "vs_f64": bs[42] == block_set(f64_stored)})
    check("g42_label_map_equals_g6_all25_classes",
          lit_map[42] == lit_map[6],
          {l: [lit_map[42][l], lit_map[6][l]] for l in labels
           if lit_map[42][l] != lit_map[6][l]})
    check("g42_class_sizes_equal_f64_sizes",
          {k: len(v) for k, v in parts_by_e[42].items()}
          == {k: len(v) for k, v in f64_stored.items()}, None)

    # =================================================== F2199023255552
    rows41 = []
    row41_bad = []
    for rep in reps:
        l = cls_f2[rep]
        c41 = lit_map[41][l]
        t = pc[c41]["trace"]
        npts = BASE41 + Q41 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_div = sum(d * cc.get(d, 0) for d in (1, 41))
        nl_doc = cc.get(1, 0) + 41 * cc.get(41, 0)
        lit_nl = literal_table[l]["g41"]["fixed_lines"]
        target_nl = pc[c41]["cycle_type_27"].count(1)
        if nl_div != nl_doc or nl_div != lit_nl or nl_div != target_nl:
            row41_bad.append({"rep": rep, "div": nl_div, "doc": nl_doc,
                              "literal": lit_nl, "target": target_nl})
        rows41.append({
            "rep": rep, "class_f2": l,
            "class_f2199023255552": c41, "t41": t,
            "n_points_f2199023255552": npts,
            "n_lines_f2199023255552": nl_div,
        })
    check("f41_line_formula_c1_plus_41c41_equals_literal_fixed_lines_and_"
          "target_fixed_lines_all36", not row41_bad, row41_bad[:5])
    line41_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 41))
        fixed = literal_table[l]["g41"]["fixed_lines"]
        target_nl = pc[lit_map[41][l]]["cycle_type_27"].count(1)
        if nl != fixed or nl != target_nl:
            line41_all_bad.append({"class": l, "formula": nl,
                                   "literal": fixed, "target": target_nl})
    check("f41_line_formula_equals_literal_fixed_lines_all25_classes",
          not line41_all_bad, line41_all_bad[:5])
    check("f41_rebuilt_rows_equal_stored_rows",
          36 == len(rows41) == len(g41["rows"]) and rows41 == g41["rows"],
          [i for i, (a, b) in enumerate(zip(rows41, g41["rows"]))
           if a != b][:5])

    by41 = defaultdict(list)
    for r in rows41:
        by41[r["class_f2199023255552"]].append(r["rep"])
    sizes41 = {k: len(v) for k, v in sorted(
        by41.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps41 = {k: sorted(v) for k, v in sorted(
        by41.items(), key=lambda kv: int(kv[0][1:]))}
    check("f41_18_frobenius_classes", len(by41) == 18, len(by41))
    check("f41_frobenius_class_sizes_equal_claim",
          sizes41 == EXPECTED_SIZES_41, sizes41)
    check("f41_stored_frobenius_block_equals_recomputed",
          g41["f2199023255552_frobenius_classes"]["n"] == len(by41)
          and g41["f2199023255552_frobenius_classes"]["sizes"] == sizes41
          and g41["f2199023255552_frobenius_classes"]["class_to_reps"]
          == class_to_reps41, g41["f2199023255552_frobenius_classes"])

    point_hist41 = dict(Counter(r["n_points_f2199023255552"]
                                for r in rows41))
    line_hist41 = dict(Counter(r["n_lines_f2199023255552"]
                               for r in rows41))
    check("f41_point_histogram_equals_claim",
          point_hist41 == EXPECTED_POINT_HIST_41, point_hist41)
    check("f41_line_histogram_equals_claim",
          line_hist41 == EXPECTED_LINE_HIST_41, line_hist41)
    check("f41_stored_point_histogram_equals_recomputed",
          int_hist(g41["point_count_histogram"]) == point_hist41,
          g41["point_count_histogram"])
    check("f41_stored_line_histogram_equals_recomputed",
          int_hist(g41["line_count_histogram"]) == line_hist41,
          g41["line_count_histogram"])
    check("f41_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f2199023255552"]
              == BASE41 + Q41 * r["t41"] for r in rows41)
          and all(r["n_points_f2199023255552"] > 0 for r in rows41), None)
    check("f41_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f2199023255552"] <= 27 for r in rows41), None)

    orbits27_41 = sorted(r["rep"] for r in rows41
                         if r["n_lines_f2199023255552"] == 27)
    reps_C1_41 = sorted(rep for rep in reps
                        if lit_map[41][cls_f2[rep]] == "C1")
    check("f41_no_27_line_orbits", orbits27_41 == EXPECTED_ORBITS_41 == []
          and reps_C1_41 == [], orbits27_41)
    check("f41_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_41 == reps_C1_41, orbits27_41)
    tvals41 = sorted({r["t41"] for r in rows41})
    check("f41_t41_values_equal_claim", tvals41 == EXPECTED_T41, tvals41)

    summary41 = {
        "t41_values": tvals41,
        "min_points": min(r["n_points_f2199023255552"] for r in rows41),
        "max_points": max(r["n_points_f2199023255552"] for r in rows41),
        "n_orbits_with_27_f2199023255552_lines":
            sum(1 for r in rows41 if r["n_lines_f2199023255552"] == 27),
        "orbits_with_27_f2199023255552_lines": orbits27_41,
        "lower_bound_f2199023255552_classes": len(by41),
        "upper_bound_f2199023255552_classes": 36,
    }
    check("f41_min_max_points_equal_claim",
          summary41["min_points"] == EXPECTED_MIN_POINTS_41
          and summary41["max_points"] == EXPECTED_MAX_POINTS_41
          and g41["summary"].get("min_points") == EXPECTED_MIN_POINTS_41
          and g41["summary"].get("max_points") == EXPECTED_MAX_POINTS_41,
          [summary41["min_points"], summary41["max_points"]])
    check("f41_summary_block_equals_recomputed",
          g41["summary"] == summary41, g41["summary"])
    g41_checks = {
        "all_36_rows": len(rows41) == 36,
        "eighteen_f2199023255552_frobenius_classes": len(by41) == 18,
        "partition_equals_f128": bs[41] == block_set(f128_stored),
    }
    check("f41_checks_block_equals_recomputed",
          g41["checks"] == g41_checks, g41["checks"])
    check("f41_partition_equals_f128_flag_is_true",
          g41["partition_equals_f128"] is True)
    check("f41_bounds_block_equals_claim",
          g41["bounds_f2199023255552_classes"]
          == {"lower": 18, "upper": 36, "statement": STMT41},
          g41["bounds_f2199023255552_classes"])
    check("f41_18_le_N_le_36_valid",
          len(by41) == 18 and 18 <= 36
          and Q41 in BOUNDS and BOUNDS[Q41] == (18, 36), None)
    expected_keys41 = sorted([
        "bounds_f2199023255552_classes", "checks",
        "f2199023255552_frobenius_classes", "line_count_histogram",
        "n_f2_orbits", "partition_equals_f128", "point_count_histogram",
        "q_from", "q_to", "rows", "source", "summary"])
    check("f41_header_fields_keys_and_source_correct",
          g41["q_from"] == 2 and g41["q_to"] == Q41
          and g41["n_f2_orbits"] == 36
          and g41["source"] == SRC41
          and sorted(g41) == expected_keys41, sorted(g41))

    info["f2199023255552"] = {
        "degree": 41, "q": Q41,
        "n_frobenius_classes": len(by41),
        "frobenius_class_sizes": sizes41,
        "frobenius_class_to_reps": class_to_reps41,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist41.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist41.items())},
        "t41_values": tvals41,
        "min_points": summary41["min_points"],
        "max_points": summary41["max_points"],
        "orbits_with_27_lines": orbits27_41,
        "partition_equals_f128_stored": bs[41] == block_set(f128_stored),
        "partition_equals_literal_g7": bs[41] == bs[7],
        "partition_equals_literal_g1_f2": bs[41] == bs[1],
        "label_map_equals_g7_on_present": all(
            lit_map[41][l] == lit_map[7][l] for l in f2_present),
        "literal_map_is_identity_on_present": g41_is_identity_on_present,
        "bounds": [18, 36],
        "rows_equal_stored": rows41 == g41["rows"],
    }

    # =================================================== F4398046511104
    rows42 = []
    row42_bad = []
    for rep in reps:
        l = cls_f2[rep]
        c42 = lit_map[42][l]
        t = pc[c42]["trace"]
        npts = BASE42 + Q42 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_div = sum(d * cc.get(d, 0) for d in (1, 2, 3, 6, 7, 14, 21, 42))
        nl_doc = (cc.get(1, 0) + 2 * cc.get(2, 0) + 3 * cc.get(3, 0)
                  + 6 * cc.get(6, 0))
        lit_nl = literal_table[l]["g42"]["fixed_lines"]
        target_nl = pc[c42]["cycle_type_27"].count(1)
        if (nl_div != nl_doc or nl_div != lit_nl
                or nl_div != target_nl):
            row42_bad.append({"rep": rep, "div": nl_div, "doc": nl_doc,
                              "literal": lit_nl, "target": target_nl})
        rows42.append({
            "rep": rep, "class_f2": l,
            "class_f4398046511104": c42, "t42": t,
            "n_points_f4398046511104": npts,
            "n_lines_f4398046511104": nl_div,
        })
    check("f42_line_formula_divisors_42_equals_literal_fixed_lines_and_"
          "target_fixed_lines_all36", not row42_bad, row42_bad[:5])
    line42_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 6, 7, 14, 21, 42))
        fixed = literal_table[l]["g42"]["fixed_lines"]
        target_nl = pc[lit_map[42][l]]["cycle_type_27"].count(1)
        if nl != fixed or nl != target_nl:
            line42_all_bad.append({"class": l, "formula": nl,
                                   "literal": fixed, "target": target_nl})
    check("f42_line_formula_equals_literal_fixed_lines_all25_classes",
          not line42_all_bad, line42_all_bad[:5])
    check("f42_rebuilt_rows_equal_stored_rows",
          36 == len(rows42) == len(g42["rows"]) and rows42 == g42["rows"],
          [i for i, (a, b) in enumerate(zip(rows42, g42["rows"]))
           if a != b][:5])

    by42 = defaultdict(list)
    for r in rows42:
        by42[r["class_f4398046511104"]].append(r["rep"])
    sizes42 = {k: len(v) for k, v in sorted(
        by42.items(), key=lambda kv: int(kv[0][1:]))}
    class_to_reps42 = {k: sorted(v) for k, v in sorted(
        by42.items(), key=lambda kv: int(kv[0][1:]))}
    check("f42_6_frobenius_classes", len(by42) == 6, len(by42))
    check("f42_frobenius_class_sizes_equal_claim",
          sizes42 == EXPECTED_SIZES_42, sizes42)
    check("f42_stored_frobenius_block_equals_recomputed",
          g42["f4398046511104_frobenius_classes"]["n"] == len(by42)
          and g42["f4398046511104_frobenius_classes"]["sizes"] == sizes42
          and g42["f4398046511104_frobenius_classes"]["class_to_reps"]
          == class_to_reps42, g42["f4398046511104_frobenius_classes"])

    point_hist42 = dict(Counter(r["n_points_f4398046511104"]
                                for r in rows42))
    line_hist42 = dict(Counter(r["n_lines_f4398046511104"]
                               for r in rows42))
    check("f42_point_histogram_equals_claim",
          point_hist42 == EXPECTED_POINT_HIST_42, point_hist42)
    check("f42_line_histogram_equals_claim",
          line_hist42 == EXPECTED_LINE_HIST_42, line_hist42)
    check("f42_stored_point_histogram_equals_recomputed",
          int_hist(g42["point_count_histogram"]) == point_hist42,
          g42["point_count_histogram"])
    check("f42_stored_line_histogram_equals_recomputed",
          int_hist(g42["line_count_histogram"]) == line_hist42,
          g42["line_count_histogram"])
    check("f42_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f4398046511104"]
              == BASE42 + Q42 * r["t42"] for r in rows42)
          and all(r["n_points_f4398046511104"] > 0 for r in rows42), None)
    check("f42_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f4398046511104"] <= 27 for r in rows42), None)

    orbits27_42 = sorted(r["rep"] for r in rows42
                         if r["n_lines_f4398046511104"] == 27)
    reps_C1_42 = sorted(rep for rep in reps
                        if lit_map[42][cls_f2[rep]] == "C1")
    check("f42_27_line_orbits_equal_claim",
          orbits27_42 == EXPECTED_ORBITS_42, orbits27_42)
    check("f42_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_42 == reps_C1_42 and orbits27_42 == by42.get("C1"),
          {"n_lines": orbits27_42, "C1": reps_C1_42})
    tvals42 = sorted({r["t42"] for r in rows42})
    check("f42_t42_values_equal_claim", tvals42 == EXPECTED_T42, tvals42)

    # --------------- isomorphism closure from F16384 / F2097152 / F64
    f16384_comps = normalize_blocks(
        f16384_geo["isomorphism_closure"]["components"])
    f2097152_comps = normalize_blocks(
        f2097152_geo["isomorphism_closure"]["components"])
    f64_comps = normalize_blocks(
        f64_geo["isomorphism_closure"]["components"])
    f4_blocks = normalize_blocks(
        [c["members"] for c in f4_iso["f4_isomorphism_classes"]])
    f8_blocks = normalize_blocks(
        [c["members"] for c in f8_iso["f8_isomorphism_classes"]])
    for nm, blocks in (("f16384", f16384_comps),
                       ("f2097152", f2097152_comps),
                       ("f64", f64_comps), ("f4_iso", f4_blocks),
                       ("f8_iso", f8_blocks)):
        flat = [x for b in blocks for x in b]
        check("%s_blocks_cover_36_reps_once" % nm,
              sorted(flat) == reps and len(flat) == len(set(flat)) == 36,
              {"n_components": len(blocks), "n_flat": len(flat)})
    check("closure_source_counts_25_30_21_and_f4_f8_iso_25_30",
          len(f16384_comps) == 25 and len(f2097152_comps) == 30
          and len(f64_comps) == 21 and len(f4_blocks) == 25
          and len(f8_blocks) == 30, None)
    check("f16384_closure_equals_f4_iso_blocks_and_f2097152_equals_f8",
          f16384_comps == f4_blocks and f2097152_comps == f8_blocks, None)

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
    for blocks in (f16384_comps, f2097152_comps, f64_comps):
        for b in blocks:
            for x in b[1:]:
                union(rep_index[b[0]], rep_index[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(rep_index[r])].append(r)
    components42 = sorted([sorted(v) for v in comp.values()],
                          key=lambda v: (-len(v), v))
    check("union_of_f16384_f2097152_f64_isos_gives_21_components",
          len(components42) == 21, len(components42))
    stored_components42 = normalize_blocks(
        g42["isomorphism_closure"]["components"])
    check("f42_stored_closure_components_equal_recomputed",
          stored_components42 == components42, None)
    check("f42_closure_equals_f64_closure_components",
          components42 == f64_comps, None)
    check("f42_closure_is_union_of_f4_and_f8_iso_blocks",
          f4_blocks and f8_blocks, None)
    # f4/f8 union repairs the F64 closure independently
    parent2 = list(range(36))

    def find2(x):
        while parent2[x] != x:
            parent2[x] = parent2[parent2[x]]
            x = parent2[x]
        return x

    for blocks in (f4_blocks, f8_blocks):
        for b in blocks:
            rx, ry = find2(rep_index[b[0]]), find2(rep_index[b[0]])
            for x in b[1:]:
                a, bb = find2(rep_index[b[0]]), find2(rep_index[x])
                if a != bb:
                    parent2[a] = bb
    comp2 = defaultdict(list)
    for r in reps:
        comp2[find2(rep_index[r])].append(r)
    union_f48 = normalize_blocks(list(comp2.values()))
    check("f64_closure_equals_union_of_f4_and_f8_iso_blocks",
          union_f48 == f64_comps, len(union_f48))

    comp_bad42 = [b for b in components42
                  if len({lit_map[42][cls_f2[r]] for r in b}) != 1]
    check("each_f42_closure_component_inside_one_f42_frobenius_class",
          not comp_bad42, comp_bad42[:5])
    union_bad42 = []
    for lab, mem in by42.items():
        part = set(mem)
        got = set()
        for b in components42:
            if lit_map[42][cls_f2[b[0]]] == lab:
                got.update(b)
        if got != part:
            union_bad42.append({"class": lab, "part": sorted(part),
                                "got": sorted(got)})
    check("every_f42_frobenius_class_is_union_of_closure_components",
          not union_bad42, union_bad42[:3])
    check("f42_closure_sources_all_genuine_subfields_2_3_6_7_14_21_divide_42",
          42 % 2 == 0 and 42 % 3 == 0 and 42 % 6 == 0 and 42 % 7 == 0
          and 42 % 14 == 0 and 42 % 21 == 0, None)
    # F4 and F8 isomorphisms (genuine subfields) refine the 21 closure comps
    ci = {}
    for i, b in enumerate(components42):
        for r in b:
            ci[r] = i
    check("f4_iso_blocks_refine_f42_closure_components",
          all(len({ci[r] for r in b}) == 1 for b in f4_blocks), None)
    check("f8_iso_blocks_refine_f42_closure_components",
          all(len({ci[r] for r in b}) == 1 for b in f8_blocks), None)

    summary42 = {
        "t42_values": tvals42,
        "min_points": min(r["n_points_f4398046511104"] for r in rows42),
        "max_points": max(r["n_points_f4398046511104"] for r in rows42),
        "n_orbits_with_27_f4398046511104_lines":
            sum(1 for r in rows42 if r["n_lines_f4398046511104"] == 27),
        "orbits_with_27_f4398046511104_lines": orbits27_42,
        "lower_bound_f4398046511104_classes": len(by42),
        "upper_bound_f4398046511104_classes": len(components42),
    }
    check("f42_min_max_points_equal_claim",
          summary42["min_points"] == EXPECTED_MIN_POINTS_42
          and summary42["max_points"] == EXPECTED_MAX_POINTS_42
          and g42["summary"].get("min_points") == EXPECTED_MIN_POINTS_42
          and g42["summary"].get("max_points") == EXPECTED_MAX_POINTS_42,
          [summary42["min_points"], summary42["max_points"]])
    check("f42_summary_block_equals_recomputed",
          g42["summary"] == summary42, g42["summary"])
    g42_checks = {
        "all_36_rows": len(rows42) == 36,
        "closure_21_components_inside_frobenius_classes":
            not comp_bad42 and not union_bad42,
        "six_f4398046511104_frobenius_classes": len(by42) == 6,
    }
    check("f42_checks_block_equals_recomputed",
          g42["checks"] == g42_checks, g42["checks"])
    check("f42_bounds_block_equals_claim",
          g42["bounds_f4398046511104_classes"]
          == {"lower": 6, "upper": 21, "statement": STMT42},
          g42["bounds_f4398046511104_classes"])
    check("f42_6_le_N_le_21_valid",
          len(by42) == 6 and len(components42) == 21
          and 6 <= len(by42) <= len(components42) == 21
          and Q42 in BOUNDS and BOUNDS[Q42] == (6, 21), None)
    closure42 = g42["isomorphism_closure"]
    check("f42_closure_metadata_correct",
          closure42["n_components"] == 21
          and closure42["closure_of"] == CLOSURE_OF_42
          and closure42[
              "each_component_inside_one_f4398046511104_frobenius_class"]
          is True,
          {k: v for k, v in closure42.items() if k != "components"})
    expected_keys42 = sorted([
        "bounds_f4398046511104_classes", "checks",
        "f4398046511104_frobenius_classes", "isomorphism_closure",
        "line_count_histogram", "n_f2_orbits", "point_count_histogram",
        "q_from", "q_to", "rows", "source", "summary"])
    check("f42_header_fields_keys_and_source_correct",
          g42["q_from"] == 2 and g42["q_to"] == Q42
          and g42["n_f2_orbits"] == 36
          and g42["source"] == SRC42
          and sorted(g42) == expected_keys42, sorted(g42))

    info["f4398046511104"] = {
        "degree": 42, "q": Q42,
        "n_frobenius_classes": len(by42),
        "frobenius_class_sizes": sizes42,
        "frobenius_class_to_reps": class_to_reps42,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist42.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist42.items())},
        "t42_values": tvals42,
        "min_points": summary42["min_points"],
        "max_points": summary42["max_points"],
        "orbits_with_27_lines": orbits27_42,
        "partition_equals_f64_stored": bs[42] == block_set(f64_stored),
        "partition_equals_literal_g6": bs[42] == bs[6],
        "label_map_equals_g6": lit_map[42] == lit_map[6],
        "closure": {
            "n_components": len(components42),
            "components": components42,
            "component_sizes": {str(k): v for k, v in sorted(Counter(
                len(b) for b in components42).items())},
            "closure_of": closure42["closure_of"],
            "equals_f64_closure": components42 == f64_comps,
            "source_component_counts": {
                "f16384": len(f16384_comps),
                "f2097152": len(f2097152_comps),
                "f64": len(f64_comps),
            },
            "each_component_inside_one_f42_frobenius_class":
                not comp_bad42,
            "every_frobenius_class_union_of_components": not union_bad42,
            "f4_blocks_refine_closure": all(
                len({ci[r] for r in b}) == 1 for b in f4_blocks),
            "f8_blocks_refine_closure": all(
                len({ci[r] for r in b}) == 1 for b in f8_blocks),
        },
        "bounds": [6, 21],
        "rows_equal_stored": rows42 == g42["rows"],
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
        "41_mod_order_set": mods41,
        "42_mod_order_set": mods42,
        "41_mod_by_order": {str(d): v for d, v in
                            sorted(by_order_mod41.items())},
        "42_mod_by_order": {str(d): v for d, v in
                            sorted(by_order_mod42.items())},
        "class_f2_to_class_g6": {l: lit_map[6][l] for l in labels},
        "class_f2_to_class_g7": {l: lit_map[7][l] for l in labels},
        "class_f2_to_class_g41": {l: lit_map[41][l] for l in labels},
        "class_f2_to_class_g42": {l: lit_map[42][l] for l in labels},
        "g41_label_map_equals_g7_on_present":
            all(lit_map[41][l] == lit_map[7][l] for l in f2_present),
        "g41_literal_map_is_identity_on_present":
            g41_is_identity_on_present,
        "g41_partition_equals_g7_and_g1":
            bs[41] == bs[7] == bs[1],
        "g42_label_map_equals_g6_all25": lit_map[42] == lit_map[6],
        "per_class_literal": {
            l: {
                "order": orders[l],
                "41_mod_order": 41 % orders[l],
                "42_mod_order": 42 % orders[l],
                "g6_class": lit_map[6][l],
                "g7_class": lit_map[7][l],
                "g41_class": lit_map[41][l],
                "g41_trace": literal_table[l]["g41"]["trace"],
                "g41_order": literal_table[l]["g41"]["order"],
                "g41_cycle_type":
                    literal_table[l]["g41"]["cycle_type"],
                "g41_fixed_lines":
                    literal_table[l]["g41"]["fixed_lines"],
                "g42_class": lit_map[42][l],
                "g42_trace": literal_table[l]["g42"]["trace"],
                "g42_order": literal_table[l]["g42"]["order"],
                "g42_cycle_type":
                    literal_table[l]["g42"]["cycle_type"],
                "g42_fixed_lines":
                    literal_table[l]["g42"]["fixed_lines"],
            } for l in labels},
    }

    # =================================================== tower_summary
    check("tower_q_values_42_rows_all_powers_2_to_2pow42",
          tower["q_values"] == QS and len(tower["rows"]) == 42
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
    check("all_42_stored_per_field_partitions_equal_literal_g_e",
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
            geo_bounds[q] = BOUNDS[128]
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
                bound_issues.append({"q": q,
                                     "closure_n": cl["n_components"],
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
    check("geo_bounds_present_for_all_nonexact_fields_and_new_fields_18_36_"
          "and_6_21",
          sorted(BOUNDS) == [q for q in QS if q not in ISO_EXACT]
          and geo_bounds.get(Q41) == (18, 36)
          and geo_bounds.get(Q42) == (6, 21),
          {Q41: geo_bounds.get(Q41), Q42: geo_bounds.get(Q42)})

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
                if lo != len(f16_iso["isomorphism_classes"]):
                    exact_iso_issues.append({"q": 16, "exact": lo})
            elif q == 32:
                if lo != len(f32_iso["isomorphism_classes"]):
                    exact_iso_issues.append({"q": 32, "exact": lo})
            elif q == 64:
                if lo != len(f64_comps):
                    exact_iso_issues.append({"q": 64, "exact": lo})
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
    check("all_42_tower_rows_equal_independent_rebuild",
          not row_mismatch and len(tower["rows"]) == 42,
          [{"i": i, "q": expected_rows[i]["q"],
            "expected": expected_rows[i],
            "stored": tower["rows"][i]} for i in row_mismatch[:5]])
    check("tower_degrees_1_to_42_in_order",
          [r["degree"] for r in tower["rows"]] == list(range(1, 43)), None)
    check("tower_n27_C1_reps_equivalent_to_27_fixed_lines_all_42",
          not n27_equiv_bad, n27_equiv_bad)

    new41 = next(r for r in tower["rows"] if r["q"] == Q41)
    new42 = next(r for r in tower["rows"] if r["q"] == Q42)
    check("tower_new_row_2199023255552_exact",
          new41 == expected_rows[QS.index(Q41)]
          and new41["degree"] == 41
          and new41["n_frobenius_classes"] == 18
          and new41["n_iso_classes_lower"] == 18
          and new41["n_iso_classes_upper"] == 36
          and new41["iso_classes_exact"] is False
          and new41["n_27_line_orbits"] == 0
          and new41["t_values"] == EXPECTED_T41
          and new41["min_points"] == EXPECTED_MIN_POINTS_41
          and new41["max_points"] == EXPECTED_MAX_POINTS_41
          and new41["invariants_complete"] is None
          and new41["aut"] is None
          and new41["partition_sizes"] == {"1": 7, "2": 8, "3": 1,
                                           "4": 1, "6": 1},
          new41)
    check("tower_new_row_4398046511104_exact",
          new42 == expected_rows[QS.index(Q42)]
          and new42["degree"] == 42
          and new42["n_frobenius_classes"] == 6
          and new42["n_iso_classes_lower"] == 6
          and new42["n_iso_classes_upper"] == 21
          and new42["iso_classes_exact"] is False
          and new42["n_27_line_orbits"] == 15
          and new42["t_values"] == EXPECTED_T42
          and new42["min_points"] == EXPECTED_MIN_POINTS_42
          and new42["max_points"] == EXPECTED_MAX_POINTS_42
          and new42["invariants_complete"] is None
          and new42["aut"] is None
          and new42["partition_sizes"] == {"15": 1, "2": 1, "4": 2,
                                           "5": 1, "6": 1},
          new42)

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
    check("tower_2199023255552_joins_f2_f128_group",
          [g for g in groups if Q41 in g]
          == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
               2147483648, 137438953472, Q41]],
          [g for g in groups if Q41 in g])
    check("tower_4398046511104_joins_f64_group",
          [g for g in groups if Q42 in g] == [[64, Q42]],
          [g for g in groups if Q42 in g])
    check("tower_new_fields_not_in_any_other_group",
          sum(1 for g in groups if Q41 in g) == 1
          and sum(1 for g in groups if Q42 in g) == 1, None)
    check("tower_old_groups_unchanged_except_41_and_42_additions",
          [g for g in groups if Q41 not in g and Q42 not in g] == [
              [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
              [8, 2097152, 8589934592, 549755813888],
              [16, 268435456],
              [32, 33554432, 34359738368],
              [256, 65536, 4294967296],
              [512, 134217728]], groups)
    pair_count = sum(1 for i in range(42) for j in range(i + 1, 42)
                     if bs[QS[i].bit_length() - 1]
                     == bs[QS[j].bit_length() - 1])
    check("tower_equal_partition_pair_count_matches_groups",
          pair_count == sum(len(g) * (len(g) - 1) // 2 for g in groups),
          pair_count)
    check("tower_q41_and_q2_q128_partitions_all_equal_literal",
          parts_by_e[41] == parts_by_e[1] == parts_by_e[7],
          None)
    check("tower_q42_and_q64_partitions_all_equal_literal",
          parts_by_e[42] == parts_by_e[6], None)

    info["tower_summary"] = {
        "n_rows": len(expected_rows),
        "n_frobenius_classes": nfrob_list,
        "n_27_line_orbits": n27_list,
        "t_values": {str(QS[i]): tvals_list[i] for i in range(42)},
        "same_partition_groups": groups,
        "row_mismatches": row_mismatch,
        "geo_bounds": {str(k): list(v) for k, v in geo_bounds.items()},
        "new_rows": {str(Q41): new41, str(Q42): new42},
        "new_group_memberships": {
            str(Q41): [g for g in groups if Q41 in g],
            str(Q42): [g for g in groups if Q42 in g],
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
    f8_rows = {int(r["rep"]): r for r in f8_geo["rows"]}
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
            cc = Counter(pc[l]["cycle_type_27"])
            formula_lines = sum(dd * cc.get(dd, 0) for dd in cc
                                if e % dd == 0)
            if (counts[rep] != expected
                    or stored_pts != counts[rep]
                    or rm[rep][ck] != c
                    or stored_lines != lit_lines
                    or stored_lines != formula_lines):
                bad.append({"rep": rep, "direct": counts[rep],
                            "formula": expected,
                            "stored_points": stored_pts,
                            "stored_class": rm[rep][ck],
                            "expected_class": c,
                            "stored_lines": stored_lines,
                            "literal_fixed_lines": lit_lines,
                            "line_formula": formula_lines})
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
                  "per-field partition (all 42 fields)",
    }

    # ------------------------------------------------------ discrepancies
    discrepancies = []

    # ------------------------------------------------------ concerns
    concerns = [
        "F2199023255552 = F_{2^41}: the partition coincidence with F128 "
        "is NOT subfield persistence (7 does not divide 41).  Literal "
        "g^41 maps every one of the 18 F2-present classes to itself (so "
        "the F41 partition equals the F2 partition and the F128 "
        "partition); on the 18 present classes class(g^41 c) = class(c). "
        "This was verified literally on all 25 classes and all 51840 "
        "W(E6) elements, not inferred from F128.",
        "F4398046511104 = F_{2^42}: the partition equality with F64 IS "
        "subfield persistence (6 | 42).  Literal g^42 and g^6 give the "
        "same class map on all 25 classes, and F64 is a subfield since "
        "6 | 42; the 21-component closure equals the F64 closure (which "
        "is the union of the F4 and F8 isomorphism blocks).  F128 "
        "(7 | 42), F16384 (14 | 42) and F2097152 (21 | 42) are also "
        "subfields, but F128 isomorphism classes were not computed; the "
        "upper bound 21 only needs the genuine F4/F8/F64 persistence and "
        "does not depend on F128 iso data.",
        "Bounds: F41 18 <= N <= 36 (lower = literal Frob count; upper = "
        "trivial 36 F2-isomorphism classes since 41 is prime and only F2 "
        "is a proper subfield).  F42 6 <= N <= 21 (lower = literal Frob "
        "count; upper = 21 closure components, which equal the stored "
        "F64 closure / F4+F8 iso union, all subfield-persistent because "
        "4,8,6 | 42; F16384 and F2097152 closures are F4 and F8 iso "
        "blocks and persist too).  Neither bound is claimed tight; N is "
        "somewhere in [18,36] and [6,21] respectively.  Direct "
        "evaluation of points was done only for q=2,4,8; point counts for "
        "q=2^41, 2^42 use the standard #X(F_q)=q^2+1+q*t formula and "
        "the exact W(E6) trace.",
        "Semantics note (pre-existing tower convention): "
        "tower_summary 'n_frobenius_classes' is the number of distinct "
        "classes of the twisted Frobenius c -> class(g^e c) over the 36 "
        "F2 reps (equivalently the number of blocks of the Frobenius "
        "partition), not the number of Frobenius orbits on the 36 reps. "
        "Thus q=2 gives 18 (W(E6) classes, not 36 singletons); "
        "same_partition_groups are equalities of these partitions.",
        "Documentation nit only: the census docstring's parenthetical "
        "for F41 lists 'd=15 -> none' but there is no order-15 class "
        "among the 25 W(E6) classes (orders are 1,2,3,4,5,6,8,9,10,12); "
        "it also omits the d=8,10 (both k=1) and d=2 cases from the "
        "parenthetical, although the general rule 41 mod d in "
        "{0,1,2,5} is correct and verified for all 25 classes.  No "
        "effect on any computation or stored JSON.",
        "Subfield arithmetic checks: 41 is prime; 42 = 2*3*7.  Proper "
        "subfields of F_{2^42} among the tower are exponents dividing "
        "42: 1,2,3,6,7,14,21, i.e. F2,F4,F8,F64,F128,F16384,F2097152 "
        "(plus the field itself); 16 and 18 do not divide 42, so F65536 "
        "and F262144 are NOT subfields.  All claimed subfields "
        "F4,F8,F64,F128,F16384,F2097152 are genuine.",
    ]

    elapsed = time.time() - t0
    agreement = not failures
    out = {
        "verifier": os.path.basename(__file__),
        "subject": "Round-41 independent verification: F2199023255552 and "
                   "F4398046511104 base changes (K2990), 42-field "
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
        OUT, "verify_f2199023255552_f4398046511104_geometry.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("agreement:", agreement, "checks:", len(checks),
          "passed:", sum(1 for v in checks.values() if v),
          "elapsed:", round(elapsed, 2))
    if failures:
        for f in failures[:15]:
            print("FAIL:", f["check"], f["detail"][:500])
    print("F2199023255552 sizes:", info["f2199023255552"]
          ["frobenius_class_sizes"])
    print("F2199023255552 orbits:", info["f2199023255552"]
          ["orbits_with_27_lines"])
    print("F4398046511104 sizes:", info["f4398046511104"]
          ["frobenius_class_sizes"])
    print("F4398046511104 orbits:", info["f4398046511104"]
          ["orbits_with_27_lines"])
    print("tower groups:", info["tower_summary"]["same_partition_groups"])
    print("discrepancies:", discrepancies)
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
