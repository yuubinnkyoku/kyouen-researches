"""Independent verification of Round 33: F134217728 and F268435456 base changes.

Verifies output/f134217728_base_change_geometry.json,
output/f268435456_base_change_geometry.json and the extended
output/tower_summary.json (28 rows) without importing
f134217728_f268435456_census.py or tower_summary.py.

Method:
  1. Enumerate all 51840 elements of W(E6) via e6.enumerate_group(e6.generators());
     label every element by (order, 27-cycle type, TraceOracle trace) and check
     the 25 labels of field_spectrum.json are reproduced with the right sizes.
  2. Compute literal p^k for every p in W(E6) and every k=1..28 by repeated
     composition (and independently by addition chains for g^4,g^7,g^8,g^9,
     g^12,g^14,g^16,g^18,g^27,g^28).  Check that class, trace and cycle type of
     p^k depend only on the class of p, for every k=1..28.  This gives literal
     class(g^27), class(g^28) and literal fixed-line counts for all 25 classes.
  3. Verify the F134217728 claims: 27 mod order in {0,1,2,3,7}; literal
     class(g^27) equals the stated formula, equals literal class(g^9), and
     matches the stored F512 partition label-by-label; point histogram, line
     formula, 27-line orbits, bounds and F8-closure containment.
  4. Verify the F268435456 claims: 28 mod order in {0,1,3,4,8}; literal
     class(g^28) equals literal class(g^4) (hence the F16 partition) and
     power[4] on all 25 classes; literal class(g^14) equals literal class(g^2);
     point histogram, line formula, 27-line orbits, closure (F16 classes +
     F16384 components -> 22 components), bounds.
  5. Rebuild all 28 tower_summary.json rows from literal g^e for q=2^e and
     compare counts, t-values, point ranges, partition sizes, exact counts,
     bounds, invariants/Aut fields and same_partition_groups.
  6. Small-q sanity: direct evaluation of the 36 F2 forms at all projective
     points of F2^4, F4^4 and F8^4, comparing the direct point counts with
     q^2+1+q*t (literal trace) and with the stored F2/F4/F8 row counts; also
     check stored F4/F8/F16/F512 rows against literal g^e.

Writes only output/verify_f134217728_f268435456_geometry.json.
Run:  uv run --locked python -B verify_f134217728_f268435456_geometry.py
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
Q27 = 134217728
Q28 = 268435456
BASE27 = Q27 * Q27 + 1
BASE28 = Q28 * Q28 + 1

QS = [2 ** e for e in range(1, 29)]

# Round-33 claimed constants, hard-coded so a changed JSON cannot move them.
EXPECTED_SIZES_27 = {
    "C1": 4, "C2": 2, "C3": 4, "C4": 4, "C15": 2, "C16": 4, "C17": 3,
    "C18": 2, "C19": 3, "C20": 6, "C25": 2,
}
EXPECTED_POINT_HIST_27 = {
    18014398375264257: 7, 18014398509481985: 2, 18014398643699713: 9,
    18014398777917441: 2, 18014398912135169: 8, 18014399180570625: 4,
    18014399449006081: 4,
}
EXPECTED_LINE_HIST_27 = {0: 2, 1: 9, 2: 2, 3: 11, 5: 2, 7: 2, 15: 4, 27: 4}
EXPECTED_ORBITS_27 = [66912, 67195, 70193, 72226]
EXPECTED_T27 = [-1, 0, 1, 2, 3, 5, 7]
EXPECTED_MIN_POINTS_27 = 18014398375264257
EXPECTED_MAX_POINTS_27 = 18014399449006081
EXPECTED_STMT_27 = ("11 <= N_F134217728 <= 30 (F134217728-Frobenius "
                    "classes; F8 closure 30)")

EXPECTED_SIZES_28 = {
    "C1": 5, "C3": 6, "C6": 9, "C9": 4, "C11": 6, "C14": 2, "C15": 4,
}
EXPECTED_POINT_HIST_28 = {
    72057593501057025: 6, 72057593769492481: 6, 72057594306363393: 6,
    72057594574798849: 4, 72057595111669761: 9, 72057595916976129: 5,
}
EXPECTED_LINE_HIST_28 = {0: 12, 2: 4, 3: 6, 9: 9, 27: 5}
EXPECTED_ORBITS_28 = [66880, 66881, 66882, 66891, 67920]
EXPECTED_T28 = [-2, -1, 1, 2, 4, 7]
EXPECTED_MIN_POINTS_28 = 72057593501057025
EXPECTED_MAX_POINTS_28 = 72057595916976129
EXPECTED_STMT_28 = ("7 <= N_F268435456 <= 22 (F268435456-Frobenius "
                    "classes; F16/F16384 closure)")
EXPECTED_CLOSURE_SIZES_28 = {"1": 13, "2": 6, "3": 1, "4": 2}

EXPECTED_NFROB = [18, 10, 12, 7, 17, 6, 18, 6, 11, 9, 18, 4, 18, 10,
                  10, 6, 18, 5, 18, 6, 12, 10, 18, 3, 17, 10, 11, 7]
EXPECTED_N27 = [0, 2, 2, 5, 2, 15, 0, 11, 4, 6, 0, 24, 0, 2, 4, 11,
                0, 17, 0, 9, 2, 2, 0, 30, 2, 2, 4, 5]
EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608],
    [4, 16384, 4194304, 67108864],
    [8, 2097152],
    [16, 268435456],
    [32, 33554432],
    [256, 65536],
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
    268435456: (7, 22),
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

EXPECTED_ROW_27 = {
    "q": Q27, "degree": 27, "n_frobenius_classes": 11,
    "n_iso_classes_lower": 11, "n_iso_classes_upper": 30,
    "iso_classes_exact": False, "n_27_line_orbits": 4,
    "t_values": [-1, 0, 1, 2, 3, 5, 7],
    "min_points": 18014398375264257, "max_points": 18014399449006081,
    "invariants_complete": None, "aut": None,
    "partition_sizes": {"2": 4, "3": 2, "4": 4, "6": 1},
}
EXPECTED_ROW_28 = {
    "q": Q28, "degree": 28, "n_frobenius_classes": 7,
    "n_iso_classes_lower": 7, "n_iso_classes_upper": 22,
    "iso_classes_exact": False, "n_27_line_orbits": 5,
    "t_values": [-2, -1, 1, 2, 4, 7],
    "min_points": 72057593501057025, "max_points": 72057595916976129,
    "invariants_complete": None, "aut": None,
    "partition_sizes": {"2": 1, "4": 2, "5": 1, "6": 2, "9": 1},
}

INPUT_FILES = [
    "f134217728_base_change_geometry.json",
    "f268435456_base_change_geometry.json",
    "tower_summary.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f512_base_change_geometry.json",
    "f16_base_change_geometry.json",
    "f16_isomorphism_classes_final.json",
    "f16384_base_change_geometry.json",
    "f8_isomorphism_classes.json",
    "f8_base_change_geometry.json",
    "f4_base_change_geometry.json",
    "q2_geometric_fingerprints.json",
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


def blocks_from_mapping(mapping):
    by = defaultdict(list)
    for rep, lab in mapping.items():
        by[lab].append(rep)
    return {lab: sorted(v) for lab, v in by.items()}


def norm_blocks(blocks):
    if isinstance(blocks, dict):
        blocks = blocks.values()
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
    nz = {rep: [i for i, co in enumerate(coeffs[rep]) if co]
          for rep in reps}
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
        raise AssertionError("non-homogeneous zero count at q=%d" % q)
    return {rep: zeros[rep] // (q - 1) for rep in reps}


def main():
    t_start = time.time()
    timings = {}
    checks = {}
    failures = []

    # ------------------------------------------------------------ load inputs
    inputs = {name: load_json(name) for name in INPUT_FILES}
    iso = inputs["f2_isomorphism_classes.json"]
    fs = inputs["field_spectrum.json"]
    pm = inputs["class_power_map.json"]
    f134 = inputs["f134217728_base_change_geometry.json"]
    f268 = inputs["f268435456_base_change_geometry.json"]
    f512 = inputs["f512_base_change_geometry.json"]
    f16geo = inputs["f16_base_change_geometry.json"]
    f16iso = inputs["f16_isomorphism_classes_final.json"]
    f16384 = inputs["f16384_base_change_geometry.json"]
    f8iso = inputs["f8_isomorphism_classes.json"]
    f8geo = inputs["f8_base_change_geometry.json"]
    f4geo = inputs["f4_base_change_geometry.json"]
    q2geom = inputs["q2_geometric_fingerprints.json"]
    tower = inputs["tower_summary.json"]

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc)
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    power = pm["power"]
    check(checks, failures, "twenty_five_f2_classes_and_36_f2_orbits",
          len(labels) == 25 and len(reps) == 36 and len(set(reps)) == 36,
          (len(labels), len(reps)))

    # ------------------------------------------------ W(E6) and class labeling
    t0 = time.time()
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    timings["enumerate_group"] = time.time() - t0
    check(checks, failures, "group_order_51840_distinct",
          len(group) == 51840 and len(set(group)) == 51840, len(group))
    check(checks, failures, "identity_trace_7", oracle.trace(ident) == 7)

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

    # ------------------------------------- literal p^k for all k=1..28
    t0 = time.time()
    POWERS = list(range(1, 29))
    pow_cls = {k: defaultdict(set) for k in POWERS}
    pow_tr = {k: defaultdict(set) for k in POWERS}
    pow_ct = {k: defaultdict(set) for k in POWERS}
    alt_total = Counter()
    alt_bad = Counter()
    unmatched_powers = 0
    inverse_bad = 0

    def alt(name, ok):
        alt_total[name] += 1
        if not ok:
            alt_bad[name] += 1

    for p in group:
        hs = {1: p}
        cur = p
        for k in range(2, 29):
            cur = e6.compose(cur, p)
            hs[k] = cur

        inv = [0] * 27
        for i, x in enumerate(p):
            inv[x] = i
        pinv = tuple(inv)
        if e6.compose(p, pinv) != ident or e6.compose(pinv, p) != ident:
            inverse_bad += 1

        alt("g4_as_g2_sq", e6.compose(hs[2], hs[2]) == hs[4])
        alt("g7_as_g4_g3", e6.compose(hs[4], hs[3]) == hs[7])
        alt("g8_as_g4_sq", e6.compose(hs[4], hs[4]) == hs[8])
        alt("g9_as_g3_cubed",
            e6.compose(hs[3], e6.compose(hs[3], hs[3])) == hs[9])
        alt("g12_as_g6_sq", e6.compose(hs[6], hs[6]) == hs[12])
        alt("g14_as_g7_sq", e6.compose(hs[7], hs[7]) == hs[14])
        alt("g16_as_g8_sq", e6.compose(hs[8], hs[8]) == hs[16])
        alt("g18_as_g9_sq", e6.compose(hs[9], hs[9]) == hs[18])
        alt("g27_as_g9_cubed",
            e6.compose(hs[9], e6.compose(hs[9], hs[9])) == hs[27])
        alt("g27_as_g14_g13", e6.compose(hs[14], hs[13]) == hs[27])
        alt("g27_as_g16_g11", e6.compose(hs[16], hs[11]) == hs[27])
        alt("g27_as_g7_g20", e6.compose(hs[7], hs[20]) == hs[27])
        alt("g27_as_g26_g", e6.compose(hs[26], p) == hs[27])
        alt("g27_as_g25_g2", e6.compose(hs[25], hs[2]) == hs[27])
        alt("g28_as_g14_sq", e6.compose(hs[14], hs[14]) == hs[28])
        alt("g28_as_g16_g12", e6.compose(hs[16], hs[12]) == hs[28])
        alt("g28_as_g27_g", e6.compose(hs[27], p) == hs[28])
        alt("g28_as_g25_g3", e6.compose(hs[25], hs[3]) == hs[28])
        alt("g28_as_g4_g8_g16",
            e6.compose(e6.compose(hs[4], hs[8]), hs[16]) == hs[28])

        lab = elem_label[p]
        for k in POWERS:
            h = hs[k]
            ct = cycle_type(h)
            tr = oracle.trace(h)
            labk = key_to_label.get((perm_order(ct), ct, tr))
            if labk is None:
                unmatched_powers += 1
            else:
                pow_cls[k][lab].add(labk)
            pow_tr[k][lab].add(tr)
            pow_ct[k][lab].add(ct)
    timings["literal_powers_1_to_28"] = time.time() - t0

    alt_ok = all(v == 0 for v in alt_bad.values())
    check(checks, failures, "inverse_permutation_check_all_51840",
          inverse_bad == 0, inverse_bad)
    check(checks, failures, "all_literal_addition_chains_agree_all_51840", alt_ok,
          {k: {"tested": alt_total[k], "bad": alt_bad[k]}
           for k in alt_total if alt_bad[k]})
    check(checks, failures, "all_power_classes_identified",
          unmatched_powers == 0, unmatched_powers)

    bad_const = {}
    for k in POWERS:
        for c in labels:
            if (len(pow_cls[k][c]) != 1 or len(pow_tr[k][c]) != 1
                    or len(pow_ct[k][c]) != 1):
                bad_const["%d:%s" % (k, c)] = [
                    len(pow_cls[k][c]), len(pow_tr[k][c]),
                    len(pow_ct[k][c])]
    check(checks, failures,
          "class_trace_cycle_type_constant_on_class_for_k_1_to_28_all25",
          not bad_const, bad_const)

    direct = {k: {c: next(iter(pow_cls[k][c])) for c in labels}
              for k in POWERS}
    trace_k = {k: {c: next(iter(pow_tr[k][c])) for c in labels}
               for k in POWERS}
    ctype_k = {k: {c: next(iter(pow_ct[k][c])) for c in labels}
               for k in POWERS}
    lines_k = {k: {c: ctype_k[k][c].count(1) for c in labels}
               for k in POWERS}

    check(checks, failures,
          "stored_class_power_map_1_to_6_equals_literal_group_powers",
          all(power[str(k)][c] == direct[k][c]
              for k in range(1, 7) for c in labels))
    check(checks, failures, "power1_is_identity_on_all25",
          all(direct[1][c] == c for c in labels))

    # -------------------------------- trace / cycle type of literal g^27, g^28
    trace27_match = {}
    ct27_match = {}
    trace28_match = {}
    ct28_match = {}
    for c in labels:
        tgt27 = direct[27][c]
        tgt28 = direct[28][c]
        trace27_match[c] = (trace_k[27][c] == pc[tgt27]["trace"])
        ct27_match[c] = (ctype_k[27][c] == tuple(
            sorted(pc[tgt27]["cycle_type_27"], reverse=True)))
        trace28_match[c] = (trace_k[28][c] == pc[tgt28]["trace"])
        ct28_match[c] = (ctype_k[28][c] == tuple(
            sorted(pc[tgt28]["cycle_type_27"], reverse=True)))
    check(checks, failures,
          "literal_g27_trace_equals_target_class_trace_all25",
          all(trace27_match.values()),
          [c for c in labels if not trace27_match[c]])
    check(checks, failures,
          "literal_g27_cycle_type_equals_target_class_cycle_type_all25",
          all(ct27_match.values()),
          [c for c in labels if not ct27_match[c]])
    check(checks, failures,
          "literal_g28_trace_equals_target_class_trace_all25",
          all(trace28_match.values()),
          [c for c in labels if not trace28_match[c]])
    check(checks, failures,
          "literal_g28_cycle_type_equals_target_class_cycle_type_all25",
          all(ct28_match.values()),
          [c for c in labels if not ct28_match[c]])

    # ------------------------------------------------- F134217728 class map
    rem27 = {c: 27 % pc[c]["order"] for c in labels}
    rem9 = {c: 9 % pc[c]["order"] for c in labels}
    check(checks, failures,
          "27_mod_order_values_0_1_2_3_7_for_all25",
          sorted(set(rem27.values())) == [0, 1, 2, 3, 7],
          sorted(set(rem27.values())))
    formula27 = {}
    for c in labels:
        k = rem27[c]
        if k == 0:
            formula27[c] = "C1"
        elif k == 7:
            formula27[c] = c
        else:
            formula27[c] = power[str(k)][c]
    check(checks, failures,
          "literal_g27_class_equals_order_power_formula_all25",
          all(direct[27][c] == formula27[c] for c in labels),
          {c: [direct[27][c], formula27[c]] for c in labels
           if direct[27][c] != formula27[c]})
    check(checks, failures,
          "literal_g27_class_equals_literal_g9_class_all25",
          all(direct[27][c] == direct[9][c] for c in labels),
          {c: [direct[27][c], direct[9][c]] for c in labels
           if direct[27][c] != direct[9][c]})
    check(checks, failures,
          "g27_identity_class_iff_order_divides_27_all25",
          all((direct[27][c] == "C1") == (27 % pc[c]["order"] == 0)
              for c in labels))
    rem7_classes = sorted(c for c in labels if rem27[c] == 7)
    check(checks, failures,
          "g7_class_equals_class_g_on_27_mod_order_7_classes",
          rem7_classes == ["C25"]
          and all(direct[7][c] == c for c in rem7_classes), rem7_classes)
    rem27_from_9 = {c: (direct[27][c] == direct[9][c],
                        27 % pc[c]["order"], 9 % pc[c]["order"])
                    for c in labels
                    if 27 % pc[c]["order"] != 9 % pc[c]["order"]}

    blocks27 = blocks_from_mapping(
        {rep: direct[27][cls_f2[rep]] for rep in reps})
    stored27_c2r = f134["f134217728_frobenius_classes"]["class_to_reps"]
    stored27_sizes = f134["f134217728_frobenius_classes"]["sizes"]
    check(checks, failures,
          "f134_partition_from_literal_g27_equals_stored_class_to_reps",
          {k: sorted(v) for k, v in stored27_c2r.items()} == blocks27,
          {k: [stored27_c2r.get(k), blocks27.get(k)]
           for k in set(stored27_c2r) | set(blocks27)
           if sorted(stored27_c2r.get(k, [])) != blocks27.get(k)})
    check(checks, failures, "f134_partition_sizes_equal_claim",
          {c: len(blocks27.get(c, [])) for c in sorted(blocks27, key=lambda x: int(x[1:]))}
          == EXPECTED_SIZES_27,
          {c: len(blocks27.get(c, [])) for c in sorted(blocks27,
                                                     key=lambda x: int(x[1:]))})
    check(checks, failures, "f134_stored_sizes_equal_claim",
          stored27_sizes == EXPECTED_SIZES_27,
          stored27_sizes)
    check(checks, failures, "f134_11_frobenius_classes",
          len(blocks27) == 11 and f134["f134217728_frobenius_classes"]["n"] == 11)

    # F512 partition equality (label-by-label, literal g^9 and stored F512)
    blocks9 = blocks_from_mapping(
        {rep: direct[9][cls_f2[rep]] for rep in reps})
    stored512_c2r = f512["f512_frobenius_classes"]["class_to_reps"]
    stored512_blocks = {k: sorted(v) for k, v in stored512_c2r.items()}
    check(checks, failures,
          "f512_stored_partition_equals_literal_g9_partition",
          stored512_blocks == blocks9,
          {k: [stored512_blocks.get(k), blocks9.get(k)]
           for k in set(stored512_blocks) | set(blocks9)
           if stored512_blocks.get(k) != blocks9.get(k)})
    check(checks, failures,
          "f134_partition_equals_f512_partition_literal_and_stored",
          blocks27 == blocks9 == stored512_blocks
          and f134["partition_equals_f512"] is True)
    check(checks, failures,
          "f134_c2r_equals_f512_c2r_returned_labels",
          stored27_c2r == stored512_c2r)
    check(checks, failures,
          "f134_stored_frobenius_n_matches_literal_11",
          f134["f134217728_frobenius_classes"]["n"] == len(blocks27) == 11)

    # F8 closure containment (30 classes persist over F134217728)
    f8_blocks = [sorted(m["members"]) for m in f8iso["f8_isomorphism_classes"]]
    f8_blocks.sort()
    f8_cover = sorted(x for b in f8_blocks for x in b)
    f8_bad = [b for b in f8_blocks
              if len({direct[27][cls_f2[r]] for r in b}) != 1]
    f8_per_frob = Counter(direct[27][cls_f2[b[0]]] for b in f8_blocks)
    check(checks, failures,
          "f8_isomorphism_classes_30_cover_36_once",
          len(f8_blocks) == 30 and len(set(map(tuple, f8_blocks))) == 30
          and f8_cover == reps
          and f8iso["n_f8_isomorphism_classes"] == 30,
          (len(f8_blocks), len(f8_cover)))
    check(checks, failures,
          "each_f8_isomorphism_class_inside_one_f134_frobenius_class",
          not f8_bad, f8_bad)
    check(checks, failures, "f134_contains_f8_and_f512",
          27 % 3 == 0 and 27 % 9 == 0)
    check(checks, failures, "f134_upper_bound_30_from_f8_closure",
          len(f8_blocks) == 30 and f134["bounds_f134217728_classes"]["upper"] == 30
          and f134["bounds_f134217728_classes"]["lower"] == len(blocks27) == 11)

    # F134217728 rows rebuilt from literal g^27
    rows27 = []
    for rep in reps:
        c = cls_f2[rep]
        c27 = direct[27][c]
        cc = Counter(pc[c]["cycle_type_27"])
        nl_formula = sum(d * cc.get(d, 0) for d in (1, 3, 9, 27))
        nl_literal = lines_k[27][c]
        tr = trace_k[27][c]
        rows27.append({
            "rep": rep, "class_f2": c, "class_f134217728": c27,
            "t27": tr,
            "n_points_f134217728": BASE27 + Q27 * tr,
            "n_lines_f134217728": nl_literal,
            "_nl_formula": nl_formula,
        })
    stored27_rows = {int(r["rep"]): r for r in f134["rows"]}
    rows27_bad = []
    for r in rows27:
        exp = {k: v for k, v in r.items() if not k.startswith("_")}
        if stored27_rows.get(r["rep"]) != exp:
            rows27_bad.append({"rep": r["rep"], "rebuilt": exp,
                               "stored": stored27_rows.get(r["rep"])})
    check(checks, failures, "f134_all_36_rows_equal_literal_rebuild",
          len(stored27_rows) == 36 and not rows27_bad, rows27_bad[:4])
    check(checks, failures,
          "f134_line_formula_c1_3c3_9c9_27c27_equals_literal_fixed_lines_all36",
          all(r["_nl_formula"] == r["n_lines_f134217728"] for r in rows27),
          [r["rep"] for r in rows27
           if r["_nl_formula"] != r["n_lines_f134217728"]])
    check(checks, failures,
          "f134_points_equal_q2_plus_1_plus_q_t27_all36",
          all(r["n_points_f134217728"] == BASE27 + Q27 * r["t27"]
              for r in rows27))
    check(checks, failures,
          "f134_points_histogram_equals_claim",
          dict(Counter(r["n_points_f134217728"] for r in rows27))
          == EXPECTED_POINT_HIST_27
          and int_hist(f134["point_count_histogram"])
          == EXPECTED_POINT_HIST_27,
          dict(Counter(r["n_points_f134217728"] for r in rows27)))
    check(checks, failures,
          "f134_lines_histogram_equals_claim",
          dict(Counter(r["n_lines_f134217728"] for r in rows27))
          == EXPECTED_LINE_HIST_27
          and int_hist(f134["line_count_histogram"])
          == EXPECTED_LINE_HIST_27,
          dict(Counter(r["n_lines_f134217728"] for r in rows27)))
    orbits27 = sorted(r["rep"] for r in rows27
                      if r["n_lines_f134217728"] == 27)
    check(checks, failures, "f134_27_line_orbits_equal_claim",
          orbits27 == EXPECTED_ORBITS_27
          and orbits27 == blocks27.get("C1")
          and f134["summary"]["orbits_with_27_f134217728_lines"] == orbits27,
          orbits27)
    t27_values = sorted({r["t27"] for r in rows27})
    check(checks, failures, "f134_t27_values_equal_claim",
          t27_values == EXPECTED_T27, t27_values)
    check(checks, failures, "f134_point_range_equals_claim",
          min(r["n_points_f134217728"] for r in rows27)
          == EXPECTED_MIN_POINTS_27
          and max(r["n_points_f134217728"] for r in rows27)
          == EXPECTED_MAX_POINTS_27
          and f134["summary"]["min_points"] == EXPECTED_MIN_POINTS_27
          and f134["summary"]["max_points"] == EXPECTED_MAX_POINTS_27)
    computed_summary27 = {
        "t27_values": t27_values,
        "min_points": EXPECTED_MIN_POINTS_27,
        "max_points": EXPECTED_MAX_POINTS_27,
        "n_orbits_with_27_f134217728_lines": len(orbits27),
        "orbits_with_27_f134217728_lines": orbits27,
        "lower_bound_f134217728_classes": len(blocks27),
        "upper_bound_f134217728_classes": 30,
    }
    check(checks, failures, "f134_summary_block_equals_literal_rebuild",
          f134["summary"] == computed_summary27, f134["summary"])
    check(checks, failures, "f134_bounds_block_equals_claim",
          f134["bounds_f134217728_classes"] == {
              "lower": 11, "upper": 30, "statement": EXPECTED_STMT_27},
          f134["bounds_f134217728_classes"])
    check(checks, failures, "f134_checks_block_all_true",
          f134["checks"] == {
              "all_36_rows": True,
              "eleven_f134217728_frobenius_classes": True,
              "partition_equals_f512": True},
          f134["checks"])
    check(checks, failures, "f134_header_fields",
          f134["q_from"] == 2 and f134["q_to"] == Q27
          and f134["n_f2_orbits"] == 36)

    # ------------------------------------------------- F268435456 class map
    rem28 = {c: 28 % pc[c]["order"] for c in labels}
    rem4 = {c: 4 % pc[c]["order"] for c in labels}
    check(checks, failures,
          "28_mod_order_values_0_1_3_4_8_for_all25",
          sorted(set(rem28.values())) == [0, 1, 3, 4, 8],
          sorted(set(rem28.values())))
    check(checks, failures,
          "literal_g28_class_equals_literal_g4_class_all25",
          all(direct[28][c] == direct[4][c] for c in labels),
          {c: [direct[28][c], direct[4][c]] for c in labels
           if direct[28][c] != direct[4][c]})
    check(checks, failures,
          "literal_g28_class_equals_stored_power4_all25",
          all(direct[28][c] == power["4"][c] for c in labels),
          {c: [direct[28][c], power["4"][c]] for c in labels
           if direct[28][c] != power["4"][c]})
    check(checks, failures,
          "literal_g14_class_equals_literal_g2_class_all25_and_stored_power2",
          all(direct[14][c] == direct[2][c] == power["2"][c]
              for c in labels),
          {c: [direct[14][c], direct[2][c], power["2"][c]]
           for c in labels if not
           (direct[14][c] == direct[2][c] == power["2"][c])})
    check(checks, failures,
          "g28_identity_class_iff_order_divides_28_all25",
          all((direct[28][c] == "C1") == (28 % pc[c]["order"] == 0)
              for c in labels))
    check(checks, failures, "g28_class_equals_power2_of_g14_class_all25",
          all(direct[28][c] == power["2"][direct[14][c]] for c in labels))

    blocks28 = blocks_from_mapping(
        {rep: direct[28][cls_f2[rep]] for rep in reps})
    blocks4 = blocks_from_mapping(
        {rep: direct[4][cls_f2[rep]] for rep in reps})
    stored28_c2r = f268["f268435456_frobenius_classes"]["class_to_reps"]
    stored28_sizes = f268["f268435456_frobenius_classes"]["sizes"]
    check(checks, failures,
          "f268_partition_from_literal_g28_equals_stored_class_to_reps",
          {k: sorted(v) for k, v in stored28_c2r.items()} == blocks28,
          {k: [stored28_c2r.get(k), blocks28.get(k)]
           for k in set(stored28_c2r) | set(blocks28)
           if sorted(stored28_c2r.get(k, [])) != blocks28.get(k)})
    check(checks, failures, "f268_partition_sizes_equal_claim",
          {c: len(blocks28.get(c, []))
           for c in sorted(blocks28, key=lambda x: int(x[1:]))}
          == EXPECTED_SIZES_28,
          {c: len(blocks28.get(c, []))
           for c in sorted(blocks28, key=lambda x: int(x[1:]))})
    check(checks, failures, "f268_stored_sizes_equal_claim",
          stored28_sizes == EXPECTED_SIZES_28, stored28_sizes)
    check(checks, failures, "f268_7_frobenius_classes",
          len(blocks28) == 7
          and f268["f268435456_frobenius_classes"]["n"] == 7)

    # F16 Frobenius partition equality (stored + literal g^4)
    stored16_c2r = f16geo["f16_frobenius_classes"]["class_to_reps"]
    stored16_blocks = {k: sorted(v) for k, v in stored16_c2r.items()}
    check(checks, failures,
          "f16_stored_frobenius_partition_equals_literal_g4_partition",
          stored16_blocks == blocks4,
          {k: [stored16_blocks.get(k), blocks4.get(k)]
           for k in set(stored16_blocks) | set(blocks4)
           if stored16_blocks.get(k) != blocks4.get(k)})
    check(checks, failures,
          "f268_partition_equals_f16_partition_literal_and_stored",
          blocks28 == blocks4 == stored16_blocks)
    check(checks, failures, "f268_c2r_equals_f16_c2r_returned_labels",
          stored28_c2r == stored16_c2r)
    check(checks, failures,
          "f268_stored_frobenius_n_matches_literal_7",
          f268["f268435456_frobenius_classes"]["n"] == len(blocks28) == 7)

    # F16 / F16384 isomorphism closure
    f16_blocks = norm_blocks(f16iso["isomorphism_classes"])
    f16384_blocks = norm_blocks(
        f16384["isomorphism_closure"]["components"])
    check(checks, failures, "f16_iso_classes_22_cover_36_once",
          len(f16_blocks) == 22 and len(f16iso["isomorphism_classes"]) == 22
          and sorted(x for b in f16_blocks for x in b) == reps)
    check(checks, failures, "f16384_closure_25_components_cover_36_once",
          len(f16384_blocks) == 25
          and f16384["isomorphism_closure"]["n_components"] == 25
          and sorted(x for b in f16384_blocks for x in b) == reps)
    f16_set = {frozenset(b) for b in f16_blocks}
    f16384_refines_f16 = all(
        any(frozenset(b) <= fb for fb in f16_set) for b in f16384_blocks)
    f16_union_f16384 = all(
        any(frozenset(b) <= frozenset(fb) for b in f16384_blocks)
        for fb in f16_blocks)
    check(checks, failures,
          "f16384_closure_refines_f16_iso_classes",
          f16384_refines_f16 and f16_union_f16384,
          {"f16384_in_f16": f16384_refines_f16,
           "f16_union_f16384": f16_union_f16384})
    computed_closure28 = closure_components(
        [list(b) for b in f16_blocks] + [list(b) for b in f16384_blocks],
        reps)
    check(checks, failures,
          "f268_closure_rebuilt_from_f16_and_f16384_equals_22_components",
          computed_closure28 == f16_blocks
          and len(computed_closure28) == 22
          and norm_blocks(f268["isomorphism_closure"]["components"])
          == computed_closure28,
          len(computed_closure28))
    check(checks, failures,
          "f268_closure_component_sizes_match_claim_pattern",
          hist_sizes(computed_closure28) == EXPECTED_CLOSURE_SIZES_28,
          hist_sizes(computed_closure28))
    comp_bad = [b for b in computed_closure28
                if len({direct[28][cls_f2[r]] for r in b}) != 1]
    check(checks, failures,
          "each_f268_closure_component_inside_one_f268_frobenius_class",
          not comp_bad, comp_bad)
    per_class_comps = Counter(
        direct[28][cls_f2[b[0]]] for b in computed_closure28)
    check(checks, failures,
          "f268_each_frobenius_class_is_union_of_closure_components",
          all(blocks28[c] == sorted(x for b in computed_closure28
                                    if direct[28][cls_f2[b[0]]] == c
                                    for x in b)
              for c in blocks28))
    check(checks, failures,
          "f268_closure_22_upper_bound_is_valid_given_22_components",
          f268["isomorphism_closure"]["n_components"] == 22
          and f268["bounds_f268435456_classes"]["upper"] == 22
          and f268["bounds_f268435456_classes"]["lower"] == 7)
    check(checks, failures, "f268_contains_f4_f16_f128_f16384",
          28 % 2 == 0 and 28 % 4 == 0 and 28 % 7 == 0 and 28 % 14 == 0)

    # F268435456 rows rebuilt from literal g^28
    rows28 = []
    for rep in reps:
        c = cls_f2[rep]
        c28 = direct[28][c]
        cc = Counter(pc[c]["cycle_type_27"])
        nl_formula = sum(d * cc.get(d, 0) for d in (1, 2, 4, 7, 14, 28))
        nl_literal = lines_k[28][c]
        tr = trace_k[28][c]
        rows28.append({
            "rep": rep, "class_f2": c, "class_f268435456": c28,
            "t28": tr,
            "n_points_f268435456": BASE28 + Q28 * tr,
            "n_lines_f268435456": nl_literal,
            "_nl_formula": nl_formula,
        })
    stored28_rows = {int(r["rep"]): r for r in f268["rows"]}
    rows28_bad = []
    for r in rows28:
        exp = {k: v for k, v in r.items() if not k.startswith("_")}
        if stored28_rows.get(r["rep"]) != exp:
            rows28_bad.append({"rep": r["rep"], "rebuilt": exp,
                               "stored": stored28_rows.get(r["rep"])})
    check(checks, failures, "f268_all_36_rows_equal_literal_rebuild",
          len(stored28_rows) == 36 and not rows28_bad, rows28_bad[:4])
    check(checks, failures,
          "f268_line_formula_c1_2c2_4c4_7c7_14c14_28c28_equals_literal_fixed_lines",
          all(r["_nl_formula"] == r["n_lines_f268435456"] for r in rows28),
          [r["rep"] for r in rows28
           if r["_nl_formula"] != r["n_lines_f268435456"]])
    check(checks, failures,
          "f268_points_equal_q2_plus_1_plus_q_t28_all36",
          all(r["n_points_f268435456"] == BASE28 + Q28 * r["t28"]
              for r in rows28))
    check(checks, failures,
          "f268_points_histogram_equals_claim",
          dict(Counter(r["n_points_f268435456"] for r in rows28))
          == EXPECTED_POINT_HIST_28
          and int_hist(f268["point_count_histogram"])
          == EXPECTED_POINT_HIST_28,
          dict(Counter(r["n_points_f268435456"] for r in rows28)))
    check(checks, failures,
          "f268_lines_histogram_equals_claim",
          dict(Counter(r["n_lines_f268435456"] for r in rows28))
          == EXPECTED_LINE_HIST_28
          and int_hist(f268["line_count_histogram"])
          == EXPECTED_LINE_HIST_28,
          dict(Counter(r["n_lines_f268435456"] for r in rows28)))
    orbits28 = sorted(r["rep"] for r in rows28
                      if r["n_lines_f268435456"] == 27)
    check(checks, failures, "f268_27_line_orbits_equal_claim",
          orbits28 == EXPECTED_ORBITS_28
          and orbits28 == blocks28.get("C1")
          and f268["summary"]["orbits_with_27_f268435456_lines"] == orbits28,
          orbits28)
    t28_values = sorted({r["t28"] for r in rows28})
    check(checks, failures, "f268_t28_values_equal_claim",
          t28_values == EXPECTED_T28, t28_values)
    check(checks, failures, "f268_point_range_equals_claim",
          min(r["n_points_f268435456"] for r in rows28)
          == EXPECTED_MIN_POINTS_28
          and max(r["n_points_f268435456"] for r in rows28)
          == EXPECTED_MAX_POINTS_28
          and f268["summary"]["min_points"] == EXPECTED_MIN_POINTS_28
          and f268["summary"]["max_points"] == EXPECTED_MAX_POINTS_28)
    computed_summary28 = {
        "t28_values": t28_values,
        "min_points": EXPECTED_MIN_POINTS_28,
        "max_points": EXPECTED_MAX_POINTS_28,
        "n_orbits_with_27_f268435456_lines": len(orbits28),
        "orbits_with_27_f268435456_lines": orbits28,
        "lower_bound_f268435456_classes": len(blocks28),
        "upper_bound_f268435456_classes": len(computed_closure28),
    }
    check(checks, failures, "f268_summary_block_equals_literal_rebuild",
          f268["summary"] == computed_summary28, f268["summary"])
    check(checks, failures, "f268_bounds_block_equals_claim",
          f268["bounds_f268435456_classes"] == {
              "lower": 7, "upper": 22, "statement": EXPECTED_STMT_28},
          f268["bounds_f268435456_classes"])
    check(checks, failures, "f268_checks_block_all_true",
          f268["checks"] == {
              "all_36_rows": True,
              "seven_f268435456_frobenius_classes": True,
              "closure_22_components_inside_frobenius_classes": True},
          f268["checks"])
    check(checks, failures, "f268_header_fields",
          f268["q_from"] == 2 and f268["q_to"] == Q28
          and f268["n_f2_orbits"] == 36)
    check(checks, failures,
          "f268_closure_each_component_flag_and_description",
          f268["isomorphism_closure"][
              "each_component_inside_one_f268435456_frobenius_class"] is True
          and "F16" in f268["isomorphism_closure"]["closure_of"]
          and "F16384" in f268["isomorphism_closure"]["closure_of"])

    # ---------------------------------- stored small-field rows vs literal g^e
    f4_rows = {int(r["rep"]): r for r in f4geo["rows"]}
    f8_rows = {int(r["rep"]): r for r in f8geo["rows"]}
    f16_rows = {int(r["rep"]): r for r in f16geo["rows"]}
    f512_rows = {int(r["rep"]): r for r in f512["rows"]}
    q2_rows = {int(r["rep"]): r for r in q2geom["rows"]}
    check(checks, failures,
          "f2_geometry_rows_equal_literal_g_class_lines",
          all(q2_rows[r]["class"] == direct[1][cls_f2[r]]
              and q2_rows[r]["n_lines"] == lines_k[1][cls_f2[r]]
              for r in reps))
    check(checks, failures,
          "f4_rows_class_points_lines_equal_literal_g2",
          all(f4_rows[r]["square_class_f4"] == direct[2][cls_f2[r]]
              and f4_rows[r]["n_points_f4"]
              == 17 + 4 * trace_k[2][cls_f2[r]]
              and f4_rows[r]["n_lines_f4"] == lines_k[2][cls_f2[r]]
              for r in reps))
    check(checks, failures,
          "f8_rows_class_points_lines_equal_literal_g3",
          all(f8_rows[r]["class_f8"] == direct[3][cls_f2[r]]
              and f8_rows[r]["n_points_f8"]
              == 65 + 8 * trace_k[3][cls_f2[r]]
              and f8_rows[r]["n_lines_f8"] == lines_k[3][cls_f2[r]]
              for r in reps))
    check(checks, failures,
          "f16_rows_class_points_lines_equal_literal_g4",
          all(f16_rows[r]["class_f16"] == direct[4][cls_f2[r]]
              and f16_rows[r]["n_points_f16"]
              == 257 + 16 * trace_k[4][cls_f2[r]]
              and f16_rows[r]["n_lines_f16"] == lines_k[4][cls_f2[r]]
              for r in reps))
    check(checks, failures,
          "f512_rows_class_points_lines_equal_literal_g9",
          all(f512_rows[r]["class_f512"] == direct[9][cls_f2[r]]
              and f512_rows[r]["n_points_f512"]
              == 262145 + 512 * trace_k[9][cls_f2[r]]
              and f512_rows[r]["n_lines_f512"] == lines_k[9][cls_f2[r]]
              for r in reps))

    # ------------------------------------------------------ 28-row tower check
    literal_partitions = {}
    for q in QS:
        e = q.bit_length() - 1
        literal_partitions[q] = blocks_from_mapping(
            {rep: direct[e][cls_f2[rep]] for rep in reps})

    check(checks, failures,
          "tower_q_values_are_2_to_268435456_28_fields",
          tower["q_values"] == QS and len(tower["q_values"]) == 28)
    stored_rows = {int(r["q"]): r for r in tower["rows"]}
    check(checks, failures, "tower_28_rows_exactly",
          len(tower["rows"]) == 28 and sorted(stored_rows) == QS
          and len(stored_rows) == 28)

    tower_mismatch = []
    recomputed_rows = []
    bound_mismatch = []
    for q in QS:
        e = q.bit_length() - 1
        blocks = literal_partitions[q]
        tvals = sorted({pc[lab]["trace"] for lab in blocks})
        n27 = sum(1 for r in reps if direct[e][cls_f2[r]] == "C1")
        minp = q * q + 1 + q * min(tvals)
        maxp = q * q + 1 + q * max(tvals)
        sizes = hist_sizes(blocks.values())
        rec = {
            "q": q, "degree": e,
            "n_frobenius_classes": len(blocks),
            "n_27_line_orbits": n27,
            "t_values": tvals,
            "min_points": minp, "max_points": maxp,
            "partition_sizes": sizes,
        }
        recomputed_rows.append(rec)
        st = stored_rows.get(q, {})
        for key, val in rec.items():
            if st.get(key) != val:
                tower_mismatch.append({"q": q, "field": key,
                                       "stored": st.get(key), "literal": val})
        # bounds / exact counts
        if q in ISO_EXACT:
            lo = hi = ISO_EXACT[q]
            exact = True
        else:
            lo, hi = len(blocks), BOUNDS[q][1]
            exact = False
        exp_bounds = {
            "n_iso_classes_lower": lo,
            "n_iso_classes_upper": hi,
            "iso_classes_exact": exact,
            "invariants_complete": INVARIANTS.get(q),
            "aut": AUT.get(q),
        }
        for key, val in exp_bounds.items():
            if st.get(key) != val:
                bound_mismatch.append({"q": q, "field": key,
                                       "stored": st.get(key), "expected": val})
    check(checks, failures,
          "tower_all_28_rows_literal_counts_tvalues_ranges_partitions",
          not tower_mismatch, tower_mismatch[:12])
    check(checks, failures,
          "tower_all_28_rows_bounds_exact_invariants_aut",
          not bound_mismatch, bound_mismatch[:12])
    check(checks, failures,
          "tower_expected_nfrob_and_n27_sequences",
          [r["n_frobenius_classes"] for r in recomputed_rows]
          == EXPECTED_NFROB
          and [r["n_27_line_orbits"] for r in recomputed_rows]
          == EXPECTED_N27,
          ([r["n_frobenius_classes"] for r in recomputed_rows],
           [r["n_27_line_orbits"] for r in recomputed_rows]))
    check(checks, failures,
          "tower_new_rows_134217728_and_268435456_equal_hardcoded_claims",
          stored_rows.get(Q27) == EXPECTED_ROW_27
          and stored_rows.get(Q28) == EXPECTED_ROW_28,
          {"stored_27": stored_rows.get(Q27),
           "stored_28": stored_rows.get(Q28)})

    # tower row bounds agree with the per-field geometry bounds where present
    per_field_bound_bad = []
    for q in QS:
        if q < 128:
            continue
        name = "f%d_base_change_geometry.json" % q
        if name not in inputs:
            continue
        d = inputs[name]
        bkey = "bounds_f%d_classes" % q
        if bkey in d:
            st = stored_rows[q]
            if (st["n_iso_classes_lower"] != d[bkey]["lower"]
                    or st["n_iso_classes_upper"] != d[bkey]["upper"]):
                per_field_bound_bad.append({"q": q, "tower": [
                    st["n_iso_classes_lower"],
                    st["n_iso_classes_upper"]],
                    "field": [d[bkey]["lower"], d[bkey]["upper"]]})
    check(checks, failures,
          "tower_bounds_agree_with_per_field_geometry_bounds",
          not per_field_bound_bad, per_field_bound_bad[:8])
    check(checks, failures,
          "tower_lower_equals_frobenius_count_for_all_q_ge_128",
          all(stored_rows[q]["n_iso_classes_lower"]
              == len(literal_partitions[q]) for q in QS if q >= 128))

    # same partition groups recomputed from literal partitions
    sig = {}
    for q in QS:
        s = frozenset(frozenset(b) for b in literal_partitions[q].values())
        sig.setdefault(s, []).append(q)
    computed_groups = sorted(
        [sorted(v) for v in sig.values() if len(v) > 1], key=lambda g: g[0])
    check(checks, failures,
          "tower_same_partition_groups_equal_claim_and_literal_rebuild",
          computed_groups == EXPECTED_GROUPS
          and tower["same_partition_groups"] == EXPECTED_GROUPS,
          computed_groups)
    check(checks, failures,
          "tower_new_groups_16_with_268435456_and_512_with_134217728",
          [16, 268435456] in computed_groups
          and [512, 134217728] in computed_groups)
    pair_count = sum(1 for i in range(28) for j in range(i + 1, 28)
                     if literal_partitions[QS[i]] == literal_partitions[QS[j]])
    check(checks, failures,
          "tower_equal_partition_pair_count_matches_group_decomposition",
          pair_count == sum(len(g) * (len(g) - 1) // 2
                            for g in computed_groups),
          pair_count)

    # stored partitions for q>=8 (incl. new fields) equal literal partitions
    stored_partition_bad = []
    for q in QS:
        if q < 8:
            continue
        d = inputs["f%d_base_change_geometry.json" % q]
        c2r = d["f%d_frobenius_classes" % q]["class_to_reps"]
        if c2r != literal_partitions[q]:
            stored_partition_bad.append(q)
    f4_stored_blocks = {e["square_class"]: sorted(e["reps"])
                        for e in f4geo["partition_by_square_class"]}
    if f4_stored_blocks != literal_partitions[4]:
        stored_partition_bad.append(4)
    q2_stored_blocks = blocks_from_mapping(
        {int(r["rep"]): r["class"] for r in q2geom["rows"]})
    if q2_stored_blocks != literal_partitions[2]:
        stored_partition_bad.append(2)
    check(checks, failures,
          "all_28_stored_frobenius_partitions_equal_literal_g_power_partitions",
          not stored_partition_bad, stored_partition_bad)

    # ------------------------------------------------ small-q direct evaluation
    coeffs = {int(o["rep"]): list(o["rep_coefficients"])
              for o in iso["orbits"]}
    check(checks, failures,
          "f2_rep_coefficients_present_for_36_reps_len20",
          sorted(coeffs) == reps
          and all(len(coeffs[r]) == 20 for r in reps))
    small_q = {}
    direct_all_ok = True
    for q, e, fname, key in (
            (2, 1, "f2", "n_points"),
            (4, 2, "f4", "n_points_f4"),
            (8, 3, "f8", "n_points_f8")):
        t_direct = time.time()
        counts = direct_point_counts(q, reps, coeffs)
        rowmap = {"f2": q2_rows, "f4": f4_rows, "f8": f8_rows}[fname]
        bad = []
        for r in reps:
            c = cls_f2[r]
            tr = trace_k[e][c]
            expected = q * q + 1 + q * tr
            stored_points = rowmap[r][key]
            if (counts[r] != expected
                    or stored_points != counts[r]
                    or rowmap[r].get("n_lines" if fname == "f2"
                                     else "n_lines_f4" if fname == "f4"
                                     else "n_lines_f8")
                    != lines_k[e][c]):
                bad.append({"rep": r, "direct": counts[r],
                            "formula": expected, "stored": stored_points})
        all_ok = not bad
        direct_all_ok = direct_all_ok and all_ok
        small_q[str(q)] = {
            "q": q, "log2_q": e,
            "method": "direct evaluation at all projective points of F_q^4",
            "projective_points_enumerated": (q ** 4 - 1) // (q - 1),
            "direct_point_histogram": {
                str(k): v for k, v in sorted(Counter(counts.values()).items())},
            "all_36_equal_q2_plus_1_plus_q_t_and_stored_rows": all_ok,
            "bad": bad[:6],
            "seconds": round(time.time() - t_direct, 3),
        }
    check(checks, failures,
          "small_q_direct_enumeration_q2_q4_q8_equals_formula_and_stored_all36",
          direct_all_ok, {q: small_q[q]["bad"] for q in small_q
                          if small_q[q]["bad"]})

    timings["total_before_write"] = time.time() - t_start
    agreement = not failures

    # ------------------------------------------------ compact evidence blocks
    class_map27 = {}
    class_map28 = {}
    for c in labels:
        class_map27[c] = {
            "order": pc[c]["order"], "27_mod_order": rem27[c],
            "9_mod_order": rem9[c], "class_g27": direct[27][c],
            "class_g9": direct[9][c],
            "trace_g27": trace_k[27][c],
            "cycle_type_g27": list(ctype_k[27][c]),
            "fixed_lines_g27": lines_k[27][c],
        }
        class_map28[c] = {
            "order": pc[c]["order"], "28_mod_order": rem28[c],
            "4_mod_order": rem4[c], "class_g28": direct[28][c],
            "class_g4": direct[4][c],
            "class_g14": direct[14][c], "class_g2": direct[2][c],
            "trace_g28": trace_k[28][c],
            "cycle_type_g28": list(ctype_k[28][c]),
            "fixed_lines_g28": lines_k[28][c],
        }
    info = {
        "title": "Independent verification of Round 33: F134217728 and "
                 "F268435456 base changes of the 36 q=2 isomorphism classes",
        "verdict": ("AGREE: all %d checks passed" % len(checks)
                    if agreement else
                    "DISCREPANCY: %d of %d checks failed" % (len(failures),
                                                             len(checks))),
        "all_checks_passed": agreement,
        "n_checks": len(checks),
        "n_failed": len(failures),
        "failures": failures,
        "checks": checks,
        "w_e6_group": {
            "order": len(group),
            "distinct": len(set(group)),
            "elements_labeled_with_a_class": len(elem_label),
            "class_sizes": {c: ours_sizes[c] for c in labels},
            "class_sizes_equal_field_spectrum": ours_sizes == claimed_sizes,
            "order_cycle_type_trace_key_unique": not key_collisions,
        },
        "literal_powers": {
            "exponents_computed": POWERS,
            "method": "naive repeated right composition p^k=p^(k-1)*p for "
                      "every one of the 51840 W(E6) elements, k=1..28; "
                      "class/trace/cycle type read from permutation and "
                      "e6.TraceOracle",
            "alternative_product_checks": {
                k: {"tested": alt_total[k], "bad": alt_bad[k]}
                for k in sorted(alt_total)},
            "all_alternative_products_agree": alt_ok,
            "inverse_bad": inverse_bad,
            "unmatched_powers": unmatched_powers,
            "class_trace_cycle_type_constant_on_class_all_k_1_to_28": not bad_const,
            "stored_class_power_map_1_to_6_matches_literal": all(
                power[str(k)][c] == direct[k][c]
                for k in range(1, 7) for c in labels),
        },
        "f134217728": {
            "q": Q27, "degree": 27,
            "contains_f8_3_divides_27": 27 % 3 == 0,
            "contains_f512_9_divides_27": 27 % 9 == 0,
            "class_map": class_map27,
            "27_mod_order_set": sorted(set(rem27.values())),
            "class_g27_equals_class_g9_all25": all(
                direct[27][c] == direct[9][c] for c in labels),
            "class_g27_equals_formula_all25": all(
                direct[27][c] == formula27[c] for c in labels),
            "g27_equals_g_for_27_mod_order_7_classes": rem7_classes,
            "sizes": {c: len(blocks27[c]) for c in
                      sorted(blocks27, key=lambda x: int(x[1:]))},
            "class_to_reps": {c: blocks27[c] for c in
                              sorted(blocks27, key=lambda x: int(x[1:]))},
            "partition_equals_f512": blocks27 == blocks9 == stored512_blocks,
            "partition_sizes": hist_sizes(blocks27.values()),
            "point_count_histogram": {
                str(k): v for k, v in sorted(
                    Counter(r["n_points_f134217728"] for r in rows27).items())},
            "line_count_histogram": {
                str(k): v for k, v in sorted(
                    Counter(r["n_lines_f134217728"] for r in rows27).items())},
            "t27_values": t27_values,
            "orbits_with_27_lines": orbits27,
            "min_points": EXPECTED_MIN_POINTS_27,
            "max_points": EXPECTED_MAX_POINTS_27,
            "bounds": f134["bounds_f134217728_classes"],
            "f8_closure": {
                "n_f8_isomorphism_classes": len(f8_blocks),
                "each_f8_class_inside_one_f134_frobenius_class": not f8_bad,
                "f8_classes_per_f134_frobenius_class":
                    dict(sorted(f8_per_frob.items())),
                "upper_bound_30": len(f8_blocks),
            },
            "rows_equal_stored": not rows27_bad,
            "f134_rows": len(rows27),
        },
        "f268435456": {
            "q": Q28, "degree": 28,
            "contains_f4_f16_f128_f16384":
                [q for q, e in ((4, 2), (16, 4), (128, 7), (16384, 14))
                 if 28 % e == 0],
            "class_map": class_map28,
            "28_mod_order_set": sorted(set(rem28.values())),
            "class_g28_equals_class_g4_all25": all(
                direct[28][c] == direct[4][c] for c in labels),
            "class_g14_equals_class_g2_all25": all(
                direct[14][c] == direct[2][c] for c in labels),
            "sizes": {c: len(blocks28[c]) for c in
                      sorted(blocks28, key=lambda x: int(x[1:]))},
            "class_to_reps": {c: blocks28[c] for c in
                              sorted(blocks28, key=lambda x: int(x[1:]))},
            "partition_equals_f16": blocks28 == blocks4 == stored16_blocks,
            "partition_sizes": hist_sizes(blocks28.values()),
            "point_count_histogram": {
                str(k): v for k, v in sorted(
                    Counter(r["n_points_f268435456"] for r in rows28).items())},
            "line_count_histogram": {
                str(k): v for k, v in sorted(
                    Counter(r["n_lines_f268435456"] for r in rows28).items())},
            "t28_values": t28_values,
            "orbits_with_27_lines": orbits28,
            "min_points": EXPECTED_MIN_POINTS_28,
            "max_points": EXPECTED_MAX_POINTS_28,
            "bounds": f268["bounds_f268435456_classes"],
            "closure": {
                "f16_iso_classes": len(f16_blocks),
                "f16384_closure_components": len(f16384_blocks),
                "f16384_refines_f16": f16384_refines_f16 and f16_union_f16384,
                "components": computed_closure28,
                "component_sizes": hist_sizes(computed_closure28),
                "components_per_f268_frobenius_class": dict(
                    sorted(per_class_comps.items())),
                "each_component_inside_one_f268_frobenius_class": not comp_bad,
                "every_frobenius_class_union_of_components": all(
                    blocks28[c] == sorted(
                        x for b in computed_closure28
                        if direct[28][cls_f2[b[0]]] == c for x in b)
                    for c in blocks28),
                "upper_bound_22": len(computed_closure28),
            },
            "rows_equal_stored": not rows28_bad,
            "f268_rows": len(rows28),
        },
        "tower_summary": {
            "n_rows": len(tower["rows"]),
            "q_values": tower["q_values"],
            "literal_recomputed": recomputed_rows,
            "all_literal_fields_match": not tower_mismatch,
            "all_bounds_exact_invariants_aut_match": not bound_mismatch,
            "tower_mismatch": tower_mismatch[:12],
            "bound_mismatch": bound_mismatch[:12],
            "same_partition_groups": computed_groups,
            "same_partition_groups_equal_stored": (
                computed_groups == tower["same_partition_groups"]),
            "new_row_134217728": stored_rows.get(Q27),
            "new_row_268435456": stored_rows.get(Q28),
            "stored_partitions_equal_literal_for_all_q":
                not stored_partition_bad,
            "per_field_bounds_agree": not per_field_bound_bad,
        },
        "small_q": small_q,
        "scope_notes": [
            "F8/F16/F16384 isomorphism classes are taken from the stored "
            "prior-round JSONs; this script checks their coverage, refinement "
            "and containment relations but does not re-verify the individual "
            "isomorphism witnesses.",
            "Point counts at q=134217728 and q=268435456 are verified through "
            "q^2+1+q*t with literal W(E6) traces (and line counts through "
            "literal fixed lines of g^27/g^28); direct point enumeration is "
            "done only at q=2,4,8.",
            "The upper bound 30 for F134217728 comes from the 30 exact F8 "
            "isomorphism classes; no F512 isomorphism-class classification "
            "is available to tighten it. Equality of F134217728 and F512 "
            "Frobenius partitions does not itself imply equality of "
            "isomorphism-class counts.",
            "F128 is a subfield of F268435456 (7|28) but F128 "
            "isomorphism classes were not computed; the 22-component "
            "F16/F16384 closure gives the stated upper bound and is not "
            "claimed to be tight.",
            "In W(E6), for order-10 class C25: 27 mod 10=7 and class(g^7)=C25; "
            "for order-5 class C15: 27 mod 5=2 and class(g^27)=class(g^2), "
            "which coincides with class(g^9) (9 mod 5=4); both were checked "
            "literally. For C25, class(g^28)=class(g^4)=class(g^14)^2.",
        ],
        "files_sha256_before_run": {n: sha256_file(n) for n in INPUT_FILES},
        "timings_seconds": timings,
    }

    out_path = os.path.join(
        OUT, "verify_f134217728_f268435456_geometry.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(info, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks:", len(checks), "failed:", len(failures))
    print("verdict:", info["verdict"])
    if failures:
        for f in failures[:10]:
            print("FAILED:", f["check"], f["detail"][:500])
    print("F134217728 sizes:", info["f134217728"]["sizes"])
    print("F134217728 27 orbits:", info["f134217728"]["orbits_with_27_lines"])
    print("F268435456 sizes:", info["f268435456"]["sizes"])
    print("F268435456 27 orbits:", info["f268435456"]["orbits_with_27_lines"])
    print("tower groups:", info["tower_summary"]["same_partition_groups"])
    print("timings:", {k: round(v, 2) for k, v in timings.items()})
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
