"""Independent verification of Round-49: F144115188075855872 and
F288230376151711744 base changes (K2998), and the extended 58-field tower
summary (K2977).

Verifies, without importing f144115188075855872_f288230376151711744_census.py
or tower_summary.py:
  output/f144115188075855872_base_change_geometry.json,
  output/f288230376151711744_base_change_geometry.json,
  output/tower_summary.json (58 rows).

Method
------
1. Enumerate W(E6) from e6.generators()/e6.enumerate_group() (51840
   permutations of the 27 lines), label EVERY element by the independent
   signature (order, exact trace from e6.TraceOracle, 27-line cycle type)
   taken from field_spectrum.json.  Check the 25 signatures are unique and
   the literal class sizes equal field_spectrum.json's `size`.
2. For every one of the 51840 elements compute literal g^1,...,g^58 by
   repeated composition (no power-map lookup) and check that the class of
   g^k depends only on the class of g for every k=1..58.  Check literal
   orders, traces and cycle types of g^57 and g^58 (and g^7, g^9, g^14,
   g^21, g^29) against the target class on all 25 classes.
3. Verify the residue/class-map claims literally:
     g^57: 57 mod order in {0,1,2,3,7,9}; k=0 -> C1; k=9 -> power[3]^2
           (= class(g^9)); k=7 -> class(g) (identity); k=3 -> power[3];
           k=2 -> power[2]; k=1 -> c.  Also g^57 = g^3 = g^21 class maps.
     g^58: g^29 acts as identity on all 25 classes, hence g^58=(g^29)^2
           acts as class(g^2)=power[2]; literal class map checked against
           power[2] on all 25 classes, and g^58 = g^2 = g^14 class maps.
4. Rebuild all 36 rows, partitions, point/line histograms, t-value sets,
   27-line orbit lists and bounds for both fields and compare against the
   stored JSONs and hard-coded Round-49 constants.  F144115188075855872's
   partition is compared with literal g^3, g^21 and stored F2097152;
   F288230376151711744's with literal g^2, g^14 and stored F16384.
   Closures: F8-isomorphism classes (30) for F57 and F4-isomorphism
   classes (25) for F58 are rebuilt from the prior-round artifacts, the
   tangent-profile closure stored in f8_base_change_geometry.json is shown
   to equal the F8 isomorphism classes, each closure component is checked
   to lie inside one target Frobenius class, and every target Frobenius
   class to be a union of components -> 12 <= N <= 30 and 10 <= N <= 25.
5. Rebuild all 58 tower_summary rows from the literal class maps g^e
   (q = 2^e, e = 1..58), comparing every field: q, degree, #Frobenius
   classes, exact/bounded iso counts, #27-line orbits, t-values, point range,
   partition sizes, metadata; check stored bounds/closure blocks against the
   literal Frobenius partitions; recompute same_partition_groups and the
   updated groups.
6. Subfield checks: for every divisor pair m | n among 1..58 the F_{2^n}
   Frobenius partition must coarsen the F_{2^m} partition; check the declared
   subfields of F_{2^57} (F8, F524288) and F_{2^58} (F4, F536870912), and
   that F2097152 / F16384 are NOT subfields of F_{2^57} / F_{2^58}.
7. Small-q sanity: direct evaluation of the 36 stored F2 cubic forms at all
   15 nonzero points of F2^4, 85 points of P^3(F4) and 585 points of
   P^3(F8), checking q^2+1+q*t against the stored q=2/F4/F8 geometry rows.

Writes only output/verify_f144115188075855872_f288230376151711744_geometry.json.
Run:  uv run --locked python -B verify_f144115188075855872_f288230376151711744_geometry.py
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
Q57 = 144115188075855872        # 2^57
Q58 = 288230376151711744        # 2^58
BASE57 = Q57 * Q57 + 1
BASE58 = Q58 * Q58 + 1
QS = [2 ** e for e in range(1, 59)]   # 58 values, q=2^e, e=1..58

# ---------------------------------------------------------------- Round-49
# hard-coded claims (so a changed JSON cannot move the target).
EXPECTED_SIZES_57 = {
    "C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2, "C15": 2,
    "C16": 4, "C17": 3, "C18": 2, "C19": 3, "C20": 6, "C25": 2,
}
EXPECTED_POINT_HIST_57 = {
    20769187434139310225891609165168641: 2,
    20769187434139310370006797241024513: 7,
    20769187434139310514121985316880385: 2,
    20769187434139310658237173392736257: 9,
    20769187434139310802352361468592129: 2,
    20769187434139310946467549544448001: 8,
    20769187434139311234697925696159745: 4,
    20769187434139311522928301847871489: 2,
}
EXPECTED_LINE_HIST_57 = {0: 4, 1: 9, 2: 2, 3: 11, 5: 2, 7: 2,
                         15: 4, 27: 2}
EXPECTED_T57 = [-2, -1, 0, 1, 2, 3, 5, 7]
EXPECTED_ORBITS_27_57 = [66912, 67195]
EXPECTED_MIN_POINTS_57 = 20769187434139310225891609165168641
EXPECTED_MAX_POINTS_57 = 20769187434139311522928301847871489
STMT57 = ("12 <= N_F144115188075855872 <= 30 (F144115188075855872-Frobenius "
          "classes; F8 closure 30)")
CLOSURE57_OF = ("F8-isomorphism classes (30; persist since F8 subset "
                "F144115188075855872); F524288 iso classes not stored")

EXPECTED_SIZES_58 = {
    "C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2, "C9": 4,
    "C11": 2, "C12": 4, "C14": 2, "C15": 4,
}
EXPECTED_POINT_HIST_58 = {
    83076749736557241480027188964098049: 2,
    83076749736557242056487941267521537: 2,
    83076749736557242344718317419233281: 6,
    83076749736557242632948693570945025: 8,
    83076749736557242921179069722656769: 9,
    83076749736557243209409445874368513: 7,
    83076749736557244074100574329503745: 2,
}
EXPECTED_LINE_HIST_58 = {0: 12, 1: 2, 2: 4, 3: 6, 7: 3, 9: 7, 27: 2}
EXPECTED_T58 = [-2, 0, 1, 2, 3, 4, 7]
EXPECTED_ORBITS_27_58 = [66880, 66881]
EXPECTED_MIN_POINTS_58 = 83076749736557241480027188964098049
EXPECTED_MAX_POINTS_58 = 83076749736557244074100574329503745
STMT58 = ("10 <= N_F288230376151711744 <= 25 (F288230376151711744-Frobenius "
          "classes; F4 closure 25)")
CLOSURE58_OF = ("F4-isomorphisms (25 classes; persist since F4 subset "
                "F288230376151711744); F536870912 iso classes not stored")

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648, 137438953472, 2199023255552, 8796093022208,
     140737488355328, 562949953421312, 9007199254740992],
    [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
     70368744177664, 288230376151711744],
    [8, 2097152, 8589934592, 549755813888, 2251799813685248,
     144115188075855872],
    [16, 268435456, 17592186044416, 4503599627370496],
    [32, 33554432, 34359738368, 36028797018963968],
    [64, 4398046511104],
    [256, 65536, 4294967296, 72057594037927936],
    [512, 134217728],
    [1024, 1125899906842624],
    [262144, 18014398509481984],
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
    562949953421312: (18, 36), 1125899906842624: (9, 24),
    2251799813685248: (12, 30), 4503599627370496: (7, 25),
    9007199254740992: (18, 36), 18014398509481984: (5, 21),
    36028797018963968: (17, 35), 72057594037927936: (6, 22),
    144115188075855872: (12, 30), 288230376151711744: (10, 25),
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

EXPECTED_KEYS_GEOM = [
    "bounds_%s_classes", "checks", "%s_frobenius_classes",
    "isomorphism_closure", "line_count_histogram", "n_f2_orbits",
    "partition_equals_%s", "point_count_histogram", "q_from", "q_to",
    "rows", "source", "summary",
]

INPUT_FIELDS = [
    "f2_isomorphism_classes.json", "field_spectrum.json",
    "class_power_map.json", "q2_geometric_fingerprints.json",
    "f4_base_change_geometry.json", "f8_base_change_geometry.json",
    "f8_isomorphism_classes.json", "f4_isomorphism_classes.json",
    "f16384_base_change_geometry.json", "f2097152_base_change_geometry.json",
    "f144115188075855872_base_change_geometry.json",
    "f288230376151711744_base_change_geometry.json", "tower_summary.json",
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
    f8_geo = load_json("f8_base_change_geometry.json")
    f8_iso = load_json("f8_isomorphism_classes.json")
    f4_iso = load_json("f4_isomorphism_classes.json")
    f2097_geo = load_json("f2097152_base_change_geometry.json")
    f16384_geo = load_json("f16384_base_change_geometry.json")
    g57 = load_json("f144115188075855872_base_change_geometry.json")
    g58 = load_json("f288230376151711744_base_change_geometry.json")
    tower = load_json("tower_summary.json")
    field_geo = {q: load_json("f%d_base_change_geometry.json" % q)
                 for q in QS if q >= 8}

    input_names = ["f144115188075855872_f288230376151711744_census.py",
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
    check("f57_is_2pow57_57_equals_3_times_19",
          Q57 == 2 ** 57 and 57 == 3 * 19 and is_prime(3) and is_prime(19),
          (Q57, 57))
    check("f58_is_2pow58_58_equals_2_times_29",
          Q58 == 2 ** 58 and 58 == 2 * 29 and is_prime(2) and is_prime(29),
          (Q58, 58))

    def subfields_in_tower(Q):
        eQ = Q.bit_length() - 1
        assert Q == 2 ** eQ
        return sorted(q for q in QS
                      if q < Q and eQ % (q.bit_length() - 1) == 0)

    sub57 = subfields_in_tower(Q57)
    sub58 = subfields_in_tower(Q58)
    check("f57_proper_subfields_among_tower_exactly_F2_F8_F524288",
          sub57 == [2, 8, 524288], sub57)
    check("f58_proper_subfields_among_tower_exactly_F2_F4_F536870912",
          sub58 == [2, 4, 536870912], sub58)
    check("f57_contains_F8_3_divides_57_and_F524288_19_divides_57",
          57 % 3 == 0 and 57 % 19 == 0
          and 8 in sub57 and 524288 in sub57, {"3": 57 % 3, "19": 57 % 19})
    check("f58_contains_F4_2_divides_58_and_F536870912_29_divides_58",
          58 % 2 == 0 and 58 % 29 == 0
          and 4 in sub58 and 536870912 in sub58,
          {"2": 58 % 2, "29": 58 % 29})
    check("F2097152_not_subfield_of_F57_21_divides_not_57",
          21 not in sub57 and 57 % 21 != 0 and 57 % 7 != 0,
          {"57_mod_21": 57 % 21})
    check("F16384_not_subfield_of_F58_14_divides_not_58",
          14 not in sub58 and 58 % 14 != 0 and 58 % 7 != 0,
          {"58_mod_14": 58 % 14})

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

    # -------------------- literal g^1..g^58 over ALL 51840 elements
    powers = {k: [-1] * nG for k in range(1, 59)}
    for i, p in enumerate(elements):
        powers[1][i] = elem_label_idx[i]
        cur = p
        for k in range(2, 59):
            cur = e6.compose(cur, p)
            powers[k][i] = elem_label_idx[perm_to_index[cur]]
    check("literal_powers_g1_to_g58_all_51840_stay_in_25_classes",
          all(0 <= powers[k][i] for k in range(1, 59)
              for i in range(nG)), None)

    lit_idx = {k: [powers[k][rep_element_index[l]] for l in labels]
               for k in range(1, 59)}
    const_bad = []
    for k in range(1, 59):
        row = powers[k]
        lk = lit_idx[k]
        for i in range(nG):
            if row[i] != lk[elem_label_idx[i]]:
                const_bad.append({"k": k, "i": i})
                break
    check("literal_power_class_map_constant_on_all_51840_elements_k1_58",
          not const_bad, const_bad)
    lit_map = {k: {labels[a]: labels[lit_idx[k][a]] for a in range(NCLS)}
               for k in range(1, 59)}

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
    rep_keys = (1, 2, 3, 7, 9, 14, 21, 29, 57, 58)
    literal_table = {}
    for l in labels:
        p = elements[rep_element_index[l]]
        row = {"class": l, "order": pc[l]["order"],
               "trace": pc[l]["trace"],
               "cycle_type": list(pc[l]["cycle_type_27"])}
        cur = p
        for k in range(1, 59):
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
    check("literal_g57_and_g58_signatures_exact_all25_classes",
          all(literal_table[l]["g57"]["class"] == lit_map[57][l]
              and literal_table[l]["g58"]["class"] == lit_map[58][l]
              for l in labels), None)

    # --------------------- order / residue / class-map claim checks
    mods57 = sorted({57 % orders[l] for l in labels})
    mods58 = sorted({58 % orders[l] for l in labels})
    check("57_mod_order_values_are_0_1_2_3_7_9",
          mods57 == [0, 1, 2, 3, 7, 9], mods57)
    check("58_mod_order_values_are_0_1_2_3_4_8_10",
          mods58 == [0, 1, 2, 3, 4, 8, 10], mods58)
    by_order_mod57 = {d: 57 % d for d in sorted(set(orders.values()))}
    by_order_mod58 = {d: 58 % d for d in sorted(set(orders.values()))}
    check("57_mod_order_by_order_matches_claim",
          by_order_mod57 == {1: 0, 2: 1, 3: 0, 4: 1, 5: 2,
                             6: 3, 8: 1, 9: 3, 10: 7, 12: 9},
          by_order_mod57)
    check("58_mod_order_by_order_matches_order_table",
          by_order_mod58 == {1: 0, 2: 0, 3: 1, 4: 2, 5: 3,
                             6: 4, 8: 2, 9: 4, 10: 8, 12: 10},
          by_order_mod58)

    check("g57_equals_g_k_with_k_57_mod_order_all25",
          all(lit_map[57][l]
              == ("C1" if 57 % orders[l] == 0
                  else lit_map[57 % orders[l]][l]) for l in labels), None)
    check("g58_equals_g_k_with_k_58_mod_order_all25",
          all(lit_map[58][l]
              == ("C1" if 58 % orders[l] == 0
                  else lit_map[58 % orders[l]][l]) for l in labels), None)

    cls9_ok = {l: (lit_map[9][l] == pm["power"]["3"][pm["power"]["3"][l]])
               for l in labels}
    check("literal_g9_class_map_equals_power3_of_power3_all25",
          all(cls9_ok.values()),
          {l: [lit_map[9][l], pm["power"]["3"][pm["power"]["3"][l]]]
           for l in labels if not cls9_ok[l]})
    check("literal_g7_class_map_is_identity_all25",
          all(lit_map[7][l] == l for l in labels),
          {l: lit_map[7][l] for l in labels if lit_map[7][l] != l})
    check("literal_g3_equals_power3_all25",
          all(lit_map[3][l] == pm["power"]["3"][l] for l in labels),
          {l: [lit_map[3][l], pm["power"]["3"][l]] for l in labels
           if lit_map[3][l] != pm["power"]["3"][l]})
    check("literal_g2_equals_power2_all25",
          all(lit_map[2][l] == pm["power"]["2"][l] for l in labels),
          {l: [lit_map[2][l], pm["power"]["2"][l]] for l in labels
           if lit_map[2][l] != pm["power"]["2"][l]})
    check("literal_g29_class_map_is_identity_all25",
          all(lit_map[29][l] == l for l in labels),
          {l: lit_map[29][l] for l in labels if lit_map[29][l] != l})
    check("literal_g58_equals_power2_all25",
          all(lit_map[58][l] == pm["power"]["2"][l] for l in labels),
          {l: [lit_map[58][l], pm["power"]["2"][l]] for l in labels
           if lit_map[58][l] != pm["power"]["2"][l]})

    def formula57(l):
        d = orders[l]
        k = 57 % d
        if k == 0:
            return "C1"
        if k == 9:
            return pm["power"]["3"][pm["power"]["3"][l]]
        if k == 7:
            return l
        return pm["power"][str(k)][l]

    def formula58(l):
        return pm["power"]["2"][l]

    bad_formula57 = {l: [lit_map[57][l], formula57(l)] for l in labels
                     if lit_map[57][l] != formula57(l)}
    bad_formula58 = {l: [lit_map[58][l], formula58(l)] for l in labels
                     if lit_map[58][l] != formula58(l)}
    check("literal_g57_equals_census_k_rule_formula_all25",
          not bad_formula57, bad_formula57)
    check("literal_g58_equals_census_power2_formula_all25",
          not bad_formula58, bad_formula58)

    k9_classes = sorted(l for l in labels if 57 % orders[l] == 9)
    check("g57_k9_equals_class_g9_equals_power3_squared_all25",
          bool(k9_classes)
          and all(lit_map[57][l] == pm["power"]["3"][pm["power"]["3"][l]]
                  for l in k9_classes),
          {l: [lit_map[57][l],
               pm["power"]["3"][pm["power"]["3"][l]]]
           for l in k9_classes})
    k7_classes = sorted(l for l in labels if 57 % orders[l] == 7)
    check("g57_k7_equals_class_g_all25",
          bool(k7_classes) and all(lit_map[57][l] == l
                                   for l in k7_classes),
          {l: lit_map[57][l] for l in k7_classes if lit_map[57][l] != l})
    k3_classes_57 = sorted(l for l in labels if 57 % orders[l] == 3)
    check("g57_k3_equals_power3_all25",
          bool(k3_classes_57)
          and all(lit_map[57][l] == pm["power"]["3"][l]
                  for l in k3_classes_57),
          {l: lit_map[57][l] for l in k3_classes_57})
    k2_classes_57 = sorted(l for l in labels if 57 % orders[l] == 2)
    check("g57_k2_equals_power2_all25",
          bool(k2_classes_57)
          and all(lit_map[57][l] == pm["power"]["2"][l]
                  for l in k2_classes_57),
          {l: lit_map[57][l] for l in k2_classes_57})
    check("g57_k1_equals_c_all25",
          all(lit_map[57][l] == l for l in labels if 57 % orders[l] == 1),
          None)
    check("g57_identity_iff_order_divides_57_all25",
          all((lit_map[57][l] == "C1") == (57 % orders[l] == 0)
              for l in labels), None)
    check("g58_identity_iff_order_divides_58_all25",
          all((lit_map[58][l] == "C1") == (58 % orders[l] == 0)
              for l in labels), None)
    check("g58_class_map_equals_g2_class_map_all25",
          all(lit_map[58][l] == lit_map[2][l] for l in labels), None)
    check("g58_class_map_equals_g14_class_map_all25",
          all(lit_map[58][l] == lit_map[14][l] for l in labels),
          {l: [lit_map[58][l], lit_map[14][l]] for l in labels
           if lit_map[58][l] != lit_map[14][l]})
    check("g57_class_map_equals_g3_class_map_all25",
          all(lit_map[57][l] == lit_map[3][l] for l in labels), None)
    check("g57_class_map_equals_g21_class_map_all25",
          all(lit_map[57][l] == lit_map[21][l] for l in labels),
          {l: [lit_map[57][l], lit_map[21][l]] for l in labels
           if lit_map[57][l] != lit_map[21][l]})

    def literal_fixed_lines(l, k):
        return literal_table[l]["g%d" % k]["fixed_lines"]

    # =================================================== F144115188075855872
    part57 = blocks_from_lit(lit_map[57], iso)
    part8 = blocks_from_lit(lit_map[3], iso)
    part21 = blocks_from_lit(lit_map[21], iso)
    f2097_part = {k: sorted(v) for k, v in
                  f2097_geo["f2097152_frobenius_classes"]
                  ["class_to_reps"].items()}
    sizes57 = {k: len(v) for k, v in sorted(
        part57.items(), key=lambda kv: int(kv[0][1:]))}
    check("f57_stored_partition_equals_literal_g57_partition",
          {k: sorted(v) for k, v in
           g57["f144115188075855872_frobenius_classes"]
           ["class_to_reps"].items()} == part57, None)
    check("f57_12_frobenius_classes", len(part57) == 12, len(part57))
    check("f57_frobenius_class_sizes_equal_claim",
          sizes57 == EXPECTED_SIZES_57, sizes57)
    check("f57_stored_frobenius_block_equals_recomputed",
          g57["f144115188075855872_frobenius_classes"]["n"] == len(part57)
          and g57["f144115188075855872_frobenius_classes"]["sizes"]
          == sizes57
          and g57["f144115188075855872_frobenius_classes"]
          ["class_to_reps"] == part57,
          g57["f144115188075855872_frobenius_classes"])
    check("f57_partition_equals_literal_g3_partition_subfield_F8",
          part57 == part8, None)
    check("f57_partition_equals_literal_g21_partition",
          part57 == part21, None)
    check("f57_partition_equals_f2097152_partition_claim",
          part57 == f2097_part, None)
    check("f2097152_stored_partition_equals_literal_g21_partition",
          f2097_part == part21, None)
    check("f57_partition_equals_f2097152_flag_true",
          g57["partition_equals_f2097152"] is True,
          g57["partition_equals_f2097152"])

    rows57 = []
    line_formula_bad57 = []
    for rep in reps:
        l = cls_f2[rep]
        c57 = lit_map[57][l]
        t = pc[c57]["trace"]
        npts = BASE57 + Q57 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_decl = cc.get(1, 0) + 3 * cc.get(3, 0) + 19 * cc.get(19, 0)
        nl_gen = sum(d * cc.get(d, 0) for d in (1, 3, 19, 57))
        nl_lit = literal_fixed_lines(l, 57)
        if not (nl_decl == nl_gen == nl_lit) or 57 in cc:
            line_formula_bad57.append({"rep": rep, "class": l,
                                       "decl": nl_decl, "general": nl_gen,
                                       "literal": nl_lit})
        rows57.append({
            "rep": rep, "class_f2": l,
            "class_f144115188075855872": c57, "t57": t,
            "n_points_f144115188075855872": npts,
            "n_lines_f144115188075855872": nl_decl,
        })
    check("f57_line_formula_c1_plus_3c3_plus_19c19_equals_literal_lines_all36",
          not line_formula_bad57, line_formula_bad57[:5])
    line57_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = cc.get(1, 0) + 3 * cc.get(3, 0) + 19 * cc.get(19, 0)
        if nl != literal_fixed_lines(l, 57) or 57 in cc:
            line57_all_bad.append({"class": l, "formula": nl,
                                   "literal": literal_fixed_lines(l, 57)})
    check("f57_line_formula_equals_literal_fixed_lines_all25_classes",
          not line57_all_bad, line57_all_bad[:5])
    check("f57_no_cycle_length_57_possible_in_27_lines",
          all(57 not in Counter(pc[l]["cycle_type_27"]) for l in labels)
          and all(sum(pc[l]["cycle_type_27"]) == 27 for l in labels), None)
    check("f57_rebuilt_rows_equal_stored_rows",
          rows57 == g57["rows"],
          [i for i, (a, b) in enumerate(zip(rows57, g57["rows"]))
           if a != b][:5])
    check("f57_row_count_36", len(rows57) == 36 == len(g57["rows"]),
          len(rows57))
    check("f57_stored_rows_have_claimed_class_mapping",
          all(r["class_f144115188075855872"]
              == formula57(r["class_f2"]) for r in g57["rows"]), None)

    point_hist57 = dict(Counter(
        r["n_points_f144115188075855872"] for r in rows57))
    line_hist57 = dict(Counter(
        r["n_lines_f144115188075855872"] for r in rows57))
    check("f57_point_histogram_equals_claim",
          point_hist57 == EXPECTED_POINT_HIST_57, point_hist57)
    check("f57_line_histogram_equals_claim",
          line_hist57 == EXPECTED_LINE_HIST_57, line_hist57)
    check("f57_stored_point_histogram_equals_recomputed",
          int_hist(g57["point_count_histogram"]) == point_hist57,
          g57["point_count_histogram"])
    check("f57_stored_line_histogram_equals_recomputed",
          int_hist(g57["line_count_histogram"]) == line_hist57,
          g57["line_count_histogram"])
    check("f57_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f144115188075855872"]
              == Q57 * Q57 + 1 + Q57 * r["t57"] for r in rows57)
          and all(r["n_points_f144115188075855872"] > 0
                  for r in rows57), None)
    check("f57_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f144115188075855872"] <= 27
              for r in rows57), None)
    check("f57_point_hist_sizes_equal_f2097152_point_hist_sizes",
          sorted(Counter(point_hist57.values()).items())
          == sorted(Counter(
              int_hist(f2097_geo["point_count_histogram"]).values()).items()),
          {"f57": point_hist57.values(),
           "f2097": f2097_geo["point_count_histogram"].values()})

    orbits27_57 = sorted(r["rep"] for r in rows57
                         if r["n_lines_f144115188075855872"] == 27)
    reps_C1_57 = sorted(rep for rep in reps
                        if lit_map[57][cls_f2[rep]] == "C1")
    check("f57_27_line_orbits_equal_claim",
          orbits27_57 == EXPECTED_ORBITS_27_57, orbits27_57)
    check("f57_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_57 == reps_C1_57 == part57.get("C1"),
          {"n_lines": len(orbits27_57), "C1": len(reps_C1_57)})
    tvals57 = sorted({r["t57"] for r in rows57})
    check("f57_t57_values_equal_claim", tvals57 == EXPECTED_T57, tvals57)

    summary57 = {
        "t57_values": tvals57,
        "min_points": min(r["n_points_f144115188075855872"]
                          for r in rows57),
        "max_points": max(r["n_points_f144115188075855872"]
                          for r in rows57),
        "n_orbits_with_27_f144115188075855872_lines":
            sum(1 for r in rows57
                if r["n_lines_f144115188075855872"] == 27),
        "orbits_with_27_f144115188075855872_lines": orbits27_57,
        "lower_bound_f144115188075855872_classes": len(part57),
        "upper_bound_f144115188075855872_classes": 30,
    }
    check("f57_min_max_points_equal_claim",
          summary57["min_points"] == EXPECTED_MIN_POINTS_57
          and summary57["max_points"] == EXPECTED_MAX_POINTS_57
          and g57["summary"].get("min_points") == EXPECTED_MIN_POINTS_57
          and g57["summary"].get("max_points") == EXPECTED_MAX_POINTS_57,
          [summary57["min_points"], summary57["max_points"]])
    check("f57_summary_block_equals_recomputed",
          g57["summary"] == summary57, g57["summary"])

    # ---- F57 closure from F8 isomorphism classes (30)
    f8_blocks = normalize_blocks(
        [c["members"] for c in f8_iso["f8_isomorphism_classes"]])
    flat8 = [x for b in f8_blocks for x in b]
    check("f8_iso_classes_30_cover_36_reps_once",
          len(f8_blocks) == 30
          and f8_iso.get("n_f8_isomorphism_classes") == 30
          and sorted(flat8) == reps
          and len(flat8) == len(set(flat8)),
          {"n_components": len(f8_blocks), "n_flat": len(flat8)})
    check("each_f8_iso_class_inside_one_f57_frobenius_class",
          all(len({lit_map[57][cls_f2[r]] for r in b}) == 1
              for b in f8_blocks), None)

    # closure induced by tangent-profile collision groups (used by census)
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

    for grp in f8_geo["f8_tangent_profile"]["collision_groups"]:
        for x in grp[1:]:
            union(rep_idx[grp[0]], rep_idx[x])
    comp_by = defaultdict(list)
    for r in reps:
        comp_by[find(rep_idx[r])].append(r)
    comp_f8_tangent = normalize_blocks(comp_by.values())
    check("f8_tangent_collision_closure_equals_F8_iso_classes_30",
          comp_f8_tangent == f8_blocks and len(comp_f8_tangent) == 30,
          {"tangent": len(comp_f8_tangent),
           "iso": len(f8_blocks)})

    closure57 = g57["isomorphism_closure"]
    c57_blocks = normalize_blocks(closure57["components"])
    check("f57_stored_closure_components_equal_F8_iso_classes",
          c57_blocks == f8_blocks, None)
    check("f57_stored_closure_metadata_correct",
          closure57["n_components"] == 30
          and closure57[
              "each_component_inside_one_f144115188075855872_frobenius_class"]
          is True
          and closure57["closure_of"] == CLOSURE57_OF,
          {k: v for k, v in closure57.items() if k != "components"})
    union_bad57 = []
    for lab in part57:
        part = set(part57[lab])
        got = set()
        for b in f8_blocks:
            if lit_map[57][cls_f2[b[0]]] == lab:
                got.update(b)
        if got != part:
            union_bad57.append({"class": lab, "part": sorted(part),
                                "got": sorted(got)})
    check("every_f57_frobenius_class_is_union_of_F8_iso_classes",
          not union_bad57, union_bad57[:3])
    check("f57_closure_30_upper_bound_sound_given_subfield_F8",
          57 % 3 == 0 and 3 in [q.bit_length() - 1 for q in sub57]
          and 12 == len(part57) <= len(f8_blocks) == 30
          and not union_bad57, None)
    check("f57_bounds_block_equals_claim",
          g57["bounds_f144115188075855872_classes"]
          == {"lower": 12, "upper": 30, "statement": STMT57},
          g57["bounds_f144115188075855872_classes"])
    check("f57_bounds_valid_12_le_N_le_30",
          12 == len(part57) <= len(f8_blocks) == 30, None)
    f57_checks = {
        "all_36_rows": len(rows57) == 36,
        "twelve_f144115188075855872_frobenius_classes": len(part57) == 12,
        "partition_equals_f2097152": part57 == f2097_part,
        "closure_30_components_inside_frobenius_classes":
            not union_bad57,
    }
    check("f57_checks_block_equals_recomputed",
          g57["checks"] == f57_checks, g57["checks"])
    exp_keys57 = sorted([
        "bounds_f144115188075855872_classes", "checks",
        "f144115188075855872_frobenius_classes", "isomorphism_closure",
        "line_count_histogram", "n_f2_orbits",
        "partition_equals_f2097152", "point_count_histogram", "q_from",
        "q_to", "rows", "source", "summary"])
    check("f57_header_fields_and_keys_correct",
          g57["q_from"] == 2 and g57["q_to"] == Q57
          and g57["n_f2_orbits"] == 36
          and isinstance(g57["source"], str) and bool(g57["source"])
          and sorted(g57) == exp_keys57,
          sorted(g57))

    info["f144115188075855872"] = {
        "degree": 57, "q": Q57,
        "n_frobenius_classes": len(part57),
        "frobenius_class_sizes": sizes57,
        "frobenius_class_to_reps": part57,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist57.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist57.items())},
        "t57_values": tvals57,
        "min_points": summary57["min_points"],
        "max_points": summary57["max_points"],
        "orbits_with_27_lines": orbits27_57,
        "partition_equals_f2097152": part57 == f2097_part,
        "partition_equals_literal_g21": part57 == part21,
        "partition_equals_literal_g3_F8": part57 == part8,
        "partition_equals_F8_frobenius_partition": part57 == part8,
        "g57_class_map_equals_g3_and_g21": (
            lit_map[57] == lit_map[3] and lit_map[57] == lit_map[21]),
        "closure": {
            "n_components": len(f8_blocks),
            "components": f8_blocks,
            "closure_of": closure57["closure_of"],
            "each_component_inside_one_f57_frobenius_class": True,
            "every_f57_frobenius_class_is_union_of_components":
                not union_bad57,
            "tangent_collision_closure_equals_F8_iso_classes": True,
            "F8_specific_iso_enumerated_in_prior_round": True,
            "F524288_iso_classes_stored": False,
        },
        "bounds": [12, 30],
        "rows_equal_stored": rows57 == g57["rows"],
    }

    # =================================================== F288230376151711744
    part58 = blocks_from_lit(lit_map[58], iso)
    part2 = blocks_from_lit(lit_map[2], iso)
    part14 = blocks_from_lit(lit_map[14], iso)
    f16384_part = {k: sorted(v) for k, v in
                   f16384_geo["f16384_frobenius_classes"]
                   ["class_to_reps"].items()}
    sizes58 = {k: len(v) for k, v in sorted(
        part58.items(), key=lambda kv: int(kv[0][1:]))}
    check("f58_stored_partition_equals_literal_g58_partition",
          {k: sorted(v) for k, v in
           g58["f288230376151711744_frobenius_classes"]
           ["class_to_reps"].items()} == part58, None)
    check("f58_10_frobenius_classes", len(part58) == 10, len(part58))
    check("f58_frobenius_class_sizes_equal_claim",
          sizes58 == EXPECTED_SIZES_58, sizes58)
    check("f58_stored_frobenius_block_equals_recomputed",
          g58["f288230376151711744_frobenius_classes"]["n"] == len(part58)
          and g58["f288230376151711744_frobenius_classes"]["sizes"]
          == sizes58
          and g58["f288230376151711744_frobenius_classes"]
          ["class_to_reps"] == part58,
          g58["f288230376151711744_frobenius_classes"])
    check("f58_partition_equals_literal_g2_partition_subfield_F4",
          part58 == part2, None)
    check("f58_partition_equals_literal_g14_partition",
          part58 == part14, None)
    check("f58_partition_equals_f16384_partition_claim",
          part58 == f16384_part, None)
    check("f16384_stored_partition_equals_literal_g14_partition",
          f16384_part == part14, None)
    check("f58_partition_equals_f16384_flag_true",
          g58["partition_equals_f16384"] is True,
          g58["partition_equals_f16384"])

    rows58 = []
    line_formula_bad58 = []
    for rep in reps:
        l = cls_f2[rep]
        c58 = lit_map[58][l]
        t = pc[c58]["trace"]
        npts = BASE58 + Q58 * t
        cc = Counter(pc[l]["cycle_type_27"])
        nl_decl = cc.get(1, 0) + 2 * cc.get(2, 0) + 29 * cc.get(29, 0)
        nl_gen = sum(d * cc.get(d, 0) for d in (1, 2, 29, 58))
        nl_lit = literal_fixed_lines(l, 58)
        if not (nl_decl == nl_gen == nl_lit) or 58 in cc:
            line_formula_bad58.append({"rep": rep, "class": l,
                                       "decl": nl_decl, "general": nl_gen,
                                       "literal": nl_lit})
        rows58.append({
            "rep": rep, "class_f2": l,
            "class_f288230376151711744": c58, "t58": t,
            "n_points_f288230376151711744": npts,
            "n_lines_f288230376151711744": nl_decl,
        })
    check("f58_line_formula_c1_plus_2c2_plus_29c29_equals_literal_lines_all36",
          not line_formula_bad58, line_formula_bad58[:5])
    line58_all_bad = []
    for l in labels:
        cc = Counter(pc[l]["cycle_type_27"])
        nl = cc.get(1, 0) + 2 * cc.get(2, 0) + 29 * cc.get(29, 0)
        if nl != literal_fixed_lines(l, 58) or 58 in cc:
            line58_all_bad.append({"class": l, "formula": nl,
                                   "literal": literal_fixed_lines(l, 58)})
    check("f58_line_formula_equals_literal_fixed_lines_all25_classes",
          not line58_all_bad, line58_all_bad[:5])
    check("f58_no_cycle_length_58_possible_in_27_lines",
          all(58 not in Counter(pc[l]["cycle_type_27"]) for l in labels)
          and all(sum(pc[l]["cycle_type_27"]) == 27 for l in labels), None)
    check("f58_rebuilt_rows_equal_stored_rows",
          rows58 == g58["rows"],
          [i for i, (a, b) in enumerate(zip(rows58, g58["rows"]))
           if a != b][:5])
    check("f58_row_count_36", len(rows58) == 36 == len(g58["rows"]),
          len(rows58))
    check("f58_stored_rows_have_claimed_class_mapping",
          all(r["class_f288230376151711744"]
              == formula58(r["class_f2"]) for r in g58["rows"]), None)

    point_hist58 = dict(Counter(
        r["n_points_f288230376151711744"] for r in rows58))
    line_hist58 = dict(Counter(
        r["n_lines_f288230376151711744"] for r in rows58))
    check("f58_point_histogram_equals_claim",
          point_hist58 == EXPECTED_POINT_HIST_58, point_hist58)
    check("f58_line_histogram_equals_claim",
          line_hist58 == EXPECTED_LINE_HIST_58, line_hist58)
    check("f58_stored_point_histogram_equals_recomputed",
          int_hist(g58["point_count_histogram"]) == point_hist58,
          g58["point_count_histogram"])
    check("f58_stored_line_histogram_equals_recomputed",
          int_hist(g58["line_count_histogram"]) == line_hist58,
          g58["line_count_histogram"])
    check("f58_point_counts_q2_plus_1_plus_q_t_all36",
          all(r["n_points_f288230376151711744"]
              == Q58 * Q58 + 1 + Q58 * r["t58"] for r in rows58)
          and all(r["n_points_f288230376151711744"] > 0
                  for r in rows58), None)
    check("f58_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f288230376151711744"] <= 27
              for r in rows58), None)

    orbits27_58 = sorted(r["rep"] for r in rows58
                         if r["n_lines_f288230376151711744"] == 27)
    reps_C1_58 = sorted(rep for rep in reps
                        if lit_map[58][cls_f2[rep]] == "C1")
    check("f58_27_line_orbits_equal_claim",
          orbits27_58 == EXPECTED_ORBITS_27_58, orbits27_58)
    check("f58_27_line_orbits_equal_reps_of_frobenius_class_C1",
          orbits27_58 == reps_C1_58 == part58.get("C1"),
          {"n_lines": len(orbits27_58), "C1": len(reps_C1_58)})
    tvals58 = sorted({r["t58"] for r in rows58})
    check("f58_t58_values_equal_claim", tvals58 == EXPECTED_T58, tvals58)

    summary58 = {
        "t58_values": tvals58,
        "min_points": min(r["n_points_f288230376151711744"]
                          for r in rows58),
        "max_points": max(r["n_points_f288230376151711744"]
                          for r in rows58),
        "n_orbits_with_27_f288230376151711744_lines":
            sum(1 for r in rows58
                if r["n_lines_f288230376151711744"] == 27),
        "orbits_with_27_f288230376151711744_lines": orbits27_58,
        "lower_bound_f288230376151711744_classes": len(part58),
        "upper_bound_f288230376151711744_classes": 25,
    }
    check("f58_min_max_points_equal_claim",
          summary58["min_points"] == EXPECTED_MIN_POINTS_58
          and summary58["max_points"] == EXPECTED_MAX_POINTS_58
          and g58["summary"].get("min_points") == EXPECTED_MIN_POINTS_58
          and g58["summary"].get("max_points") == EXPECTED_MAX_POINTS_58,
          [summary58["min_points"], summary58["max_points"]])
    check("f58_summary_block_equals_recomputed",
          g58["summary"] == summary58, g58["summary"])

    # ---- F58 closure from F4 isomorphism classes (25)
    f4_blocks = normalize_blocks(
        [c["members"] for c in f4_iso["f4_isomorphism_classes"]])
    flat4 = [x for b in f4_blocks for x in b]
    check("f4_iso_classes_25_cover_36_reps_once",
          len(f4_blocks) == 25
          and f4_iso.get("n_f4_isomorphism_classes") == 25
          and sorted(flat4) == reps
          and len(flat4) == len(set(flat4)),
          {"n_components": len(f4_blocks), "n_flat": len(flat4)})
    check("each_f4_iso_class_inside_one_f58_frobenius_class",
          all(len({lit_map[58][cls_f2[r]] for r in b}) == 1
              for b in f4_blocks), None)
    closure58 = g58["isomorphism_closure"]
    c58_blocks = normalize_blocks(closure58["components"])
    check("f58_stored_closure_components_equal_F4_iso_classes",
          c58_blocks == f4_blocks, None)
    check("f58_stored_closure_metadata_correct",
          closure58["n_components"] == 25
          and closure58[
              "each_component_inside_one_f288230376151711744_frobenius_class"]
          is True
          and closure58["closure_of"] == CLOSURE58_OF,
          {k: v for k, v in closure58.items() if k != "components"})
    union_bad58 = []
    for lab in part58:
        part = set(part58[lab])
        got = set()
        for b in f4_blocks:
            if lit_map[58][cls_f2[b[0]]] == lab:
                got.update(b)
        if got != part:
            union_bad58.append({"class": lab, "part": sorted(part),
                                "got": sorted(got)})
    check("every_f58_frobenius_class_is_union_of_F4_iso_classes",
          not union_bad58, union_bad58[:3])
    check("f58_closure_25_upper_bound_sound_given_subfield_F4",
          58 % 2 == 0 and 2 in [q.bit_length() - 1 for q in sub58]
          and 10 == len(part58) <= len(f4_blocks) == 25
          and not union_bad58, None)
    check("f58_bounds_block_equals_claim",
          g58["bounds_f288230376151711744_classes"]
          == {"lower": 10, "upper": 25, "statement": STMT58},
          g58["bounds_f288230376151711744_classes"])
    check("f58_bounds_valid_10_le_N_le_25",
          10 == len(part58) <= len(f4_blocks) == 25, None)
    f58_checks = {
        "all_36_rows": len(rows58) == 36,
        "ten_f288230376151711744_frobenius_classes": len(part58) == 10,
        "partition_equals_f16384": part58 == f16384_part,
        "closure_25_components_inside_frobenius_classes":
            not union_bad58,
    }
    check("f58_checks_block_equals_recomputed",
          g58["checks"] == f58_checks, g58["checks"])
    exp_keys58 = sorted([
        "bounds_f288230376151711744_classes", "checks",
        "f288230376151711744_frobenius_classes", "isomorphism_closure",
        "line_count_histogram", "n_f2_orbits", "partition_equals_f16384",
        "point_count_histogram", "q_from", "q_to", "rows", "source",
        "summary"])
    check("f58_header_fields_and_keys_correct",
          g58["q_from"] == 2 and g58["q_to"] == Q58
          and g58["n_f2_orbits"] == 36
          and isinstance(g58["source"], str) and bool(g58["source"])
          and sorted(g58) == exp_keys58,
          sorted(g58))

    info["f288230376151711744"] = {
        "degree": 58, "q": Q58,
        "n_frobenius_classes": len(part58),
        "frobenius_class_sizes": sizes58,
        "frobenius_class_to_reps": part58,
        "point_histogram": {str(k): v for k, v in sorted(
            point_hist58.items())},
        "line_histogram": {str(k): v for k, v in sorted(
            line_hist58.items())},
        "t58_values": tvals58,
        "min_points": summary58["min_points"],
        "max_points": summary58["max_points"],
        "orbits_with_27_lines": orbits27_58,
        "partition_equals_f16384": part58 == f16384_part,
        "partition_equals_literal_g14": part58 == part14,
        "partition_equals_literal_g2_F4": part58 == part2,
        "partition_equals_F4_frobenius_partition": part58 == part2,
        "g58_class_map_equals_g2_and_g14": (
            lit_map[58] == lit_map[2] and lit_map[58] == lit_map[14]),
        "closure": {
            "n_components": len(f4_blocks),
            "components": f4_blocks,
            "closure_of": closure58["closure_of"],
            "each_component_inside_one_f58_frobenius_class": True,
            "every_f58_frobenius_class_is_union_of_components":
                not union_bad58,
            "F4_specific_iso_enumerated_in_prior_round": True,
            "F536870912_iso_classes_stored": False,
        },
        "bounds": [10, 25],
        "rows_equal_stored": rows58 == g58["rows"],
    }

    # =================================================== tower_summary
    parts_by_e = {e: blocks_from_lit(lit_map[e], iso)
                  for e in range(1, 59)}
    check("tower_q_values_58_rows_all_powers_2_to_2pow58",
          tower["q_values"] == QS and len(tower["rows"]) == 58
          and all(q == 2 ** (q.bit_length() - 1) for q in QS), None)

    # per-field stored partitions agree with literal g^e for all 58 fields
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
    check("all_58_stored_per_field_partitions_equal_literal_g_e",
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
    check("all_non_exact_bounds_consistent_with_literal_frob_and_closures",
          not bound_issues, bound_issues[:8])
    check("geo_bounds_include_new_fields_57_and_58",
          geo_bounds.get(Q57) == (12, 30)
          and geo_bounds.get(Q58) == (10, 25),
          {Q57: geo_bounds.get(Q57), Q58: geo_bounds.get(Q58)})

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
    check("all_58_tower_rows_equal_independent_rebuild",
          not row_mismatch and len(tower["rows"]) == 58,
          [{"i": i, "q": expected_rows[i]["q"],
            "expected": expected_rows[i],
            "stored": tower["rows"][i]} for i in row_mismatch[:5]])
    check("tower_degrees_1_to_58_in_order",
          [r["degree"] for r in tower["rows"]] == list(range(1, 59)), None)
    check("tower_n27_C1_reps_equivalent_to_27_fixed_lines_all_58",
          not n27_equiv_bad, n27_equiv_bad)

    idx57 = QS.index(Q57)
    idx58 = QS.index(Q58)
    new57 = tower["rows"][idx57]
    new58 = tower["rows"][idx58]
    check("tower_new_row_f144115188075855872_exact",
          new57 == expected_rows[idx57]
          and new57["degree"] == 57
          and new57["n_frobenius_classes"] == 12
          and new57["n_iso_classes_lower"] == 12
          and new57["n_iso_classes_upper"] == 30
          and new57["iso_classes_exact"] is False
          and new57["n_27_line_orbits"] == 2
          and new57["t_values"] == EXPECTED_T57
          and new57["min_points"] == EXPECTED_MIN_POINTS_57
          and new57["max_points"] == EXPECTED_MAX_POINTS_57
          and new57["invariants_complete"] is None
          and new57["aut"] is None
          and new57["partition_sizes"] == {"2": 6, "3": 2, "4": 3, "6": 1},
          new57)
    check("tower_new_row_f288230376151711744_exact",
          new58 == expected_rows[idx58]
          and new58["degree"] == 58
          and new58["n_frobenius_classes"] == 10
          and new58["n_iso_classes_lower"] == 10
          and new58["n_iso_classes_upper"] == 25
          and new58["iso_classes_exact"] is False
          and new58["n_27_line_orbits"] == 2
          and new58["t_values"] == EXPECTED_T58
          and new58["min_points"] == EXPECTED_MIN_POINTS_58
          and new58["max_points"] == EXPECTED_MAX_POINTS_58
          and new58["invariants_complete"] is None
          and new58["aut"] is None
          and new58["partition_sizes"] == {"2": 4, "3": 1, "4": 3,
                                            "6": 1, "7": 1},
          new58)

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
    check("tower_same_partition_groups_have_expected_new_entries",
          groups == sorted(EXPECTED_GROUPS)
          and any(Q57 in g for g in groups)
          and any(Q58 in g for g in groups)
          and any(562949953421312 in g for g in groups)
          and any(9007199254740992 in g for g in groups)
          and any(2251799813685248 in g for g in groups)
          and any(4503599627370496 in g for g in groups)
          and any(36028797018963968 in g for g in groups)
          and any(72057594037927936 in g for g in groups)
          and any(1125899906842624 in g for g in groups)
          and any(18014398509481984 in g for g in groups),
          [g for g in groups if any(x in g for x in
                                     (Q57, Q58, 562949953421312,
                                      9007199254740992))])
    flat_groups = sorted(x for g in groups for x in g)
    check("tower_non_singleton_groups_cover_correct_fields",
          flat_groups == sorted(set(flat_groups))
          and set(flat_groups) <= set(QS), groups)
    check("tower_f57_joins_claimed_group",
          [g for g in groups if Q57 in g]
          == [[8, 2097152, 8589934592, 549755813888, 2251799813685248,
               144115188075855872]], None)
    check("tower_f58_joins_claimed_group",
          [g for g in groups if Q58 in g]
          == [[4, 16384, 4194304, 67108864, 17179869184, 274877906944,
               70368744177664, 288230376151711744]], None)
    pair_count = sum(1 for i in range(58) for j in range(i + 1, 58)
                     if parts_by_e[QS[i].bit_length() - 1]
                     == parts_by_e[QS[j].bit_length() - 1])
    check("tower_equal_partition_pair_count_matches_groups",
          pair_count == sum(len(g) * (len(g) - 1) // 2 for g in groups),
          pair_count)

    # subfield partition coarsening for every divisor pair m | n
    divisor_pairs = [(m, n) for m in range(1, 59) for n in range(1, 59)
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
    check("f57_subfield_upper_bound_only_trivial_F2_iso36_etc_structure",
          sub57 == [2, 8, 524288] and 57 % 3 == 0 and 57 % 19 == 0
          and BOUNDS[Q57] == (12, 30), sub57)
    check("f58_subfield_upper_bound_only_F4_etc_structure",
          sub58 == [2, 4, 536870912] and 58 % 2 == 0 and 58 % 29 == 0
          and BOUNDS[Q58] == (10, 25), sub58)
    check("f57_partition_equals_subfield_F8_partition_F8_subfield",
          part57 == parts_by_e[3] and 3 in [q.bit_length() - 1 for q in sub57],
          None)
    check("f58_partition_equals_subfield_F4_partition_F4_subfield",
          part58 == parts_by_e[2] and 2 in [q.bit_length() - 1 for q in sub58],
          None)

    info["tower_summary"] = {
        "n_rows": len(expected_rows),
        "n_frobenius_classes": nfrob_list,
        "n_27_line_orbits": n27_list,
        "t_values_last_two": {str(Q57): tvals_list[idx57],
                              str(Q58): tvals_list[idx58]},
        "same_partition_groups": groups,
        "row_mismatches": row_mismatch,
        "geo_bounds": {str(k): list(v) for k, v in geo_bounds.items()},
        "new_rows": {str(Q57): new57, str(Q58): new58},
        "new_group_memberships": {
            str(Q57): [g for g in groups if Q57 in g],
            str(Q58): [g for g in groups if Q58 in g],
        },
        "stored_partitions_equal_literal_for_all_q":
            not partition_mismatch,
        "subfield_divisor_pairs_checked": len(divisor_pairs),
    }
    info["subfields"] = {
        "f57": {"degree": 57, "proper_subfields_in_tower": sub57,
                "F8_subfield": 57 % 3 == 0,
                "F524288_subfield": 57 % 19 == 0,
                "F2097152_subfield": 57 % 21 == 0,
                "partition_equals_F8": part57 == parts_by_e[3],
                "partition_equals_F2097152": part57 == parts_by_e[21]},
        "f58": {"degree": 58, "proper_subfields_in_tower": sub58,
                "F4_subfield": 58 % 2 == 0,
                "F536870912_subfield": 58 % 29 == 0,
                "F16384_subfield": 58 % 14 == 0,
                "partition_equals_F4": part58 == parts_by_e[2],
                "partition_equals_F16384": part58 == parts_by_e[14]},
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
                  "per-field partition (all 58 fields); direct F2/F4/F8 "
                  "point counts from stored cubic forms",
    }

    # ------------------------------------------------------ concerns / verdict
    concerns = [
        "F144115188075855872 upper bound 30 is the number of F8-isomorphism "
        "classes rebuilt from the prior-round f8_isomorphism_classes "
        "artifact (30 classes; identical to the tangent-profile closure "
        "components used by the census).  F8 is a subfield (3 | 57), so "
        "F8-isomorphic surfaces stay F_{2^57}-isomorphic and 30 is sound. "
        "However F524288=F_{2^19} is also a subfield of F_{2^57} (19 | 57) "
        "and its isomorphism classes are not stored/enumerated, so the true "
        "upper bound could be below 30; 30 is valid, not proved tight.  "
        "Also the F8 isomorphism classification itself is a prior-round "
        "result, not re-derived from the cubic forms here.",
        "F288230376151711744 upper bound 25 is the number of F4-isomorphism "
        "classes rebuilt from the prior-round f4_isomorphism_classes "
        "artifact (25 classes).  F4 is a subfield (2 | 58), hence the bound "
        "is sound; but F536870912=F_{2^29} is also a subfield of F_{2^58} "
        "(29 | 58) and its isomorphism classes are not stored, so 25 may "
        "not be tight.  The F4 classification is a prior-round result.",
        "Lower bounds 12 and 10 are the literal numbers of F_{2^57}- and "
        "F_{2^58}-Frobenius classes (g^57, g^58 acting on the 36 F2 "
        "orbits; class maps constant on all 51840 W(E6) elements and unique "
        "per signature).  This uses only that F_q-isomorphic surfaces have "
        "conjugate Frobenius action on the 27 lines; it is sound.",
        "F144115188075855872 partition equals F2097152's is a class-map "
        "coincidence, NOT a subfield phenomenon: 21 does not divide 57 "
        "(F2097152 is not a subfield).  Literal g^57 and g^21 agree on all "
        "25 classes.  More strongly literal g^57 equals literal g^3 (the "
        "F8 partition), and since F8 IS a subfield of F57 the equality "
        "part57 = F8 Frobenius partition is structurally expected (F8 "
        "Frobenius refines F57, both have 12 classes).",
        "F288230376151711744 partition equals F16384's is likewise a "
        "class-map coincidence: 14 does not divide 58.  Literal g^58 = g^2 "
        "(F4 partition) and = g^14; F4 IS a subfield of F58 (2 | 58).",
        "g^57 buckets: 57 mod order in {0,1,2,3,7,9}; k=9 -> class(g^9) = "
        "power[3]^2 on the 7 classes of orders 9,12; k=7 -> class(g) is "
        "literally the identity on all 25 (order-10 class C25); k=3 -> "
        "power[3]; k=2 -> power[2]; k=1 -> c; k=0 -> C1.  All verified by "
        "literal powers/traces/orders/cycle types, not inferred.  For 58: "
        "g^29 acts as the identity on all 25 classes, so g^58=(g^29)^2 has "
        "class map power[2] literally on all 25 classes.",
        "Line counts: for F57 the formula c1+3c3+19c19+57c57 reduces to "
        "c1+3c3+19c19 (57 > 27, no 57-cycles); for F58 it is "
        "c1+2c2+29c29 (+58c58=0).  Both were checked against literal "
        "fixed-line counts of g^57/g^58 on all 25 classes and all 36 reps. "
        "The 27-line orbits are exactly the reps in the C1 Frobenius class "
        "([66912,67195] for F57; [66880,66881] for F58).",
        "F57/F58 line histograms and point histograms were rebuilt from the "
        "traces of g^57/g^58 and the 27-line cycle types; they agree exactly "
        "with the census values and with the F2097152 / F16384 point-count "
        "histogram shapes (same counts, rescaled q).",
        "q=2..64 exact isomorphism-class counts, invariants_complete/aut "
        "metadata and older closure bounds are prior-round results; this "
        "verifier checks them against stored artifacts/row values and "
        "checks all stored closure blocks against literal Frobenius "
        "partitions, and does direct F2/F4/F8 point counts, but does not "
        "redo those classifications.",
    ]

    elapsed = time.time() - t0
    agreement = not failures
    out = {
        "verifier": os.path.basename(__file__),
        "subject": "Round-49 independent verification: F144115188075855872 "
                   "and F288230376151711744 base changes (K2998), 58-field "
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
        OUT, "verify_f144115188075855872_f288230376151711744_geometry.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("agreement:", agreement, "checks:", len(checks),
          "passed:", sum(1 for v in checks.values() if v),
          "elapsed:", round(elapsed, 2))
    if failures:
        for f in failures[:12]:
            print("FAIL:", f["check"], f["detail"][:500])
    print("F57 sizes:", info["f144115188075855872"]
          ["frobenius_class_sizes"])
    print("F57 orbits:", info["f144115188075855872"]
          ["orbits_with_27_lines"])
    print("F58 sizes:", info["f288230376151711744"]
          ["frobenius_class_sizes"])
    print("F58 orbits:", info["f288230376151711744"]
          ["orbits_with_27_lines"])
    print("tower groups:", info["tower_summary"]["same_partition_groups"])
    print("timings:", {"total": round(elapsed, 2)})
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
