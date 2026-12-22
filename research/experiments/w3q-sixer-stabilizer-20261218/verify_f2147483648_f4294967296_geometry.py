"""Independent verification of Round 35: K2984 (F_2147483648, F_4294967296)
and K2977 (extended 32-field tower summary).

Does not import f2147483648_f4294967296_census.py or tower_summary.py.

Method
------
1. Enumerate all 51840 elements of W(E6) as permutations of the 27 lines via
   the root-reflection generators of e6 (order 51840, distinct).  Label every
   element by its (order, 27-cycle type, trace) key; these 25 keys are unique
   and reproduce field_spectrum.json's 25 classes with the right sizes.
2. Compute literal p^k for every p in W(E6) and every k=1..32 by repeated
   composition.  Literal p^31, p^32 are also computed via independent addition
   chains.  Check that the class, trace and 27-cycle type of p^k depend only
   on the class of p.
3. Verify the K2984 claims for F_2147483648 = F_{2^31} and
   F_4294967296 = F_{2^32}: literal residues, class formulas, traces and
   cycle types, literal fixed-line counts, point counts q^2+1+q*t, class
   partitions, histograms, 27-line orbits, closure and bounds; in particular
   class(g^31) == class(g^7) == class(g) for all 25 classes and
   class(g^32) == class(g^16) == class(g^8) for all 25 classes, plus
   partition equality with the stored F128 and F256/F65536 partitions.
4. Rebuild all 32 tower_summary.json rows from literal g^e, check every row
   field, all 32 stored partitions, the bound sources, and the exact
   same_partition_groups list.
5. Small-q sanity: evaluate the 36 F2 cubic forms directly at all projective
   points of P^3(F2), P^3(F4), P^3(F8) and compare with q^2+1+q*t and the
   stored F4/F8 row point counts and tower row point ranges.

Writes only output/verify_f2147483648_f4294967296_geometry.json.
Run:  uv run --locked python -B verify_f2147483648_f4294967296_geometry.py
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

Q31 = 2147483648           # 2^31
Q32 = 4294967296           # 2^32
BASE31 = Q31 * Q31 + 1     # 4611686018427387905
BASE32 = Q32 * Q32 + 1     # 18446744073709551617

QS = [2 ** e for e in range(1, 33)]

# ---- Round-35 claimed constants (hard-coded so a changed JSON cannot move them)
EXPECTED_SIZES_31 = {
    "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4, "C14": 2,
    "C15": 2, "C16": 1, "C17": 1, "C18": 2, "C19": 1, "C20": 6, "C21": 1,
    "C22": 2, "C23": 2, "C24": 2, "C25": 2,
}
EXPECTED_POINT_HIST_31 = {
    4611686014132420609: 1, 4611686016279904257: 3,
    4611686018427387905: 8, 4611686020574871553: 11,
    4611686022722355201: 9, 4611686024869838849: 2,
    4611686027017322497: 1, 4611686029164806145: 1,
}
EXPECTED_LINE_HIST_31 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_T31 = [-2, -1, 0, 1, 2, 3, 4, 5]
EXPECTED_MIN_POINTS_31 = 4611686014132420609
EXPECTED_MAX_POINTS_31 = 4611686029164806145

EXPECTED_SIZES_32 = {
    "C1": 11, "C6": 9, "C9": 4, "C11": 6, "C14": 2, "C15": 4,
}
EXPECTED_POINT_HIST_32 = {
    18446744065119617025: 6, 18446744078004518913: 6,
    18446744082299486209: 4, 18446744090889420801: 9,
    18446744103774322689: 11,
}
EXPECTED_LINE_HIST_32 = {0: 12, 2: 4, 9: 9, 27: 11}
EXPECTED_T32 = [-2, 1, 2, 4, 7]
EXPECTED_ORBITS_32 = [
    66880, 66881, 66882, 66891, 66904, 67920, 67928, 68105, 68109, 70192,
    78091,
]
EXPECTED_COMPONENT_SIZES_32 = {1: 13, 2: 6, 3: 1, 4: 2}
EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912, 2147483648],
    [4, 16384, 4194304, 67108864],
    [8, 2097152],
    [16, 268435456],
    [32, 33554432],
    [256, 65536, 4294967296],
    [512, 134217728],
]
EXPECTED_NFROB_32ROWS = [
    18, 10, 12, 7, 17, 6, 18, 6, 11, 9, 18, 4, 18, 10, 10, 6, 18, 5, 18,
    6, 12, 10, 18, 3, 17, 10, 11, 7, 18, 5, 18, 6,
]
EXPECTED_N27_32ROWS = [
    0, 2, 2, 5, 2, 15, 0, 11, 4, 6, 0, 24, 0, 2, 4, 11, 0, 17, 0, 9, 2, 2,
    0, 30, 2, 2, 4, 5, 0, 19, 0, 11,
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

QS_GEO = [q for q in QS if q >= 8]
INPUT_FILES = list(dict.fromkeys([
    "tower_summary.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f4_base_change_geometry.json",
    "f4_isomorphism_classes.json",
    "f8_base_change_geometry.json",
    "f8_isomorphism_classes.json",
    "f16_isomorphism_classes_final.json",
    "f16_base_change_geometry.json",
    "f32_isomorphism_classes.json",
    "f64_base_change_geometry.json",
    "f128_base_change_geometry.json",
    "f256_base_change_geometry.json",
    "f65536_base_change_geometry.json",
] + ["f%d_base_change_geometry.json" % q for q in QS_GEO]))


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


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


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
    f31 = inputs["f2147483648_base_change_geometry.json"]
    f32 = inputs["f4294967296_base_change_geometry.json"]
    f128 = inputs["f128_base_change_geometry.json"]
    f256 = inputs["f256_base_change_geometry.json"]
    f65536 = inputs["f65536_base_change_geometry.json"]
    f4 = inputs["f4_base_change_geometry.json"]
    f4iso = inputs["f4_isomorphism_classes.json"]
    f8iso = inputs["f8_isomorphism_classes.json"]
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

    ct_match = {}
    for c in labels:
        ctp = tuple(sorted(pc[c]["cycle_type_27"], reverse=True))
        ct_match[c] = (perm_order(ctp) == pc[c]["order"])
    check(checks, failures, "field_spectrum_order_matches_cycle_type_all25",
          all(ct_match.values()), [c for c in labels if not ct_match[c]])
    check(checks, failures, "max_class_order_12_no_31_32_cycles",
          max(pc[c]["order"] for c in labels) == 12
          and all(pc[c]["order"] not in (31, 32) for c in labels)
          and all(pc[c]["cycle_type_27"].count(31) == 0
                  and pc[c]["cycle_type_27"].count(32) == 0 for c in labels),
          max(pc[c]["order"] for c in labels))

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

    # ------------------------- literal p^k for every p in W(E6), k=1..32
    t0 = time.time()
    POWERS = list(range(1, 33))
    TRACK = (7, 8, 16, 31, 32)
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
        hs = [None] * 33
        hs[1] = p
        cur = p
        for k in range(2, 33):
            cur = compose(cur, p)
            hs[k] = cur
        inv = [0] * 27
        for i, x in enumerate(p):
            inv[x] = i
        pinv = tuple(inv)
        if compose(p, pinv) != ident or compose(pinv, p) != ident:
            inverse_bad += 1

        # independent addition chains for the round-35 powers
        alt("g31_as_g16_g8_g4_g2_g1",
            compose(hs[16], compose(hs[8], compose(hs[4],
                                                  compose(hs[2], p)))) == hs[31])
        alt("g31_as_g30_g1", compose(hs[30], p) == hs[31])
        alt("g31_as_g15_sq_g1",
            compose(compose(hs[15], hs[15]), p) == hs[31])
        alt("g31_as_g29_g2", compose(hs[29], hs[2]) == hs[31])
        alt("g32_as_g16_sq", compose(hs[16], hs[16]) == hs[32])
        alt("g32_as_g8_fourth",
            compose(hs[8], compose(hs[8], compose(hs[8], hs[8]))) == hs[32])
        alt("g32_as_g31_g1", compose(hs[31], p) == hs[32])
        alt("g32_as_g30_g2", compose(hs[30], hs[2]) == hs[32])
        alt("g7_as_g4_g3", compose(hs[4], hs[3]) == hs[7])
        alt("g8_sq_g4", compose(hs[4], hs[4]) == hs[8])
        alt("g16_sq_g8", compose(hs[8], hs[8]) == hs[16])

        lab = elem_label[p]
        for k in POWERS:
            pow_cls[k][lab].add(elem_label[hs[k]])
        for k in TRACK:
            h = hs[k]
            pow_tr[k][lab].add(oracle.trace(h))
            pow_ct[k][lab].add(cycle_type(h))

    timings["literal_powers_1_to_32_all_51840"] = time.time() - t0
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
          "class_trace_cycle_type_constant_on_class_k_1_to_32_all25",
          not bad_const, bad_const)

    direct_all = {k: {c: next(iter(pow_cls[k][c])) for c in labels}
                  for k in POWERS}
    trace_lit = {k: {c: next(iter(pow_tr[k][c])) for c in labels}
                 for k in TRACK}
    ctype_lit = {k: {c: next(iter(pow_ct[k][c])) for c in labels}
                 for k in TRACK}

    # independent check of literal trace/cycle type on one representative of
    # each class for all e=1..32 (class constancy above makes this exhaustive)
    rep_trace = {e: {} for e in range(1, 33)}
    rep_ct = {e: {} for e in range(1, 33)}
    rep_map = {e: {} for e in range(1, 33)}
    rep_bad = []
    for c in labels:
        pr = group_by_label[c][0]
        hs = [None] * 33
        hs[1] = pr
        cur = pr
        for e in range(2, 33):
            cur = compose(cur, pr)
            hs[e] = cur
        for e in range(1, 33):
            rep_trace[e][c] = oracle.trace(hs[e])
            rep_ct[e][c] = cycle_type(hs[e])
            rep_map[e][c] = elem_label[hs[e]]
            if (rep_trace[e][c] != pc[direct_all[e][c]]["trace"]
                    or rep_ct[e][c] != tuple(sorted(
                        pc[direct_all[e][c]]["cycle_type_27"], reverse=True))):
                rep_bad.append([e, c])
    check(checks, failures, "representative_trace_cycle_type_matches_literal_map_all_e",
          not rep_bad, rep_bad[:20])
    check(checks, failures, "representative_class_map_equals_full_group_map_all_e",
          all(rep_map[e][c] == direct_all[e][c]
              for e in range(1, 33) for c in labels))

    # stored power maps 1..6 must equal literal p^k
    check(checks, failures,
          "stored_class_power_map_1_to_6_equals_literal_group_powers",
          all(power[str(k)][c] == direct_all[k][c]
              for k in range(1, 7) for c in labels))
    check(checks, failures, "power1_is_identity_on_all25",
          all(direct_all[1][c] == c for c in labels))
    check(checks, failures, "power2_is_literal_square_all25",
          all(direct_all[2][c] == power["2"][c] for c in labels))

    orders = {c: pc[c]["order"] for c in labels}

    # ============================================== literal g^31 / F2147483648
    rem31 = {c: 31 % orders[c] for c in labels}
    check(checks, failures, "31_mod_order_values_in_0_1_3_4_7_all25",
          sorted(set(rem31.values())) == [0, 1, 3, 4, 7],
          sorted(set(rem31.values())))
    check(checks, failures, "class_g7_equals_g_all25",
          all(direct_all[7][c] == c for c in labels),
          {c: direct_all[7][c] for c in labels if direct_all[7][c] != c})
    formula31 = {}
    for c in labels:
        k = rem31[c]
        if k == 0:
            formula31[c] = "C1"
        elif k == 7:
            formula31[c] = c           # claim: g^7 ~ g
        else:
            formula31[c] = power[str(k)][c]
    check(checks, failures, "literal_g31_equals_claimed_class_formula_all25",
          all(formula31[c] == direct_all[31][c] for c in labels),
          {c: [formula31[c], direct_all[31][c]] for c in labels
           if formula31[c] != direct_all[31][c]})
    check(checks, failures, "literal_class_g31_equals_class_g_all25",
          all(direct_all[31][c] == c for c in labels),
          {c: direct_all[31][c] for c in labels if direct_all[31][c] != c})
    check(checks, failures, "literal_class_g31_equals_class_g7_all25",
          all(direct_all[31][c] == direct_all[7][c] for c in labels))
    check(checks, failures, "g31_class_map_is_identity_all25",
          all(direct_all[31][c] == c for c in labels))

    trace31 = {c: trace_lit[31][c] for c in labels}
    ct31 = {c: ctype_lit[31][c] for c in labels}
    trace31_match = {c: trace31[c] == pc[direct_all[31][c]]["trace"]
                     for c in labels}
    ct31_match = {c: ct31[c] == tuple(sorted(
        pc[direct_all[31][c]]["cycle_type_27"], reverse=True))
        for c in labels}
    check(checks, failures, "literal_g31_trace_equals_target_class_trace_all25",
          all(trace31_match.values()),
          [c for c in labels if not trace31_match[c]])
    check(checks, failures,
          "literal_g31_cycle_type_equals_target_class_cycle_type_all25",
          all(ct31_match.values()), [c for c in labels if not ct31_match[c]])

    lines31_lit = {c: ct31[c].count(1) for c in labels}
    lines31_formula = {}
    for c in labels:
        cc = Counter(pc[c]["cycle_type_27"])
        lines31_formula[c] = sum(d * cc.get(d, 0) for d in (1, 31))
    check(checks, failures, "literal_g31_fixed_lines_equals_weight_formula_all25",
          lines31_lit == lines31_formula,
          {c: [lines31_lit[c], lines31_formula[c]] for c in labels
           if lines31_lit[c] != lines31_formula[c]})
    check(checks, failures, "no_31_cycles_in_W_E6_so_c1_equals_c1_plus_31c31",
          all(pc[c]["cycle_type_27"].count(31) == 0 for c in labels))

    rows31 = f31["rows"]
    check(checks, failures, "f31_all_36_rows",
          len(rows31) == 36 and [r["rep"] for r in rows31] == reps,
          len(rows31))
    row31_bad = []
    row31_keys = {"rep", "class_f2", "class_f2147483648", "t31",
                  "n_points_f2147483648", "n_lines_f2147483648"}
    for r in rows31:
        rep = r["rep"]
        c2 = cls_f2[rep]
        c31 = direct_all[31][c2]
        exp = {
            "rep": rep, "class_f2": c2, "class_f2147483648": c31,
            "t31": trace31[c2],
            "n_points_f2147483648": BASE31 + Q31 * trace31[c2],
            "n_lines_f2147483648": lines31_lit[c2],
        }
        if set(r) != row31_keys or any(r[k] != v for k, v in exp.items()):
            row31_bad.append({"rep": rep, "got": r, "expected": exp})
    check(checks, failures, "f31_rows_equal_literal_g31_geometry_all36",
          not row31_bad, row31_bad[:8])

    by31 = defaultdict(list)
    for rep in reps:
        by31[direct_all[31][cls_f2[rep]]].append(rep)
    part31 = norm_blocks(by31.values())
    by_f2 = defaultdict(list)
    for rep in reps:
        by_f2[cls_f2[rep]].append(rep)
    part_f2 = norm_blocks(by_f2.values())
    by7 = defaultdict(list)
    for rep in reps:
        by7[direct_all[7][cls_f2[rep]]].append(rep)
    part7 = norm_blocks(by7.values())
    part128_stored = norm_blocks(
        f128["f128_frobenius_classes"]["class_to_reps"].values())
    c31_blocks = {k: sorted(int(x) for x in v)
                  for k, v in
                  f31["f2147483648_frobenius_classes"]["class_to_reps"].items()}
    lit31_blocks = {k: sorted(v) for k, v in by31.items()}

    check(checks, failures, "f31_class_to_reps_equals_literal_g31_grouping",
          c31_blocks == lit31_blocks)
    check(checks, failures, "f31_partition_equals_literal_g7_partition",
          part31 == part7, [part31, part7])
    check(checks, failures, "f31_partition_equals_stored_f128_partition",
          part31 == part128_stored,
          {"part31": part31, "f128": part128_stored})
    check(checks, failures, "stored_f128_partition_equals_literal_g7_partition",
          part128_stored == part7)
    check(checks, failures, "f31_partition_equals_f2_class_partition",
          part31 == part_f2)
    check(checks, failures, "f31_partition_equals_f128_claim_field_true",
          f31.get("partition_equals_f128") is True)

    sizes31 = {k: len(v) for k, v in lit31_blocks.items()}
    check(checks, failures, "f31_n_classes_18",
          f31["f2147483648_frobenius_classes"]["n"] == 18
          and len(by31) == 18)
    check(checks, failures, "f31_class_sizes_equal_claim_and_f128_sizes",
          sizes31 == EXPECTED_SIZES_31
          and f31["f2147483648_frobenius_classes"]["sizes"]
          == EXPECTED_SIZES_31
          and f31["f2147483648_frobenius_classes"]["sizes"]
          == f128["f128_frobenius_classes"]["sizes"],
          {"literal": sizes31,
           "stored": f31["f2147483648_frobenius_classes"]["sizes"]})

    point_hist31 = dict(sorted(Counter(
        BASE31 + Q31 * trace31[cls_f2[rep]] for rep in reps).items()))
    line_hist31 = dict(sorted(Counter(
        lines31_lit[cls_f2[rep]] for rep in reps).items()))
    check(checks, failures, "f31_point_histogram_equals_claim_and_literal",
          point_hist31 == EXPECTED_POINT_HIST_31
          and int_hist(f31["point_count_histogram"]) == EXPECTED_POINT_HIST_31,
          {"literal": point_hist31, "stored": f31["point_count_histogram"]})
    check(checks, failures, "f31_line_histogram_equals_claim_and_literal",
          line_hist31 == EXPECTED_LINE_HIST_31
          and int_hist(f31["line_count_histogram"]) == EXPECTED_LINE_HIST_31,
          {"literal": line_hist31, "stored": f31["line_count_histogram"]})

    t31_vals = sorted(set(trace31[cls_f2[rep]] for rep in reps))
    check(checks, failures, "f31_t31_values_claim",
          t31_vals == EXPECTED_T31 == f31["summary"]["t31_values"],
          t31_vals)
    check(checks, failures, "f31_min_max_points_claim_and_literal",
          f31["summary"]["min_points"] == EXPECTED_MIN_POINTS_31
          == BASE31 + Q31 * min(t31_vals)
          and f31["summary"]["max_points"] == EXPECTED_MAX_POINTS_31
          == BASE31 + Q31 * max(t31_vals))
    n27_31 = sum(1 for rep in reps
                 if direct_all[31][cls_f2[rep]] == "C1")
    check(checks, failures, "f31_no_27_line_orbits",
          n27_31 == 0
          and f31["summary"]["n_orbits_with_27_f2147483648_lines"] == 0
          and f31["summary"]["orbits_with_27_f2147483648_lines"] == []
          and all(r["n_lines_f2147483648"] != 27 for r in rows31))
    check(checks, failures, "f31_bounds_18_36_and_claim_fields",
          f31["bounds_f2147483648_classes"]["lower"] == 18
          and f31["bounds_f2147483648_classes"]["upper"] == 36
          and f31["bounds_f2147483648_classes"]["statement"].startswith(
              "18 <= N_F2147483648 <= 36")
          and f31["summary"]["lower_bound_f2147483648_classes"] == 18
          and f31["summary"]["upper_bound_f2147483648_classes"] == 36)
    check(checks, failures, "f31_all_checks_fields_true",
          all(f31["checks"].values())
          and f31["checks"]["eighteen_f2147483648_frobenius_classes"])
    check(checks, failures, "f31_q_from_2_q_to_2147483648_rows36",
          f31["q_from"] == 2 and f31["q_to"] == Q31
          and f31["n_f2_orbits"] == 36)

    # 31 is prime and only F2 among the proper subfields (e<31) is a subfield
    sub_degrees31 = [e for e in range(1, 31) if 31 % e == 0]
    check(checks, failures, "f31_31_is_prime_only_F2_subfield",
          is_prime(31) and sub_degrees31 == [1], sub_degrees31)
    check(checks, failures, "f31_upper_bound_36_from_F2_exact_count",
          ISO_EXACT[2] == 36 and f31["summary"]["upper_bound_f2147483648_classes"]
          == 36)

    # ============================================= literal g^32 / F4294967296
    rem32 = {c: 32 % orders[c] for c in labels}
    check(checks, failures, "32_mod_order_values_in_0_2_5_8_all25",
          sorted(set(rem32.values())) == [0, 2, 5, 8],
          sorted(set(rem32.values())))
    cls16_formula = {c: power["2"][power["2"][power["4"][c]]] for c in labels}
    cls32_formula = {c: power["2"][cls16_formula[c]] for c in labels}
    check(checks, failures,
          "class_g16_equals_power2_power2_power4_all25",
          all(cls16_formula[c] == direct_all[16][c] for c in labels),
          {c: [cls16_formula[c], direct_all[16][c]] for c in labels
           if cls16_formula[c] != direct_all[16][c]})
    check(checks, failures, "literal_g32_equals_claimed_class_formula_all25",
          all(cls32_formula[c] == direct_all[32][c] for c in labels),
          {c: [cls32_formula[c], direct_all[32][c]] for c in labels
           if cls32_formula[c] != direct_all[32][c]})
    check(checks, failures, "class_g32_equals_class_g16_all25",
          all(direct_all[32][c] == direct_all[16][c] for c in labels))
    check(checks, failures, "class_g32_equals_class_g8_all25",
          all(direct_all[32][c] == direct_all[8][c] for c in labels))

    trace32 = {c: trace_lit[32][c] for c in labels}
    ct32 = {c: ctype_lit[32][c] for c in labels}
    trace32_match = {c: trace32[c] == pc[direct_all[32][c]]["trace"]
                     for c in labels}
    ct32_match = {c: ct32[c] == tuple(sorted(
        pc[direct_all[32][c]]["cycle_type_27"], reverse=True))
        for c in labels}
    check(checks, failures, "literal_g32_trace_equals_target_class_trace_all25",
          all(trace32_match.values()),
          [c for c in labels if not trace32_match[c]])
    check(checks, failures,
          "literal_g32_cycle_type_equals_target_class_cycle_type_all25",
          all(ct32_match.values()), [c for c in labels if not ct32_match[c]])

    divisors32 = (1, 2, 4, 8, 16, 32)
    lines32_lit = {c: ct32[c].count(1) for c in labels}
    lines32_formula = {}
    for c in labels:
        cc = Counter(pc[c]["cycle_type_27"])
        lines32_formula[c] = sum(d * cc.get(d, 0) for d in divisors32)
    check(checks, failures,
          "literal_g32_fixed_lines_equals_sum_d_cd_all25",
          lines32_lit == lines32_formula,
          {c: [lines32_lit[c], lines32_formula[c]] for c in labels
           if lines32_lit[c] != lines32_formula[c]})
    check(checks, failures,
          "literal_g32_fixed_lines_equals_target_cycle_type_1_cycles",
          all(lines32_lit[c] == sum(d * Counter(ct32[c]).get(d, 0)
                                   for d in divisors32) for c in labels))

    # F4294967296 contains F4, F16, F256, F65536 (degrees 2,4,8,16 | 32)
    sub_degrees32 = [e for e in range(1, 33) if 32 % e == 0]
    check(checks, failures, "f32_contains_F2_F4_F16_F256_F65536",
          all(32 % e == 0 for e in (1, 2, 4, 8, 16))
          and sub_degrees32 == [1, 2, 4, 8, 16, 32],
          sub_degrees32)

    rows32 = f32["rows"]
    check(checks, failures, "f32_all_36_rows",
          len(rows32) == 36 and [r["rep"] for r in rows32] == reps,
          len(rows32))
    row32_bad = []
    row32_keys = {"rep", "class_f2", "class_f4294967296", "t32",
                  "n_points_f4294967296", "n_lines_f4294967296"}
    for r in rows32:
        rep = r["rep"]
        c2 = cls_f2[rep]
        c32 = direct_all[32][c2]
        exp = {
            "rep": rep, "class_f2": c2, "class_f4294967296": c32,
            "t32": trace32[c2],
            "n_points_f4294967296": BASE32 + Q32 * trace32[c2],
            "n_lines_f4294967296": lines32_lit[c2],
        }
        if set(r) != row32_keys or any(r[k] != v for k, v in exp.items()):
            row32_bad.append({"rep": rep, "got": r, "expected": exp})
    check(checks, failures, "f32_rows_equal_literal_g32_geometry_all36",
          not row32_bad, row32_bad[:8])

    by32 = defaultdict(list)
    for rep in reps:
        by32[direct_all[32][cls_f2[rep]]].append(rep)
    part32 = norm_blocks(by32.values())
    by8 = defaultdict(list)
    for rep in reps:
        by8[direct_all[8][cls_f2[rep]]].append(rep)
    part8 = norm_blocks(by8.values())
    by16 = defaultdict(list)
    for rep in reps:
        by16[direct_all[16][cls_f2[rep]]].append(rep)
    part16 = norm_blocks(by16.values())
    part256_stored = norm_blocks(
        f256["f256_frobenius_classes"]["class_to_reps"].values())
    part65536_stored = norm_blocks(
        f65536["f65536_frobenius_classes"]["class_to_reps"].values())
    c32_blocks = {k: sorted(int(x) for x in v)
                  for k, v in
                  f32["f4294967296_frobenius_classes"]["class_to_reps"].items()}
    lit32_blocks = {k: sorted(v) for k, v in by32.items()}

    check(checks, failures, "f32_class_to_reps_equals_literal_g32_grouping",
          c32_blocks == lit32_blocks)
    check(checks, failures, "stored_f256_partition_equals_literal_g8_partition",
          part256_stored == part8)
    check(checks, failures,
          "stored_f65536_partition_equals_literal_g16_partition",
          part65536_stored == part16)
    check(checks, failures, "f32_partition_equals_literal_g8_and_g16_partitions",
          part32 == part8 == part16)
    check(checks, failures, "f32_partition_equals_stored_f256_partition",
          part32 == part256_stored,
          {"part32": part32, "f256": part256_stored})
    check(checks, failures,
          "f32_partition_equals_stored_f65536_partition",
          part32 == part65536_stored)
    check(checks, failures, "f32_partition_equals_f256_claim_field_true",
          f32.get("partition_equals_f256") is True)

    sizes32 = {k: len(v) for k, v in lit32_blocks.items()}
    check(checks, failures, "f32_n_classes_6",
          f32["f4294967296_frobenius_classes"]["n"] == 6
          and len(by32) == 6)
    check(checks, failures, "f32_class_sizes_equal_claim_and_f256_sizes",
          sizes32 == EXPECTED_SIZES_32
          and f32["f4294967296_frobenius_classes"]["sizes"]
          == EXPECTED_SIZES_32
          and f32["f4294967296_frobenius_classes"]["sizes"]
          == f256["f256_frobenius_classes"]["sizes"],
          {"literal": sizes32,
           "stored": f32["f4294967296_frobenius_classes"]["sizes"]})

    point_hist32 = dict(sorted(Counter(
        BASE32 + Q32 * trace32[cls_f2[rep]] for rep in reps).items()))
    line_hist32 = dict(sorted(Counter(
        lines32_lit[cls_f2[rep]] for rep in reps).items()))
    check(checks, failures, "f32_point_histogram_equals_claim_and_literal",
          point_hist32 == EXPECTED_POINT_HIST_32
          and int_hist(f32["point_count_histogram"]) == EXPECTED_POINT_HIST_32,
          {"literal": point_hist32, "stored": f32["point_count_histogram"]})
    check(checks, failures, "f32_line_histogram_equals_claim_and_literal",
          line_hist32 == EXPECTED_LINE_HIST_32
          and int_hist(f32["line_count_histogram"]) == EXPECTED_LINE_HIST_32,
          {"literal": line_hist32, "stored": f32["line_count_histogram"]})

    t32_vals = sorted(set(trace32[cls_f2[rep]] for rep in reps))
    check(checks, failures, "f32_t32_values_claim",
          t32_vals == EXPECTED_T32 == f32["summary"]["t32_values"], t32_vals)
    check(checks, failures, "f32_min_max_points_claim_and_literal",
          f32["summary"]["min_points"] == BASE32 + Q32 * min(t32_vals)
          and f32["summary"]["max_points"] == BASE32 + Q32 * max(t32_vals))

    orbits32_lit = sorted(rep for rep in reps
                          if direct_all[32][cls_f2[rep]] == "C1")
    check(checks, failures, "f32_27_line_orbits_11_claimed_list",
          orbits32_lit == EXPECTED_ORBITS_32
          and f32["summary"]["orbits_with_27_f4294967296_lines"]
          == EXPECTED_ORBITS_32
          and f32["summary"]["n_orbits_with_27_f4294967296_lines"] == 11
          and sum(1 for r in rows32 if r["n_lines_f4294967296"] == 27) == 11,
          {"literal": orbits32_lit,
           "stored": f32["summary"]["orbits_with_27_f4294967296_lines"]})

    # ---- closure: rebuild F16 isomorphism relation, check 22 components
    f16_groups = [c["members"] if isinstance(c, dict) else c
                  for c in f16iso["isomorphism_classes"]]
    f16_groups_norm = norm_blocks(f16_groups)
    stored32_comp = norm_blocks(f32["isomorphism_closure"]["components"])
    rebuilt32 = closure_components(f16_groups, reps)
    flat16 = sorted(x for g in f16_groups for x in g)
    check(checks, failures, "f16_isomorphism_classes_22_cover_all_36_reps",
          len(f16_groups) == 22
          and f16iso["n_f16_isomorphism_classes"] == 22
          and flat16 == reps,
          {"n": len(f16_groups), "flat_eq_reps": flat16 == reps})
    check(checks, failures,
          "f32_closure_rebuilt_from_f16_isomorphisms_equals_stored",
          rebuilt32 == f16_groups_norm == stored32_comp
          and len(stored32_comp) == 22
          and f32["isomorphism_closure"]["n_components"] == 22,
          {"rebuilt": rebuilt32, "stored": stored32_comp})
    comp_sizes32 = dict(sorted(Counter(len(c) for c in stored32_comp).items()))
    check(checks, failures, "f32_closure_component_sizes_claim",
          comp_sizes32 == EXPECTED_COMPONENT_SIZES_32, comp_sizes32)
    check(checks, failures,
          "f32_each_closure_component_inside_one_literal_g32_class",
          all(len({direct_all[32][cls_f2[r]] for r in comp}) == 1
              for comp in stored32_comp))
    check(checks, failures,
          "f32_each_g32_class_is_a_union_of_closure_components",
          all(sorted(x for comp in stored32_comp
                     if set(comp) <= set(block) for x in comp) == block
              for block in lit32_blocks.values()))
    check(checks, failures, "f32_closure_uses_valid_subfield_F16",
          32 % 4 == 0 and len(stored32_comp) == 22
          and ISO_EXACT[16] == 22)

    check(checks, failures, "f32_bounds_6_22_and_claim_fields",
          f32["bounds_f4294967296_classes"]["lower"] == 6
          and f32["bounds_f4294967296_classes"]["upper"] == 22
          and f32["bounds_f4294967296_classes"]["statement"].startswith(
              "6 <= N_F4294967296 <= 22")
          and f32["summary"]["lower_bound_f4294967296_classes"] == 6
          and f32["summary"]["upper_bound_f4294967296_classes"] == 22)
    check(checks, failures, "f32_all_checks_fields_true",
          all(f32["checks"].values()))
    check(checks, failures, "f32_q_from_2_q_to_4294967296_rows36",
          f32["q_from"] == 2 and f32["q_to"] == Q32
          and f32["n_f2_orbits"] == 36)

    # ================================================ 32-row tower summary
    check(checks, failures, "tower_32_rows_and_q_values",
          len(tower["rows"]) == 32
          and tower["q_values"] == QS
          and [r["q"] for r in tower["rows"]] == QS)

    closure_counts = {}
    for q in QS:
        if q >= 128:
            d = inputs["f%d_base_change_geometry.json" % q]
            ic = d.get("isomorphism_closure")
            if ic is not None:
                closure_counts[q] = ic["n_components"]

    def derived_upper(q):
        e = q.bit_length() - 1
        if e in (1, 2, 3, 4, 5, 6):
            return ISO_EXACT[q]
        if e in (7, 11, 13, 17, 19, 23, 29, 31):  # prime exponent: only F2
            return 36
        if q == 256:      # F16 subset F256; F16 has exactly 22 iso classes
            return 22
        if q in (512, 134217728):  # F8 subset; F8 has 30 iso classes
            return 30
        if q == 67108864:  # F4 subset; F4 has 25 iso classes
            return 25
        if q == 4294967296:  # F16 subset F4294967296; F16 closure 22
            return 22
        return closure_counts[q]

    check(checks, failures, "f16_isom_classes_22_f8_classes_30_f4_classes_25",
          f16iso["n_f16_isomorphism_classes"] == 22
          and f8iso["n_f8_isomorphism_classes"] == 30
          and f4iso["n_f4_isomorphism_classes"] == 25)

    tower_bad = []
    partition_sigs = {}
    tower_details = []
    for i, q in enumerate(QS):
        e = i + 1
        row = tower["rows"][i]
        mapping = {rep: direct_all[e][cls_f2[rep]] for rep in reps}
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
        if q >= 8:
            g = inputs["f%d_base_change_geometry.json" % q]
            key = "f%d_frobenius_classes" % q
            stored = norm_blocks(g[key]["class_to_reps"].values())
        elif q == 4:
            stored = norm_blocks(
                e["reps"] for e in f4["partition_by_square_class"])
        else:
            stored = part_f2
        if stored != blocks:
            tower_bad.append({"q": q, "partition_mismatch": {
                "stored": stored, "literal": blocks}})
        if q >= 128:
            g = inputs["f%d_base_change_geometry.json" % q]
            b = g.get("bounds_f%d_classes" % q)
            if b is not None and b.get("lower") is not None:
                lo_d, hi_d = b["lower"], b.get("upper")
            else:
                s = g.get("summary", {})
                lo_d = s.get("lower_bound_f%d_classes" % q)
                hi_d = s.get("upper_bound_f%d_classes" % q)
                if hi_d is None:
                    hi_d = derived_upper(q)  # f128: only trivial 36 upper
            if (lo_d, hi_d) != (lo, hi):
                tower_bad.append({"q": q, "declared_bounds": [lo_d, hi_d],
                                  "expected_bounds": [lo, hi]})
        tower_details.append({
            "q": q, "n_frobenius_classes": nf, "n_27_line_orbits": n27,
            "t_values": tvals, "min_points": pmin, "max_points": pmax,
            "partition_sizes": sizes, "n_iso_classes": [lo, hi]})
    check(checks, failures, "tower_all_32_rows_rebuilt_from_literal_g_e",
          not tower_bad, tower_bad[:10])
    check(checks, failures, "tower_nfrob_and_n27_hardcoded_claims",
          [r["n_frobenius_classes"] for r in tower["rows"]]
          == EXPECTED_NFROB_32ROWS
          and [r["n_27_line_orbits"] for r in tower["rows"]]
          == EXPECTED_N27_32ROWS)
    check(checks, failures, "tower_exact_counts_q_le_64",
          all(tower["rows"][i]["iso_classes_exact"] for i in range(6))
          and all(not tower["rows"][i]["iso_classes_exact"]
                  for i in range(6, 32)))

    # explicit new-row claims q=2^31 and q=2^32
    r31 = tower["rows"][30]
    r32 = tower["rows"][31]
    check(checks, failures, "tower_q2147483648_row_claims",
          r31["q"] == Q31 and r31["degree"] == 31
          and r31["n_frobenius_classes"] == 18
          and r31["n_27_line_orbits"] == 0
          and r31["t_values"] == EXPECTED_T31
          and r31["min_points"] == EXPECTED_MIN_POINTS_31
          and r31["max_points"] == EXPECTED_MAX_POINTS_31
          and r31["n_iso_classes_lower"] == 18
          and r31["n_iso_classes_upper"] == 36
          and not r31["iso_classes_exact"],
          r31)
    check(checks, failures, "tower_q4294967296_row_claims",
          r32["q"] == Q32 and r32["degree"] == 32
          and r32["n_frobenius_classes"] == 6
          and r32["n_27_line_orbits"] == 11
          and r32["t_values"] == EXPECTED_T32
          and r32["min_points"] == 18446744065119617025
          and r32["max_points"] == 18446744103774322689
          and r32["n_iso_classes_lower"] == 6
          and r32["n_iso_classes_upper"] == 22
          and not r32["iso_classes_exact"],
          r32)

    sig = {}
    for q in QS:
        sig.setdefault(partition_sigs[q], []).append(q)
    groups_lit = sorted([sorted(v) for v in sig.values() if len(v) > 1])
    check(checks, failures, "tower_same_partition_groups_claim_and_literal",
          groups_lit == EXPECTED_GROUPS
          and tower["same_partition_groups"] == EXPECTED_GROUPS,
          {"literal": groups_lit,
           "stored": tower["same_partition_groups"]})
    check(checks, failures, "tower_groups_new_fields_in_claimed_groups",
          Q31 in EXPECTED_GROUPS[0]
          and Q32 in EXPECTED_GROUPS[5]
          and sorted(EXPECTED_GROUPS[0]) == EXPECTED_GROUPS[0]
          and 256 in EXPECTED_GROUPS[5] and 65536 in EXPECTED_GROUPS[5])

    # spot-check: q=4 partition block labels = literal class(g^2)
    sq_bad = []
    for e in f4["partition_by_square_class"]:
        for rep in e["reps"]:
            if direct_all[2][cls_f2[rep]] != e["square_class"]:
                sq_bad.append([rep, e["square_class"],
                               direct_all[2][cls_f2[rep]]])
    check(checks, failures, "f4_square_class_labels_equal_literal_g2_all36",
          not sq_bad, sq_bad[:8])
    check(checks, failures, "f128_class_map_equals_literal_g7_realized18",
          all(v[0] == direct_all[7][k]
              for k, v in f128["class_f2_to_class_f128"].items())
          and set(f128["class_f2_to_class_f128"])
          == {cls_f2[r] for r in reps})

    # ===================================================== small-q sanity
    coeffs = {o["rep"]: o["rep_coefficients"] for o in iso["orbits"]}
    check(checks, failures, "all_36_reps_have_20_coefficients",
          all(len(coeffs[r]) == 20 for r in reps))
    smallq = {}
    row4 = {r["rep"]: r for r in f4["rows"]}
    row8 = {r["rep"]: r for r in f8geo["rows"]}
    direct_ok = {}
    tower_ranges_ok = {}
    for e in (1, 2, 3):
        q = 2 ** e
        counts = direct_point_counts(q, reps, coeffs)
        smallq["q=%d" % q] = {"total": sum(counts.values()),
                              "min": min(counts.values()),
                              "max": max(counts.values())}
        ok = True
        for rep in reps:
            c = cls_f2[rep]
            t = pc[direct_all[e][c]]["trace"]
            if counts[rep] != q * q + 1 + q * t:
                ok = False
            if q == 4 and counts[rep] != row4[rep]["n_points_f4"]:
                ok = False
            if q == 8 and counts[rep] != row8[rep]["n_points_f8"]:
                ok = False
        direct_ok[e] = ok
        tr = tower["rows"][e - 1]
        tower_ranges_ok[e] = (min(counts.values()) == tr["min_points"]
                              and max(counts.values()) == tr["max_points"])
    check(checks, failures,
          "small_q_direct_point_counts_F2_F4_F8_equal_formula_and_stored_rows",
          all(direct_ok.values()), direct_ok)
    check(checks, failures, "small_q_tower_min_max_points_equal_direct",
          all(tower_ranges_ok.values()), tower_ranges_ok)

    # =================================================== suspicious/edge checks
    # F2147483648: the F128 partition is literally the F2 class partition.
    check(checks, failures, "f128_partition_equals_f2_class_partition",
          part7 == part_f2)
    # F4294967296: the F256/F65536 partition is literally the g^8/g^16
    # partition, which is also class(g^32).
    check(checks, failures, "f256_f65536_partitions_equal_f32_literal",
          part256_stored == part65536_stored == part32)
    # t values bounded by (7, -2): trace on rank-7 lattice
    check(checks, failures, "all_literal_class_traces_within_minus2_7",
          all(-2 <= pc[c]["trace"] <= 7 for c in labels))
    # point counts positive
    check(checks, failures, "all_point_counts_positive",
          all(r["n_points_f2147483648"] > 0 for r in rows31)
          and all(r["n_points_f4294967296"] > 0 for r in rows32))
    # line counts <= 27
    check(checks, failures, "all_line_counts_between_0_and_27",
          all(0 <= r["n_lines_f2147483648"] <= 27 for r in rows31)
          and all(0 <= r["n_lines_f4294967296"] <= 27 for r in rows32))

    timings["total"] = time.time() - t_start

    out = {
        "purpose": "Independent verification of Round 35: K2984 "
                   "(F_2147483648 and F_4294967296 base changes) and "
                   "K2977 (extended 32-field tower summary).",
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
                              "p and all k=1..32; g^7,g^8,g^16,g^31,g^32 "
                              "also checked by independent addition chains",
            "geometry": "Frob over F_{2^e} is literal g^e; point count "
                        "q^2+1+q*trace(g^e); F_q-lines = fixed lines of g^e",
            "closure": "F16 isomorphism relation from "
                       "f16_isomorphism_classes_final.json rebuilt as 22 "
                       "components; valid because F16 subset F4294967296",
            "small_q": "direct evaluation of all 36 F2 cubic forms on "
                       "P^3(F2), P^3(F4), P^3(F8)",
            "independence": "did not import the census or tower_summary "
                            "scripts; expected Round-35 constants hard-coded",
        },
        "weyl_group": {
            "order": len(group),
            "class_sizes": {c: ours_sizes[c] for c in labels},
            "max_order": max(orders.values()),
        },
        "literal_powers": {
            "31_mod_order": rem31,
            "32_mod_order": rem32,
            "g7_class_map": {c: direct_all[7][c] for c in labels},
            "g8_class_map": {c: direct_all[8][c] for c in labels},
            "g16_class_map": {c: direct_all[16][c] for c in labels},
            "g31_class_map": {c: direct_all[31][c] for c in labels},
            "g32_class_map": {c: direct_all[32][c] for c in labels},
            "g31_trace": trace31,
            "g32_trace": trace32,
            "g31_cycle_type": {c: list(ct31[c]) for c in labels},
            "g32_cycle_type": {c: list(ct32[c]) for c in labels},
            "g31_fixed_lines": lines31_lit,
            "g32_fixed_lines": lines32_lit,
            "g31_fixed_lines_weight_formula": lines31_formula,
            "g32_fixed_lines_weight_formula": lines32_formula,
            "g31_equals_g_all25": all(direct_all[31][c] == c
                                      for c in labels),
            "g31_equals_g7_all25": all(direct_all[31][c] == direct_all[7][c]
                                       for c in labels),
            "g7_equals_g_all25": all(direct_all[7][c] == c for c in labels),
            "g32_equals_g8_all25": all(direct_all[32][c] == direct_all[8][c]
                                       for c in labels),
            "g32_equals_g16_all25": all(direct_all[32][c] == direct_all[16][c]
                                        for c in labels),
        },
        "f2147483648": {
            "q": Q31, "degree": 31, "base": BASE31,
            "n_frobenius_classes": len(by31),
            "class_sizes": sizes31,
            "partition_equals_f128": part31 == part128_stored,
            "partition_equals_f2": part31 == part_f2,
            "t31_values": t31_vals,
            "point_histogram": {str(k): v for k, v in point_hist31.items()},
            "line_histogram": {str(k): v for k, v in line_hist31.items()},
            "n_27_line_orbits": n27_31,
            "min_points": BASE31 + Q31 * min(t31_vals),
            "max_points": BASE31 + Q31 * max(t31_vals),
            "bounds": [18, 36],
        },
        "f4294967296": {
            "q": Q32, "degree": 32, "base": BASE32,
            "n_frobenius_classes": len(by32),
            "class_sizes": sizes32,
            "partition_equals_f256": part32 == part256_stored,
            "partition_equals_f65536": part32 == part65536_stored,
            "partition_equals_f2": part32 == part_f2,
            "t32_values": t32_vals,
            "point_histogram": {str(k): v for k, v in point_hist32.items()},
            "line_histogram": {str(k): v for k, v in line_hist32.items()},
            "n_27_line_orbits": len(orbits32_lit),
            "orbits_with_27_lines": orbits32_lit,
            "closure_n_components": len(stored32_comp),
            "closure_component_sizes": comp_sizes32,
            "closure_components": stored32_comp,
            "bounds": [6, 22],
        },
        "tower_summary": {
            "n_rows": len(tower["rows"]),
            "n_frobenius_classes": [r["n_frobenius_classes"]
                                    for r in tower["rows"]],
            "n_27_line_orbits": [r["n_27_line_orbits"]
                                 for r in tower["rows"]],
            "rows": tower_details,
            "same_partition_groups": groups_lit,
        },
        "small_q": smallq,
        "notes": [
            "F2147483648 = F_{2^31}: 31 is prime, so among the 32 tower "
            "fields only F2 is a subfield; trivial upper bound 36 = #F2-"
            "isomorphism classes, lower bound 18 = #Frobenius classes.",
            "31 mod d in {0,1,3,4,7} for every W(E6) class order d; "
            "literal g^31 and g^7 both lie in class(g) for all 25 classes "
            "(and in particular all 18 realized classes), so the "
            "F2147483648 partition is exactly the F2 class partition and "
            "equals the stored F128 partition.",
            "For F2147483648 the fixed lines of g^31 are c1 + 31*c31 = c1 "
            "(no 31-cycles exist), so c1 = 0 gives 0 lines and no 27-line "
            "orbits; the stored per-row values match literal g^31.",
            "F4294967296 = F_{2^32} contains F2,F4,F16,F256,F65536 "
            "(degrees 1,2,4,8,16 | 32).  class(g^16) = "
            "power[2][power[2][power[4][c]]] and "
            "class(g^32) = power[2][class(g^16)] for all 25 classes; the "
            "literal partition equals the F256 (=F65536) stored partition "
            "and the g^8/g^16 partition.",
            "For F4294967296 the fixed lines of g^32 equal "
            "sum_{d|32} d*c_d = c1+2c2+4c4+8c8+16c16+32c32; the stored "
            "per-row values and histograms match exactly.",
            "The closure upper bound 22 is valid because F16 is a subfield "
            "of F4294967296, so the 22 F16-isomorphism components persist "
            "as F_q-isomorphism relations; each component lies in a single "
            "g^32 Frobenius class.  Lower bound 6 is the #Frobenius "
            "classes.  The F256/F65536 isomorphism relations are not "
            "computed, so 22 is left as the bound (not refined).",
            "All 32 tower rows, all stored partitions and the updated "
            "same_partition_groups (31 joining the F2/128/... group and "
            "32 joining 256/65536) were rebuilt from literal g^e.",
            "No discrepancy found; all checks passed."
            if not failures else
            "DISCREPANCIES FOUND: see failures.",
        ],
        "timings_seconds": timings,
    }
    with open(os.path.join(
            OUT, "verify_f2147483648_f4294967296_geometry.json"),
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
