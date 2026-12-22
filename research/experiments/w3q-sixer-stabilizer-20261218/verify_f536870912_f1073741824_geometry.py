"""Independent verification of Round 34: K2983 (F_536870912, F_1073741824)
and K2977 (extended 30-field tower summary).

Does not import f536870912_f1073741824_census.py or tower_summary.py.

Method
------
1. Enumerate all 51840 elements of W(E6) as permutations of the 27 lines via
   the root-reflection generators of e6 (order 51840, distinct).  Label every
   element by its (order, 27-cycle type, trace) key; these 25 keys are unique
   and reproduce field_spectrum.json's 25 classes with the right sizes.
2. Compute literal p^k for every p in W(E6) and every k=1..30 by repeated
   composition.  Literal p^29, p^30, p^9, p^7 are also computed via independent
   addition chains (16+8+4+1, 16+8+4+2, 3*3, ...).  Check that the class,
   trace and 27-cycle type of p^k depend only on the class of p.
3. Verify the K2983 claims for F_536870912 = F_{2^29} and
   F_1073741824 = F_{2^30}: residues, class formulas, literal traces and
   cycle types, literal fixed-line counts, point counts q^2+1+q*t, class
   partitions, histograms, 27-line orbits, closure and bounds; in particular
   class(g^29) == class(g^7) == class(g) for all 25 classes and the
   F536870912 partition equals the stored F128 partition.
4. Rebuild all 30 tower_summary.json rows from literal g^e, check every row
   field, all 30 stored partitions, the bound sources, and the exact
   same_partition_groups list.
5. Small-q sanity: evaluate the 36 F2 forms directly at all projective points
   of P^3(F2), P^3(F4), P^3(F8) and compare with q^2+1+q*t and the stored
   F4/F8 row point counts.

Writes only output/verify_f536870912_f1073741824_geometry.json.
Run:  uv run --locked python -B verify_f536870912_f1073741824_geometry.py
"""
import hashlib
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

Q29 = 536870912           # 2^29
Q30 = 1073741824          # 2^30
BASE29 = Q29 * Q29 + 1    # 288230376151711745
BASE30 = Q30 * Q30 + 1    # 1152921504606846977

QS = [2 ** e for e in range(1, 31)]

# ---- Round-34 claimed constants (hard-coded so a changed JSON cannot move them)
EXPECTED_SIZES_29 = {
    "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4, "C14": 2,
    "C15": 2, "C16": 1, "C17": 1, "C18": 2, "C19": 1, "C20": 6, "C21": 1,
    "C22": 2, "C23": 2, "C24": 2, "C25": 2,
}
EXPECTED_POINT_HIST_29 = {
    288230375077969921: 1, 288230375614840833: 3,
    288230376151711745: 8, 288230376688582657: 11,
    288230377225453569: 9, 288230377762324481: 2,
    288230378299195393: 1, 288230378836066305: 1,
}
EXPECTED_LINE_HIST_29 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_T29 = [-2, -1, 0, 1, 2, 3, 4, 5]
EXPECTED_MIN_POINTS_29 = 288230375077969921
EXPECTED_MAX_POINTS_29 = 288230378836066305

EXPECTED_SIZES_30 = {"C1": 19, "C11": 2, "C2": 5, "C3": 4, "C4": 6}
EXPECTED_POINT_HIST_30 = {
    1152921502459363329: 2, 1152921503533105153: 4,
    1152921507828072449: 11, 1152921512123039745: 19,
}
EXPECTED_LINE_HIST_30 = {0: 2, 3: 10, 7: 5, 27: 19}
EXPECTED_T30 = [-2, -1, 3, 7]
EXPECTED_ORBITS_30 = [
    66880, 66881, 66912, 66913, 66920, 66921, 67144, 67145, 67194, 67195,
    68121, 68125, 68169, 68173, 69936, 69968, 70162, 73248, 73250,
]
EXPECTED_COMPONENT_SIZES_30 = {1: 13, 2: 4, 3: 1, 6: 2}
EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912],
    [4, 16384, 4194304, 67108864],
    [8, 2097152],
    [16, 268435456],
    [32, 33554432],
    [256, 65536],
    [512, 134217728],
]
EXPECTED_NFROB_30ROWS = [
    18, 10, 12, 7, 17, 6, 18, 6, 11, 9, 18, 4, 18, 10, 10, 6, 18, 5, 18,
    6, 12, 10, 18, 3, 17, 10, 11, 7, 18, 5,
]
EXPECTED_N27_30ROWS = [
    0, 2, 2, 5, 2, 15, 0, 11, 4, 6, 0, 24, 0, 2, 4, 11, 0, 17, 0, 9, 2, 2,
    0, 30, 2, 2, 4, 5, 0, 19,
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

# ---- claimed map for F_1073741824: 30 mod order and the power to use
EXPECTED_REM30_BY_ORDER = {
    1: 0, 2: 0, 3: 0, 4: 2, 5: 0, 6: 0, 8: 6, 9: 3, 10: 0, 12: 6,
}

INPUT_FILES = [
    "f536870912_base_change_geometry.json",
    "f1073741824_base_change_geometry.json",
    "tower_summary.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f128_base_change_geometry.json",
    "f4_base_change_geometry.json",
    "f4_isomorphism_classes.json",
    "f8_base_change_geometry.json",
    "f8_isomorphism_classes.json",
    "f16_isomorphism_classes_final.json",
    "f32_isomorphism_classes.json",
    "f64_base_change_geometry.json",
    "f1024_base_change_geometry.json",
    "f16_base_change_geometry.json",
] + ["f%d_base_change_geometry.json" % q for q in QS if q >= 8]


def load_json(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(name):
    h = hashlib.sha256()
    with open(os.path.join(OUT, name), "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check(checks, failures, name, ok, detail=None):
    checks[name] = bool(ok)
    if not ok:
        failures.append({"check": name,
                         "detail": detail if isinstance(detail, str)
                         else str(detail)[:3000]})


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


def perm_order(ct):
    o = 1
    for x in ct:
        o = o * x // gcd(o, x)
    return o


def norm_blocks(blocks):
    return sorted(sorted(int(x) for x in b) for b in blocks)


def hist_sizes(blocks):
    return {str(k): v for k, v in sorted(Counter(len(b) for b in blocks).items())}


def int_hist(d):
    return {int(k): int(v) for k, v in d.items()}


def closure_components(groups, reps):
    idx = {r: i for i, r in enumerate(reps)}
    parent = list(range(len(reps)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for g in groups:
        for x in g[1:]:
            union(idx[g[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    return norm_blocks(comp.values())


# ------------------------------------------------------------------ small q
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


def gf_table(q):
    if q == 2:
        return [[a & b for b in range(2)] for a in range(2)]
    deg = q.bit_length() - 1
    mod = 0b111 if q == 4 else 0b1011  # x^2+x+1, x^3+x+1
    return [[gf_mul_raw(a, b, mod, deg) for b in range(q)] for a in range(q)]


MONO = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 3]


def direct_point_counts(q, reps, coeffs):
    mul = gf_table(q)
    powtab = [[1] * 4 for _ in range(q)]
    for x in range(q):
        powtab[x][0] = 1
        powtab[x][1] = x
        powtab[x][2] = mul[x][x]
        powtab[x][3] = mul[mul[x][x]][x]
    nz = {rep: [i for i, co in enumerate(coeffs[rep]) if co] for rep in reps}
    zeros = {rep: 0 for rep in reps}
    for x0 in range(q):
        for x1 in range(q):
            for x2 in range(q):
                for x3 in range(q):
                    if x0 == x1 == x2 == x3 == 0:
                        continue
                    vals = []
                    for a, b, c, d in MONO:
                        u = mul[powtab[x0][a]][powtab[x1][b]]
                        v = mul[powtab[x2][c]][powtab[x3][d]]
                        vals.append(mul[u][v])
                    for rep in reps:
                        s = 0
                        for i in nz[rep]:
                            s ^= vals[i]
                        if s == 0:
                            zeros[rep] += 1
    if any(z % (q - 1) for z in zeros.values()):
        raise AssertionError("non-homogeneous zero count at q=%d" % (q,))
    return {rep: zeros[rep] // (q - 1) for rep in reps}


def main():
    t_start = time.time()
    timings = {}
    checks = {}
    failures = []

    inputs = {name: load_json(name) for name in INPUT_FILES}
    sha = {name: sha256_file(name) for name in INPUT_FILES}

    iso = inputs["f2_isomorphism_classes.json"]
    fs = inputs["field_spectrum.json"]
    pm = inputs["class_power_map.json"]
    f29 = inputs["f536870912_base_change_geometry.json"]
    f30 = inputs["f1073741824_base_change_geometry.json"]
    f128 = inputs["f128_base_change_geometry.json"]
    f4 = inputs["f4_base_change_geometry.json"]
    f4iso = inputs["f4_isomorphism_classes.json"]
    f8 = inputs["f8_isomorphism_classes.json"]
    f8geo = inputs["f8_base_change_geometry.json"]
    f16iso = inputs["f16_isomorphism_classes_final.json"]
    f32iso = inputs["f32_isomorphism_classes.json"]
    f64 = inputs["f64_base_change_geometry.json"]
    f1024 = inputs["f1024_base_change_geometry.json"]
    f16geo = inputs["f16_base_change_geometry.json"]
    tower = inputs["tower_summary.json"]

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda x: int(x[1:]))
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    power = pm["power"]

    check(checks, failures, "25_f2_classes_and_36_f2_orbits",
          len(labels) == 25 and len(reps) == 36 and len(set(reps)) == 36,
          (len(labels), len(reps)))

    # ===================================================== W(E6) computation
    t0 = time.time()
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    timings["enumerate_group"] = time.time() - t0
    check(checks, failures, "group_order_51840_distinct",
          len(group) == 51840 and len(set(group)) == 51840, len(group))
    check(checks, failures, "identity_trace_7", oracle.trace(ident) == 7)

    # field_spectrum labels must be consistent with their own cycle types
    ct_match = {}
    for c in labels:
        ctp = tuple(sorted(pc[c]["cycle_type_27"], reverse=True))
        ct_match[c] = (perm_order(ctp) == pc[c]["order"])
    check(checks, failures, "field_spectrum_order_matches_cycle_type_all25",
          all(ct_match.values()), [c for c in labels if not ct_match[c]])
    check(checks, failures, "max_class_order_12_no_29_or_15_cycles",
          max(pc[c]["order"] for c in labels) == 12
          and all(pc[c]["order"] not in (29, 15, 30) for c in labels),
          max(pc[c]["order"] for c in labels))

    # unique (order, cycle type, trace) key per class
    key_to_label = {}
    key_collisions = []
    for c in labels:
        key = (pc[c]["order"],
               tuple(sorted(pc[c]["cycle_type_27"], reverse=True)),
               pc[c]["trace"])
        if key in key_to_label:
            key_collisions.append([key_to_label[key], c])
        else:
            key_to_label[key] = c
    check(checks, failures, "order_cycle_type_trace_key_unique_for_25_classes",
          len(key_to_label) == 25 and not key_collisions, key_collisions)

    t0 = time.time()
    elem_label = {}
    group_by_label = defaultdict(list)
    unmatched = 0
    for p in group:
        ct = cycle_type(p)
        lab = key_to_label.get((perm_order(ct), ct, oracle.trace(p)))
        if lab is None:
            unmatched += 1
        else:
            elem_label[p] = lab
            group_by_label[lab].append(p)
    timings["label_group_elements"] = time.time() - t0
    check(checks, failures, "every_group_element_identified_with_a_class",
          unmatched == 0, unmatched)
    ours_sizes = {c: len(group_by_label[c]) for c in labels}
    claimed_sizes = {c: pc[c]["size"] for c in labels}
    check(checks, failures, "class_sizes_equal_field_spectrum",
          ours_sizes == claimed_sizes,
          {c: [ours_sizes[c], claimed_sizes[c]] for c in labels
           if ours_sizes[c] != claimed_sizes[c]})
    check(checks, failures, "class_sizes_sum_51840",
          sum(ours_sizes.values()) == 51840)

    # ------------------------- literal p^k for every p in W(E6), k=1..30
    t0 = time.time()
    POWERS = list(range(1, 31))
    TRACK = (7, 9, 29, 30)
    pow_cls = {k: defaultdict(set) for k in POWERS}
    pow_tr = {k: defaultdict(set) for k in TRACK}
    pow_ct = {k: defaultdict(set) for k in TRACK}
    alt_total = Counter()
    alt_bad = Counter()
    inverse_bad = 0

    def alt(name, ok):
        alt_total[name] += 1
        if not ok:
            alt_bad[name] += 1

    compose = e6.compose
    for p in group:
        hs = [None] * 31
        hs[1] = p
        cur = p
        for k in range(2, 31):
            cur = compose(cur, p)
            hs[k] = cur
        inv = [0] * 27
        for i, x in enumerate(p):
            inv[x] = i
        pinv = tuple(inv)
        if compose(p, pinv) != ident or compose(pinv, p) != ident:
            inverse_bad += 1

        # independent addition chains for the round-34 powers
        alt("g7_as_g4_g3", compose(hs[4], hs[3]) == hs[7])
        alt("g7_as_g6_g1", compose(hs[6], p) == hs[7])
        alt("g9_as_g3_cubed",
            compose(hs[3], compose(hs[3], hs[3])) == hs[9])
        alt("g9_as_g5_g4", compose(hs[5], hs[4]) == hs[9])
        alt("g29_as_g16_g8_g4_g1",
            compose(hs[16], compose(hs[8], compose(hs[4], p))) == hs[29])
        alt("g29_as_g28_g1", compose(hs[28], p) == hs[29])
        alt("g29_as_g14_sq_g1", compose(compose(hs[14], hs[14]), p) == hs[29])
        alt("g29_as_g9_cubed_g2",
            compose(compose(hs[9], compose(hs[9], hs[9])), hs[2]) == hs[29])
        alt("g30_as_g16_g8_g4_g2",
            compose(hs[16], compose(hs[8], compose(hs[4], hs[2]))) == hs[30])
        alt("g30_as_g15_sq", compose(hs[15], hs[15]) == hs[30])
        alt("g30_as_g29_g1", compose(hs[29], p) == hs[30])
        alt("g30_as_g10_cubed",
            compose(hs[10], compose(hs[10], hs[10])) == hs[30])

        lab = elem_label[p]
        for k in POWERS:
            pow_cls[k][lab].add(elem_label[hs[k]])
        for k in TRACK:
            h = hs[k]
            pow_tr[k][lab].add(oracle.trace(h))
            pow_ct[k][lab].add(cycle_type(h))

    timings["literal_powers_1_to_30_all_51840"] = time.time() - t0
    check(checks, failures, "inverse_permutation_check_all_51840",
          inverse_bad == 0, inverse_bad)
    check(checks, failures, "all_literal_addition_chains_agree_all_51840",
          all(v == 0 for v in alt_bad.values()),
          {k: {"tested": alt_total[k], "bad": alt_bad[k]}
           for k in alt_total if alt_bad[k]})

    bad_const = {}
    for k in POWERS:
        for c in labels:
            if len(pow_cls[k][c]) != 1:
                bad_const["%d:%s" % (k, c)] = len(pow_cls[k][c])
    for k in TRACK:
        for c in labels:
            if len(pow_tr[k][c]) != 1 or len(pow_ct[k][c]) != 1:
                bad_const["tr/ct %d:%s" % (k, c)] = [
                    len(pow_tr[k][c]), len(pow_ct[k][c])]
    check(checks, failures,
          "class_trace_cycle_type_constant_on_class_k_1_to_30_all25",
          not bad_const, bad_const)

    direct_all = {k: {c: next(iter(pow_cls[k][c])) for c in labels}
                  for k in POWERS}
    trace_lit = {k: {c: next(iter(pow_tr[k][c])) for c in labels}
                 for k in TRACK}
    ctype_lit = {k: {c: next(iter(pow_ct[k][c])) for c in labels}
                 for k in TRACK}

    # stored power maps 1..6 must equal literal p^k
    check(checks, failures,
          "stored_class_power_map_1_to_6_equals_literal_group_powers",
          all(power[str(k)][c] == direct_all[k][c]
              for k in range(1, 7) for c in labels))
    check(checks, failures, "power1_is_identity_on_all25",
          all(direct_all[1][c] == c for c in labels))

    orders = {c: pc[c]["order"] for c in labels}

    # ============================================== literal g^29 / F536870912
    rem29 = {c: 29 % orders[c] for c in labels}
    check(checks, failures, "29_mod_order_values_in_0_1_2_4_5_9_all25",
          sorted(set(rem29.values())) == [0, 1, 2, 4, 5, 9],
          sorted(set(rem29.values())))
    check(checks, failures, "class_g9_equals_power3_twice_all25",
          all(direct_all[9][c] == power["3"][power["3"][c]] for c in labels),
          {c: [direct_all[9][c], power["3"][power["3"][c]]] for c in labels
           if direct_all[9][c] != power["3"][power["3"][c]]})
    formula29 = {}
    for c in labels:
        k = rem29[c]
        if k == 0:
            formula29[c] = "C1"
        elif k == 9:
            formula29[c] = direct_all[9][c]
        else:
            formula29[c] = power[str(k)][c]
    check(checks, failures, "literal_g29_equals_claimed_class_formula_all25",
          all(formula29[c] == direct_all[29][c] for c in labels),
          {c: [formula29[c], direct_all[29][c]] for c in labels
           if formula29[c] != direct_all[29][c]})
    check(checks, failures, "literal_class_g29_equals_class_g7_all25",
          all(direct_all[29][c] == direct_all[7][c] for c in labels),
          {c: [direct_all[29][c], direct_all[7][c]] for c in labels
           if direct_all[29][c] != direct_all[7][c]})
    check(checks, failures, "literal_class_g7_equals_class_g_identity_map_all25",
          all(direct_all[7][c] == c for c in labels),
          {c: direct_all[7][c] for c in labels if direct_all[7][c] != c})
    check(checks, failures, "literal_class_g29_equals_class_g_all25",
          all(direct_all[29][c] == c for c in labels),
          {c: direct_all[29][c] for c in labels if direct_all[29][c] != c})

    # trace / cycle type of literal g^29 must match its target class
    trace29_match = {c: trace_lit[29][c] == pc[direct_all[29][c]]["trace"]
                     for c in labels}
    ct29_match = {c: ctype_lit[29][c] == tuple(
        sorted(pc[direct_all[29][c]]["cycle_type_27"], reverse=True))
        for c in labels}
    check(checks, failures, "literal_g29_trace_equals_target_class_trace_all25",
          all(trace29_match.values()),
          [c for c in labels if not trace29_match[c]])
    check(checks, failures,
          "literal_g29_cycle_type_equals_target_class_cycle_type_all25",
          all(ct29_match.values()), [c for c in labels if not ct29_match[c]])

    # literal fixed lines of g^29: c1 + 29*c29, and equals number of 1-cycles
    lines29_lit = {c: ctype_lit[29][c].count(1) for c in labels}
    lines29_formula = {}
    for c in labels:
        cc = Counter(pc[c]["cycle_type_27"])
        lines29_formula[c] = sum(d * cc.get(d, 0) for d in (1, 29))
    check(checks, failures, "literal_g29_fixed_lines_equals_weight_formula_all25",
          lines29_lit == lines29_formula,
          {c: [lines29_lit[c], lines29_formula[c]] for c in labels
           if lines29_lit[c] != lines29_formula[c]})
    check(checks, failures, "no_29_cycles_in_W_E6_so_c1_equals_c1_plus_29c29",
          all(pc[c]["cycle_type_27"].count(29) == 0 for c in labels))

    # F536870912 rows and claimed fields
    rows29 = f29["rows"]
    check(checks, failures, "f29_all_36_rows",
          len(rows29) == 36 and [r["rep"] for r in rows29] == reps,
          len(rows29))
    labels_at = {e: {c: direct_all[e][c] for c in labels} for e in range(1, 31)}
    row29_bad = []
    row29_keys = {"rep", "class_f2", "class_f536870912", "t29",
                  "n_points_f536870912", "n_lines_f536870912"}
    for r in rows29:
        rep = r["rep"]
        c2 = cls_f2[rep]
        c29 = labels_at[29][c2]
        exp = {
            "rep": rep, "class_f2": c2, "class_f536870912": c29,
            "t29": trace_lit[29][c2],
            "n_points_f536870912": BASE29 + Q29 * trace_lit[29][c2],
            "n_lines_f536870912": lines29_lit[c2],
        }
        if set(r) != row29_keys or any(r[k] != v for k, v in exp.items()):
            row29_bad.append({"rep": rep, "got": r, "expected": exp})
    check(checks, failures, "f29_rows_equal_literal_g29_geometry_all36",
          not row29_bad, row29_bad[:8])

    by29 = defaultdict(list)
    for rep in reps:
        by29[labels_at[29][cls_f2[rep]]].append(rep)
    part29 = norm_blocks(by29.values())
    by_f2 = defaultdict(list)
    for rep in reps:
        by_f2[cls_f2[rep]].append(rep)
    part_f2 = norm_blocks(by_f2.values())
    by7 = defaultdict(list)
    for rep in reps:
        by7[labels_at[7][cls_f2[rep]]].append(rep)
    part7 = norm_blocks(by7.values())
    part128_stored = norm_blocks(f128["f128_frobenius_classes"]["class_to_reps"].values())

    check(checks, failures, "f29_partition_equals_literal_g7_partition",
          part29 == part7, [part29, part7])
    check(checks, failures, "f29_partition_equals_stored_f128_partition",
          part29 == part128_stored,
          {"part29": part29, "f128": part128_stored})
    check(checks, failures, "stored_f128_partition_equals_literal_g7_partition",
          part128_stored == part7)
    check(checks, failures, "f29_partition_equals_f2_class_partition",
          part29 == part_f2)
    check(checks, failures, "f29_partition_equals_f128_claim_field_true",
          f29.get("partition_equals_f128") is True)

    c29_blocks = {k: sorted(int(x) for x in v)
                  for k, v in f29["f536870912_frobenius_classes"]["class_to_reps"].items()}
    lit29_blocks = {k: sorted(v) for k, v in by29.items()}
    check(checks, failures, "f29_class_to_reps_equals_literal_g29_grouping",
          c29_blocks == lit29_blocks)
    check(checks, failures, "f29_n_classes_18",
          f29["f536870912_frobenius_classes"]["n"] == 18
          and len(by29) == 18)
    sizes29 = {k: len(v) for k, v in lit29_blocks.items()}
    check(checks, failures, "f29_class_sizes_equal_claim_and_f128_sizes",
          sizes29 == EXPECTED_SIZES_29
          and f29["f536870912_frobenius_classes"]["sizes"] == EXPECTED_SIZES_29
          and f29["f536870912_frobenius_classes"]["sizes"]
          == f128["f128_frobenius_classes"]["sizes"],
          {"literal": sizes29,
           "stored": f29["f536870912_frobenius_classes"]["sizes"]})

    point_hist29 = dict(sorted(Counter(
        BASE29 + Q29 * trace_lit[29][cls_f2[rep]] for rep in reps).items()))
    line_hist29 = dict(sorted(Counter(lines29_lit[cls_f2[rep]] for rep in reps).items()))
    check(checks, failures, "f29_point_histogram_equals_claim_and_literal",
          point_hist29 == EXPECTED_POINT_HIST_29
          and int_hist(f29["point_count_histogram"]) == EXPECTED_POINT_HIST_29,
          {"literal": point_hist29, "stored": f29["point_count_histogram"]})
    check(checks, failures, "f29_line_histogram_equals_claim_and_literal",
          line_hist29 == EXPECTED_LINE_HIST_29
          and int_hist(f29["line_count_histogram"]) == EXPECTED_LINE_HIST_29,
          {"literal": line_hist29, "stored": f29["line_count_histogram"]})

    t29_vals = sorted(set(trace_lit[29][cls_f2[rep]] for rep in reps))
    check(checks, failures, "f29_t29_values_claim",
          t29_vals == EXPECTED_T29 == f29["summary"]["t29_values"],
          t29_vals)
    check(checks, failures, "f29_min_max_points_claim_and_literal",
          f29["summary"]["min_points"] == EXPECTED_MIN_POINTS_29
          == BASE29 + Q29 * min(t29_vals)
          and f29["summary"]["max_points"] == EXPECTED_MAX_POINTS_29
          == BASE29 + Q29 * max(t29_vals))
    n27_29 = sum(1 for rep in reps if labels_at[29][cls_f2[rep]] == "C1")
    check(checks, failures, "f29_no_27_line_orbits",
          n27_29 == 0
          and f29["summary"]["n_orbits_with_27_f536870912_lines"] == 0
          and f29["summary"]["orbits_with_27_f536870912_lines"] == []
          and all(r["n_lines_f536870912"] != 27 for r in rows29))
    check(checks, failures, "f29_bounds_18_36_and_claim_fields",
          f29["bounds_f536870912_classes"]["lower"] == 18
          and f29["bounds_f536870912_classes"]["upper"] == 36
          and f29["bounds_f536870912_classes"]["statement"].startswith(
              "18 <= N_F536870912 <= 36")
          and f29["summary"]["lower_bound_f536870912_classes"] == 18
          and f29["summary"]["upper_bound_f536870912_classes"] == 36)
    check(checks, failures, "f29_all_checks_fields_true",
          all(f29["checks"].values()) and f29["checks"]["eighteen_f536870912_frobenius_classes"])
    check(checks, failures, "f29_q_from_2_q_to_536870912_rows36",
          f29["q_from"] == 2 and f29["q_to"] == Q29 and f29["n_f2_orbits"] == 36)

    # 29 is prime and only F2 among our fields is a subfield of F_2^29
    is_prime29 = 29 > 1 and all(29 % d for d in range(2, int(29 ** 0.5) + 1))
    check(checks, failures, "f29_29_is_prime_only_F2_subfield",
          is_prime29 and all(29 % e != 0 for e in range(2, 29)))

    # ============================================= literal g^30 / F1073741824
    rem30 = {c: 30 % orders[c] for c in labels}
    check(checks, failures,
          "30_mod_order_equals_claimed_by_order_all25",
          all(rem30[c] == EXPECTED_REM30_BY_ORDER[orders[c]] for c in labels),
          {c: rem30[c] for c in labels
           if rem30[c] != EXPECTED_REM30_BY_ORDER[orders[c]]})
    formula30 = {c: ("C1" if rem30[c] == 0 else power[str(rem30[c])][c])
                 for c in labels}
    check(checks, failures, "literal_g30_equals_claimed_class_formula_all25",
          all(formula30[c] == direct_all[30][c] for c in labels),
          {c: [formula30[c], direct_all[30][c]] for c in labels
           if formula30[c] != direct_all[30][c]})
    trace30_match = {c: trace_lit[30][c] == pc[direct_all[30][c]]["trace"]
                     for c in labels}
    ct30_match = {c: ctype_lit[30][c] == tuple(
        sorted(pc[direct_all[30][c]]["cycle_type_27"], reverse=True))
        for c in labels}
    check(checks, failures, "literal_g30_trace_equals_target_class_trace_all25",
          all(trace30_match.values()),
          [c for c in labels if not trace30_match[c]])
    check(checks, failures,
          "literal_g30_cycle_type_equals_target_class_cycle_type_all25",
          all(ct30_match.values()), [c for c in labels if not ct30_match[c]])

    divisors30 = (1, 2, 3, 5, 6, 10, 15, 30)
    lines30_lit = {c: ctype_lit[30][c].count(1) for c in labels}
    lines30_formula = {}
    for c in labels:
        cc = Counter(pc[c]["cycle_type_27"])
        lines30_formula[c] = sum(d * cc.get(d, 0) for d in divisors30)
    check(checks, failures,
          "literal_g30_fixed_lines_equals_sum_d_cd_all25",
          lines30_lit == lines30_formula,
          {c: [lines30_lit[c], lines30_formula[c]] for c in labels
           if lines30_lit[c] != lines30_formula[c]})

    # F1073741824 contains F4,F8,F32,F64,F1024 (degrees 2,3,5,6,10 | 30)
    check(checks, failures, "f30_contains_F4_F8_F32_F64_F1024",
          all(30 % d == 0 for d in (2, 3, 5, 6, 10)))

    rows30 = f30["rows"]
    check(checks, failures, "f30_all_36_rows",
          len(rows30) == 36 and [r["rep"] for r in rows30] == reps,
          len(rows30))
    row30_bad = []
    row30_keys = {"rep", "class_f2", "class_f1073741824", "t30",
                  "n_points_f1073741824", "n_lines_f1073741824"}
    for r in rows30:
        rep = r["rep"]
        c2 = cls_f2[rep]
        c30 = labels_at[30][c2]
        exp = {
            "rep": rep, "class_f2": c2, "class_f1073741824": c30,
            "t30": trace_lit[30][c2],
            "n_points_f1073741824": BASE30 + Q30 * trace_lit[30][c2],
            "n_lines_f1073741824": lines30_lit[c2],
        }
        if set(r) != row30_keys or any(r[k] != v for k, v in exp.items()):
            row30_bad.append({"rep": rep, "got": r, "expected": exp})
    check(checks, failures, "f30_rows_equal_literal_g30_geometry_all36",
          not row30_bad, row30_bad[:8])

    by30 = defaultdict(list)
    for rep in reps:
        by30[labels_at[30][cls_f2[rep]]].append(rep)
    lit30_blocks = {k: sorted(v) for k, v in by30.items()}
    c30_blocks = {k: sorted(int(x) for x in v)
                  for k, v in f30["f1073741824_frobenius_classes"]["class_to_reps"].items()}
    check(checks, failures, "f30_class_to_reps_equals_literal_g30_grouping",
          c30_blocks == lit30_blocks)
    sizes30 = {k: len(v) for k, v in lit30_blocks.items()}
    check(checks, failures, "f30_n_classes_5_and_sizes_claim",
          len(by30) == 5 and f30["f1073741824_frobenius_classes"]["n"] == 5
          and sizes30 == EXPECTED_SIZES_30
          and f30["f1073741824_frobenius_classes"]["sizes"] == EXPECTED_SIZES_30,
          {"literal": sizes30,
           "stored": f30["f1073741824_frobenius_classes"]["sizes"]})

    point_hist30 = dict(sorted(Counter(
        BASE30 + Q30 * trace_lit[30][cls_f2[rep]] for rep in reps).items()))
    line_hist30 = dict(sorted(Counter(lines30_lit[cls_f2[rep]] for rep in reps).items()))
    check(checks, failures, "f30_point_histogram_equals_claim_and_literal",
          point_hist30 == EXPECTED_POINT_HIST_30
          and int_hist(f30["point_count_histogram"]) == EXPECTED_POINT_HIST_30,
          {"literal": point_hist30, "stored": f30["point_count_histogram"]})
    check(checks, failures, "f30_line_histogram_equals_claim_and_literal",
          line_hist30 == EXPECTED_LINE_HIST_30
          and int_hist(f30["line_count_histogram"]) == EXPECTED_LINE_HIST_30,
          {"literal": line_hist30, "stored": f30["line_count_histogram"]})

    t30_vals = sorted(set(trace_lit[30][cls_f2[rep]] for rep in reps))
    check(checks, failures, "f30_t30_values_claim",
          t30_vals == EXPECTED_T30 == f30["summary"]["t30_values"], t30_vals)
    check(checks, failures, "f30_min_max_points_claim_and_literal",
          f30["summary"]["min_points"] == BASE30 + Q30 * min(t30_vals)
          and f30["summary"]["max_points"] == BASE30 + Q30 * max(t30_vals))

    orbits30_lit = sorted(rep for rep in reps
                          if labels_at[30][cls_f2[rep]] == "C1")
    check(checks, failures, "f30_27_line_orbits_19_claimed_list",
          orbits30_lit == EXPECTED_ORBITS_30
          and f30["summary"]["orbits_with_27_f1073741824_lines"]
          == EXPECTED_ORBITS_30
          and f30["summary"]["n_orbits_with_27_f1073741824_lines"] == 19
          and sum(1 for r in rows30 if r["n_lines_f1073741824"] == 27) == 19,
          {"literal": orbits30_lit,
           "stored": f30["summary"]["orbits_with_27_f1073741824_lines"]})
    check(checks, failures, "f30_bounds_5_20_and_claim_fields",
          f30["bounds_f1073741824_classes"]["lower"] == 5
          and f30["bounds_f1073741824_classes"]["upper"] == 20
          and f30["bounds_f1073741824_classes"]["statement"].startswith(
              "5 <= N_F1073741824 <= 20")
          and f30["summary"]["lower_bound_f1073741824_classes"] == 5
          and f30["summary"]["upper_bound_f1073741824_classes"] == 20)
    check(checks, failures, "f30_all_checks_fields_true",
          all(f30["checks"].values()))
    check(checks, failures, "f30_q_from_2_q_to_1073741824_rows36",
          f30["q_from"] == 2 and f30["q_to"] == Q30 and f30["n_f2_orbits"] == 36)

    # ---- closure: rebuild F1024 and F64 closures, then the union
    f4_isom_groups = [c["members"] for c in f4iso["f4_isomorphism_classes"]]
    f8_groups = [c["members"] for c in f8["f8_isomorphism_classes"]]
    f32_groups = f32iso["isomorphism_classes"]
    f1024_comp = norm_blocks(f1024["isomorphism_closure"]["components"])
    f64_comp = norm_blocks(f64["isomorphism_closure"]["components"])
    stored30_comp = norm_blocks(f30["isomorphism_closure"]["components"])
    check(checks, failures, "f1024_closure_rebuilt_from_f4_and_f32_isomorphisms",
          closure_components(f4_isom_groups + f32_groups, reps) == f1024_comp
          and f1024["isomorphism_closure"]["n_components"] == len(f1024_comp))
    check(checks, failures, "f64_closure_rebuilt_from_f4_and_f8_isomorphisms",
          closure_components(f4_isom_groups + f8_groups, reps) == f64_comp
          and f64["isomorphism_closure"]["n_components"] == len(f64_comp))
    union_claimed = closure_components(
        f8_groups + f32_groups + f1024_comp + f64_comp, reps)
    union_with_f4 = closure_components(
        f4_isom_groups + f8_groups + f32_groups + f64_comp + f1024_comp, reps)
    check(checks, failures,
          "f30_closure_union_f8_f32_f1024_f64_equals_stored_20_components",
          union_claimed == stored30_comp == union_with_f4
          and len(stored30_comp) == 20
          and f30["isomorphism_closure"]["n_components"] == 20,
          {"union": union_claimed, "stored": stored30_comp,
           "union_with_f4": union_with_f4})
    comp_sizes30 = dict(sorted(Counter(len(c) for c in stored30_comp).items()))
    check(checks, failures, "f30_closure_component_sizes_claim",
          comp_sizes30 == EXPECTED_COMPONENT_SIZES_30, comp_sizes30)
    check(checks, failures,
          "f30_each_closure_component_inside_one_literal_g30_class",
          all(len({labels_at[30][cls_f2[r]] for r in comp}) == 1
              for comp in stored30_comp))
    check(checks, failures,
          "f30_each_frob_class_is_a_union_of_closure_components",
          all(all(labels_at[30][cls_f2[r]] == lab for r in comp)
              for lab, block in lit30_blocks.items()
              for comp in stored30_comp if comp[0] in block))
    # all subfields whose isomorphism relations are used divide 30
    check(checks, failures,
          "f30_all_subfields_used_in_closure_divide_degree_30",
          all(30 % d == 0 for d in (2, 3, 5, 6, 10)))

    # ================================================ 30-row tower summary
    check(checks, failures, "tower_30_rows_and_q_values",
          len(tower["rows"]) == 30
          and tower["q_values"] == QS
          and [r["q"] for r in tower["rows"]] == QS)

    # bound sources
    closure_counts = {}
    for q in (1024, 4096, 16384, 32768, 65536, 262144, 1048576, 2097152,
              4194304, 16777216, 33554432, 268435456, 1073741824):
        d = inputs["f%d_base_change_geometry.json" % q]
        closure_counts[q] = d["isomorphism_closure"]["n_components"]
    check(checks, failures, "f16_isom_classes_22_f8_classes_30_f4_classes_25",
          f16iso["n_f16_isomorphism_classes"] == 22
          and f8["n_f8_isomorphism_classes"] == 30
          and f4iso["n_f4_isomorphism_classes"] == 25
          and 4 <= 8 and 3 <= 9 and 2 <= 26 and 3 <= 27)

    def derived_upper(q):
        e = q.bit_length() - 1
        if e in (1, 2, 3, 4, 5, 6):
            return ISO_EXACT[q]
        if e in (7, 11, 13, 17, 19, 23, 29):  # prime exponent: only F2 below
            return 36
        if q == 256:      # F16 subset F256; F16 has exactly 22 iso classes
            return 22
        if q in (512, 134217728):  # F8 subset; F8 has 30 iso classes
            return 30
        if q == 67108864:  # F4 subset; F4 has 25 iso classes
            return 25
        return closure_counts[q]

    tower_bad = []
    partition_sigs = {}
    tower_details = []
    for i, q in enumerate(QS):
        e = i + 1
        row = tower["rows"][i]
        mapping = {rep: labels_at[e][cls_f2[rep]] for rep in reps}
        by = defaultdict(list)
        for rep in reps:
            by[mapping[rep]].append(rep)
        blocks = norm_blocks(by.values())
        partition_sigs[q] = frozenset(frozenset(b) for b in blocks)
        nf = len(by)
        n27 = sum(1 for rep in reps if mapping[rep] == "C1")
        tvals = sorted(set(pc[mapping[rep]]["trace"] for rep in reps))
        pmin = q * q + 1 + q * min(tvals)
        pmax = q * q + 1 + q * max(tvals)
        sizes = hist_sizes(blocks)
        if q in ISO_EXACT:
            lo = hi = ISO_EXACT[q]
            exact = True
        else:
            lo = nf
            hi = derived_upper(q)
            exact = False
        expected = {
            "q": q, "degree": e, "n_frobenius_classes": nf,
            "n_iso_classes_lower": lo, "n_iso_classes_upper": hi,
            "iso_classes_exact": exact, "n_27_line_orbits": n27,
            "t_values": tvals, "min_points": pmin, "max_points": pmax,
            "invariants_complete": INVARIANTS.get(q), "aut": AUT.get(q),
            "partition_sizes": sizes,
        }
        if row != expected:
            tower_bad.append({"q": q,
                              "diff": {k: [row.get(k), v] for k, v in
                                       expected.items() if row.get(k) != v}})
        # compare stored per-field partition with literal g^e partition
        if q >= 8:
            g = inputs["f%d_base_change_geometry.json" % q]
            key = "f%d_frobenius_classes" % q
            stored = norm_blocks(g[key]["class_to_reps"].values())
        elif q == 4:
            stored = norm_blocks(e["reps"] for e in f4["partition_by_square_class"])
        else:
            stored = part_f2
        if stored != blocks:
            tower_bad.append({"q": q, "partition_mismatch": {"stored": stored,
                                                             "literal": blocks}})
        # declared bounds of the per-field JSON must agree
        if q >= 128:
            g = inputs["f%d_base_change_geometry.json" % q]
            b = g.get("bounds_f%d_classes" % q)
            if b is not None:
                lo_d, hi_d = b["lower"], b["upper"]
            else:
                s = g.get("summary", {})
                lo_d = s.get("lower_bound_f%d_classes" % q)
                hi_d = s.get("upper_bound_f%d_classes" % q)
                if hi_d is None:
                    hi_d = derived_upper(q)  # f128: only the trivial 36 upper exists
            if (lo_d, hi_d) != (lo, hi):
                tower_bad.append({"q": q, "declared_bounds": [lo_d, hi_d],
                                  "expected_bounds": [lo, hi]})
        tower_details.append({"q": q, "n_frobenius_classes": nf,
                              "n_27_line_orbits": n27, "t_values": tvals,
                              "min_points": pmin, "max_points": pmax,
                              "partition_sizes": sizes,
                              "n_iso_classes": [lo, hi]})
    check(checks, failures, "tower_all_30_rows_rebuilt_from_literal_g_e",
          not tower_bad, tower_bad[:10])
    check(checks, failures, "tower_nfrob_and_n27_hardcoded_claims",
          [r["n_frobenius_classes"] for r in tower["rows"]]
          == EXPECTED_NFROB_30ROWS
          and [r["n_27_line_orbits"] for r in tower["rows"]]
          == EXPECTED_N27_30ROWS)
    check(checks, failures, "tower_exact_counts_q_le_64",
          all(tower["rows"][i]["iso_classes_exact"] for i in range(6))
          and all(not tower["rows"][i]["iso_classes_exact"] for i in range(6, 30)))

    # same-partition groups from literal g^e
    sig = {}
    for q in QS:
        sig.setdefault(partition_sigs[q], []).append(q)
    groups_lit = sorted([sorted(v) for v in sig.values() if len(v) > 1])
    check(checks, failures, "tower_same_partition_groups_claim_and_literal",
          groups_lit == EXPECTED_GROUPS
          and tower["same_partition_groups"] == EXPECTED_GROUPS,
          {"literal": groups_lit,
           "stored": tower["same_partition_groups"]})
    check(checks, failures, "tower_group_for_536870912_and_1073741824",
          536870912 in EXPECTED_GROUPS[0]
          and all(1073741824 not in g for g in EXPECTED_GROUPS)
          and groups_lit == EXPECTED_GROUPS)

    # spot-check: q=4 partition block labels = literal class(g^2)
    sq_bad = []
    for e in f4["partition_by_square_class"]:
        for rep in e["reps"]:
            if labels_at[2][cls_f2[rep]] != e["square_class"]:
                sq_bad.append([rep, e["square_class"], labels_at[2][cls_f2[rep]]])
    check(checks, failures, "f4_square_class_labels_equal_literal_g2_all36",
          not sq_bad, sq_bad[:8])

    # ===================================================== small-q sanity
    coeffs = {o["rep"]: o["rep_coefficients"] for o in iso["orbits"]}
    check(checks, failures, "all_36_reps_have_20_coefficients",
          all(len(coeffs[r]) == 20 for r in reps))
    smallq = {}
    row4 = {r["rep"]: r for r in f4["rows"]}
    row8 = {r["rep"]: r for r in f8geo["rows"]}
    direct_ok = {}
    for e in (1, 2, 3):
        q = 2 ** e
        counts = direct_point_counts(q, reps, coeffs)
        smallq["q=%d" % q] = {"total": sum(counts.values()),
                              "min": min(counts.values()),
                              "max": max(counts.values())}
        ok = True
        for rep in reps:
            c = cls_f2[rep]
            t = pc[labels_at[e][c]]["trace"]
            if counts[rep] != q * q + 1 + q * t:
                ok = False
            if q == 4 and counts[rep] != row4[rep]["n_points_f4"]:
                ok = False
            if q == 8 and counts[rep] != row8[rep]["n_points_f8"]:
                ok = False
        direct_ok[e] = ok
    check(checks, failures,
          "small_q_direct_point_counts_F2_F4_F8_equal_formula_and_stored_rows",
          all(direct_ok.values()), direct_ok)

    timings["total"] = time.time() - t_start

    out = {
        "purpose": "Independent verification of Round 34: K2983 "
                   "(F_536870912 and F_1073741824 base changes) and "
                   "K2977 (extended 30-field tower summary).",
        "all_checks_passed": not failures,
        "n_checks": len(checks),
        "n_failed": len(failures),
        "checks": checks,
        "failures": failures,
        "inputs_sha256": sha,
        "method": {
            "weyl_group": "e6 root-reflection generators -> BFS closure "
                          "of 27-line permutations, 51840 elements; "
                          "TraceOracle exact trace on NS",
            "class_labeling": "(order, 27-cycle type, trace) key, unique "
                              "for the 25 classes of field_spectrum.json",
            "literal_powers": "p^k by repeated composition for all 51840 "
                              "p and all k=1..30; g^7,g^9,g^29,g^30 also "
                              "checked by independent addition chains",
            "geometry": "Frob over F_{2^e} is literal g^e; point count "
                        "q^2+1+q*trace(g^e); F_q-lines = fixed lines of g^e",
            "closure": "union of F8, F32, F1024, F64 isomorphism relations "
                       "(F1024/F64 closures rebuilt from F4 iso + F32/F8 iso)",
            "small_q": "direct evaluation of all 36 F2 cubic forms on "
                       "P^3(F2), P^3(F4), P^3(F8)",
            "independence": "did not import the census or tower_summary "
                            "scripts; expected Round-34 constants hard-coded",
        },
        "weyl_group": {
            "order": len(group),
            "class_sizes": {c: ours_sizes[c] for c in labels},
            "max_order": max(orders.values()) if orders else None,
        },
        "literal_powers": {
            "29_mod_order": rem29,
            "30_mod_order": rem30,
            "g29_class_map": {c: direct_all[29][c] for c in labels},
            "g7_class_map": {c: direct_all[7][c] for c in labels},
            "g9_class_map": {c: direct_all[9][c] for c in labels},
            "g30_class_map": {c: direct_all[30][c] for c in labels},
            "g29_trace": {c: trace_lit[29][c] for c in labels},
            "g30_trace": {c: trace_lit[30][c] for c in labels},
            "g29_fixed_lines": lines29_lit,
            "g30_fixed_lines": lines30_lit,
            "g29_fixed_lines_weight_formula": lines29_formula,
            "g30_fixed_lines_weight_formula": lines30_formula,
            "g29_equals_g7_all25": all(direct_all[29][c] == direct_all[7][c]
                                       for c in labels),
            "g29_equals_g_all25": all(direct_all[29][c] == c for c in labels),
            "g7_equals_g_all25": all(direct_all[7][c] == c for c in labels),
        },
        "f536870912": {
            "q": Q29, "degree": 29, "base": BASE29,
            "n_frobenius_classes": len(by29),
            "class_sizes": sizes29,
            "partition_equals_f128": part29 == part128_stored,
            "partition_equals_f2": part29 == part_f2,
            "t29_values": t29_vals,
            "point_histogram": {str(k): v for k, v in point_hist29.items()},
            "line_histogram": {str(k): v for k, v in line_hist29.items()},
            "n_27_line_orbits": n27_29,
            "min_points": BASE29 + Q29 * min(t29_vals),
            "max_points": BASE29 + Q29 * max(t29_vals),
            "bounds": [18, 36],
        },
        "f1073741824": {
            "q": Q30, "degree": 30, "base": BASE30,
            "n_frobenius_classes": len(by30),
            "class_sizes": sizes30,
            "t30_values": t30_vals,
            "point_histogram": {str(k): v for k, v in point_hist30.items()},
            "line_histogram": {str(k): v for k, v in line_hist30.items()},
            "n_27_line_orbits": len(orbits30_lit),
            "orbits_with_27_lines": orbits30_lit,
            "closure_n_components": len(stored30_comp),
            "closure_component_sizes": comp_sizes30,
            "closure_components": stored30_comp,
            "bounds": [5, 20],
        },
        "tower_summary": {
            "n_rows": len(tower["rows"]),
            "n_frobenius_classes": [r["n_frobenius_classes"] for r in tower["rows"]],
            "n_27_line_orbits": [r["n_27_line_orbits"] for r in tower["rows"]],
            "rows": tower_details,
            "same_partition_groups": groups_lit,
        },
        "small_q": smallq,
        "notes": [
            "F536870912 = F_{2^29}: 29 is prime, so among the tower fields "
            "only F2 is a subfield; trivial upper bound 36 = #F2-isomorphism "
            "classes, lower bound 18 = #Frobenius classes.",
            "Lower bounds are #Frobenius classes because F_q-isomorphic "
            "forms have conjugate geometric Frobenius in W(E6); distinct "
            "classes therefore cannot be F_q-isomorphic.  Upper bounds are "
            "the numbers of isomorphism-closure components from isomorphisms "
            "over subfields that persist to F_q: that relation is contained "
            "in F_q-isomorphism, so the number of its components bounds "
            "#F_q-isomorphism classes from above.",
            "For F536870912, 29 is coprime to every W(E6) element order "
            "(orders <= 12), so every g^29 has the same 27-cycle type as g; "
            "c1 + 29*c29 = c1.  Indeed class(g^29) = class(g) for all 25 "
            "classes, hence the partition is exactly the F2 class partition, "
            "which equals the stored F128 partition (class(g^7) = class(g)).",
            "For F1073741824 the fixed lines of g^30 equal "
            "sum_{d|30} d*c_d (cycles of length dividing 30); this is not "
            "the same as c1, and the stored per-row values match it exactly.",
            "The closure upper bound 20 is valid because all subfield "
            "isomorphism relations used (F4,F8,F32,F64,F1024) persist to "
            "F_{2^30}; the union of the F8/F32/F1024/F64 relations (and "
            "also with F4 isomorphisms) has exactly the stored 20 components.",
            "No discrepancy found; all checks passed."
            if not failures else
            "DISCREPANCIES FOUND: see failures.",
        ],
        "timings_seconds": timings,
    }
    with open(os.path.join(OUT, "verify_f536870912_f1073741824_geometry.json"),
              "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks:", len(checks), "failed:", len(failures))
    if failures:
        for f in failures[:20]:
            print("FAIL:", f["check"], str(f["detail"])[:500])
    print("timings:", {k: round(v, 2) for k, v in timings.items()})
    return out


if __name__ == "__main__":
    main()
