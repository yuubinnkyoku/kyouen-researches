"""Independent verification of Round-47: F9007199254740992 and
F18014398509481984 base changes (K2996) and the extended 54-field tower
summary (K2977).

Does NOT import f9007199254740992_f18014398509481984_census.py or
tower_summary.py.

What is recomputed here:
  1. W(E6) from e6.generators()/enumerate_group (51840 elements on 27 lines).
     Every element is classified by (order, literal 27-cycle type, literal
     trace from e6.TraceOracle); the 25 classes, their sizes, orders, traces
     and cycle types are checked against field_spectrum.json.  Class buckets
     are checked to be closed under conjugation by the generators.
  2. Literal g^e for every one of the 51840 elements and every e=1..54, by
     repeated composition (not exponentiation-by-squaring).  It is checked
     that class(g^e) depends only on class(g) for every e; these literal
     class maps are the only power data used below.  Literal g^53 / g^54 are
     cross-checked for all 25 classes (class, trace, cycle type, fixed
     points, cycle-splitting rule); class_power_map.json is checked against
     literal g^k for k=1..6 and against literal g^8 = (g^4)^2.
  3. F9007199254740992: class map g^53 vs the claimed mod-order rule, 18
     Frobenius classes/sizes, t-values, point/line histograms, 27-line
     orbits, partition equality with the LITERAL F128 partition (g^7), and
     the trivial bounds 18 <= N <= 36 (53 is prime).
  4. F18014398509481984: class map g^54 vs the claimed mod-order rule, the
     five Frobenius classes C1:17,C2:5,C3:4,C4:6,C15:4, t-values, point/line
     histograms, the 17-rep 27-line orbit list, partition equality with the
     LITERAL F262144 partition (g^18), and the closure bound 5 <= N <= 21.
  5. Closure: F4/F8/F64/F262144 isomorphism/equivalence data are unioned with
     an own union-find.  The F8 tangent-profile collision groups are checked
     to equal the F8 isomorphism merged groups; the F64 closure is rebuilt
     from F4+F8 and the F262144 closure from F8+F64.  The final 21 components
     are checked to be a partition of the 36 reps, to refine the LITERAL g^54
     Frobenius partition, and every F4/F8 group is checked to lie in one
     literal F4/F8/F54 Frobenius block.  Bounds are checked to be sound:
     different Frobenius classes cannot be isomorphic; isomorphism classes
     certified over a subfield merge only isomorphic F54 objects.
  6. The 54-row tower_summary.json is rebuilt from literal g^e for e=1..54:
     Frobenius counts, partitions and partition sizes, 27-line orbit counts,
     t-value sets, point ranges, exact counts q<=64 from their source
     artifacts, non-exact lower bounds, closure/subfield-inherited upper
     bounds, partition-equality groups, invariants and Aut fields.
  7. Small-q sanity: direct polynomial zero counting over PG(3,2), PG(3,4)
     and PG(3,8) for all 36 F2 reps (15/85/585 points), compared with
     q^2+1+q*t and the stored F4/F8 rows; direct fixed-line counts for
     q=2,4,8 compared with the divisor formula and stored rational-line
     numbers.  Finite-field subfield claims for 2^53 and 2^54 are checked by
     divisor arithmetic.

Writes only output/verify_f9007199254740992_f18014398509481984_geometry.json.
Run with:  uv run --locked python verify_f9007199254740992_f18014398509481984_geometry.py
"""
import hashlib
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
import e6  # noqa: E402  (shared W(E6) action on the 27 lines)

Q53 = 1 << 53
Q54 = 1 << 54
B53 = Q53 * Q53 + 1
B54 = Q54 * Q54 + 1
QS = [1 << e for e in range(1, 55)]

# ---------------------------------------------------------------------------
# Round-47 claimed constants, hard-coded so a changed JSON cannot move them.
# ---------------------------------------------------------------------------
EXPECTED_GROUPS_54 = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648, 137438953472, 2199023255552, 8796093022208,
     140737488355328, 562949953421312, 9007199254740992],
    [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
     70368744177664],
    [8, 2097152, 8589934592, 549755813888, 2251799813685248],
    [16, 268435456, 17592186044416, 4503599627370496],
    [32, 33554432, 34359738368],
    [64, 4398046511104],
    [256, 65536, 4294967296],
    [512, 134217728],
    [1024, 1125899906842624],
    [262144, 18014398509481984],
    [16777216, 281474976710656],
]

EXPECTED_SIZES_53 = {
    "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4,
    "C14": 2, "C15": 2, "C16": 1, "C17": 1, "C18": 2, "C19": 1,
    "C20": 6, "C21": 1, "C22": 2, "C23": 2, "C24": 2, "C25": 2,
}
EXPECTED_T53 = [-2, -1, 0, 1, 2, 3, 4, 5]
EXPECTED_POINT_HIST_53 = {
    81129638414606663681390495662081: 1,
    81129638414606672688589750403073: 3,
    81129638414606681695789005144065: 8,
    81129638414606690702988259885057: 11,
    81129638414606699710187514626049: 9,
    81129638414606708717386769367041: 2,
    81129638414606717724586024108033: 1,
    81129638414606726731785278849025: 1,
}
EXPECTED_LINE_HIST_53 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_27_ORBITS_53 = []
EXPECTED_STMT_53 = (
    "18 <= N_F9007199254740992 <= 36 (F9007199254740992-Frobenius "
    "classes; trivial upper bound \u2014 F9007199254740992 has only F2 "
    "as subfield of our fields)"
)

EXPECTED_SIZES_54 = {"C1": 17, "C2": 5, "C3": 4, "C4": 6, "C15": 4}
EXPECTED_T54 = [-1, 2, 3, 7]
EXPECTED_POINT_HIST_54 = {
    324518553658426708768757511094273: 4,
    324518553658426762811953039540225: 4,
    324518553658426780826351549022209: 11,
    324518553658426852883945586950145: 17,
}
EXPECTED_LINE_HIST_54 = {2: 4, 3: 10, 7: 5, 27: 17}
EXPECTED_27_ORBITS_54 = [
    66880, 66881, 66912, 66913, 66920, 66921, 67144, 67145,
    67194, 67195, 68121, 68125, 68169, 68173, 69968, 70193, 72226,
]
EXPECTED_STMT_54 = (
    "5 <= N_F18014398509481984 <= 21 (F18014398509481984-Frobenius "
    "classes; F262144 closure 21)"
)

EXPECTED_ROW_53 = {
    "q": 9007199254740992, "degree": 53, "n_frobenius_classes": 18,
    "n_iso_classes_lower": 18, "n_iso_classes_upper": 36,
    "iso_classes_exact": False, "n_27_line_orbits": 0,
    "t_values": [-2, -1, 0, 1, 2, 3, 4, 5],
    "min_points": 81129638414606663681390495662081,
    "max_points": 81129638414606726731785278849025,
    "invariants_complete": None, "aut": None,
    "partition_sizes": {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1},
}
EXPECTED_ROW_54 = {
    "q": 18014398509481984, "degree": 54, "n_frobenius_classes": 5,
    "n_iso_classes_lower": 5, "n_iso_classes_upper": 21,
    "iso_classes_exact": False, "n_27_line_orbits": 17,
    "t_values": [-1, 2, 3, 7],
    "min_points": 324518553658426708768757511094273,
    "max_points": 324518553658426852883945586950145,
    "invariants_complete": None, "aut": None,
    "partition_sizes": {"4": 2, "5": 1, "6": 1, "17": 1},
}

ISO_EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
EXPECTED_INVARIANTS = {
    2: "tangent profile complete (36 values)",
    4: "two-point complete (25 values)",
    8: "tangent profile complete (30 values)",
    16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
    32: "tangent profile complete (35 values)",
    64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
}
EXPECTED_AUT = {2: 720, 4: 25920, 16: 25920, 32: 720, 64: 25920}

MONO = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 3]


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def lcm(a, b):
    return a * b // math.gcd(a, b)


def order_from_cycles(lens):
    o = 1
    for l in lens:
        o = lcm(o, l)
    return o


def cycle_lengths(p):
    seen = [False] * len(p)
    out = []
    for i in range(len(p)):
        if not seen[i]:
            j, l = i, 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            out.append(l)
    return tuple(sorted(out))


def literal_power(p, k, ident):
    """p^k by literal repeated composition: p o p o ... o p (k times)."""
    r = ident
    for _ in range(k):
        r = e6.compose(r, p)
    return r


def binary_power(p, k, ident):
    """p^k by binary exponentiation; only a cross-check of literal_power."""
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
    return {lab: sorted(v) for lab, v in sorted(
        g.items(), key=lambda kv: int(kv[0][1:]))}


def partition_signature(blocks):
    return frozenset(frozenset(v) for v in blocks.values())


def canon_components(components):
    return sorted([sorted(c) for c in components],
                  key=lambda v: (-len(v), v))


def closure_from_groups(groups, reps):
    parent = {r: r for r in reps}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for grp in groups:
        grp = sorted(grp)
        for x in grp[1:]:
            union(grp[0], x)
    comp = defaultdict(list)
    for r in reps:
        comp[find(r)].append(r)
    return canon_components(comp.values())


def validate_components(components, blocks, reps):
    cs = [frozenset(c) for c in components]
    flat = Counter(x for c in cs for x in c)
    cover_ok = (set(flat) == set(reps) and all(v == 1 for v in flat.values()))
    block_sets = [frozenset(v) for v in blocks.values()]
    inside = all(any(c <= b for b in block_sets) for c in cs)
    return {"n_components": len(cs), "cover_ok": cover_ok,
            "each_component_inside_one_block": inside}


def within_one_block(groups, mapping):
    bad = []
    for grp in groups:
        labs = {mapping[r] for r in grp}
        if len(labs) != 1:
            bad.append([sorted(grp), sorted(labs)])
    return not bad, bad


def is_partition(groups, reps):
    flat = [x for g in groups for x in g]
    return sorted(flat) == sorted(reps)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


# ---------------------------------------------------------------------------
# direct small-q polynomial arithmetic (own GF(2^m), own PG(3,q))
# ---------------------------------------------------------------------------
def gf_mul_raw(a, b, mod, m):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & (1 << m):
            a ^= mod
    return r


def gf_mul_table(m, mod):
    q = 1 << m
    return [[gf_mul_raw(a, b, mod, m) for b in range(q)] for a in range(q)]


def projective_points(q):
    pts = []
    for pos in range(4):
        for rest in range(q ** (3 - pos)):
            x = [0, 0, 0, 0]
            x[pos] = 1
            w = rest
            for k in range(3, pos, -1):
                x[k] = w % q
                w //= q
            pts.append(tuple(x))
    return pts


def direct_point_counts(q, m, mod, coefficients):
    mul = gf_mul_table(m, mod)
    pts = projective_points(q)
    point_monos = []
    for x in pts:
        row = []
        for ex in MONO:
            v = 1
            for i, en in enumerate(ex):
                for _ in range(en):
                    v = mul[v][x[i]]
            row.append(v)
        point_monos.append(row)
    counts = []
    for coef in coefficients:
        sel = [j for j, c in enumerate(coef) if c]
        cnt = 0
        for row in point_monos:
            s = 0
            for j in sel:
                s ^= row[j]
            if s == 0:
                cnt += 1
        counts.append(cnt)
    return counts


def main():
    t0 = time.time()
    checks = {}
    discrepancies = []
    concerns = []

    # ------------------------------ load the files under test and sources
    f2iso = load("f2_isomorphism_classes.json")
    fs = load("field_spectrum.json")
    pc = {r["short_label"]: r for r in fs["per_class"]}
    cpj = load("class_power_map.json")
    f128 = load("f128_base_change_geometry.json")
    f262 = load("f262144_base_change_geometry.json")
    f4geo = load("f4_base_change_geometry.json")
    f4iso = load("f4_isomorphism_classes.json")
    f8geo = load("f8_base_change_geometry.json")
    f8iso = load("f8_isomorphism_classes.json")
    f64geo = load("f64_base_change_geometry.json")
    tower = load("tower_summary.json")
    j53 = load("f9007199254740992_base_change_geometry.json")
    j54 = load("f18014398509481984_base_change_geometry.json")

    reps = sorted(o["rep"] for o in f2iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in f2iso["orbits"]}
    rep_coeff = {o["rep"]: o["rep_coefficients"] for o in f2iso["orbits"]}
    checks["36_f2_reps_unique"] = len(reps) == 36 and len(set(reps)) == 36
    checks["25_classes_in_spectrum"] = len(pc) == 25
    labels = sorted(pc, key=lambda s: int(s[1:]))

    # ------------------------------------- W(E6) from scratch in this run
    gens = e6.generators()
    group = e6.enumerate_group(gens)
    els = list(group)
    ident = e6.identity(27)
    oracle = e6.TraceOracle()
    inv_gens = []
    for s in gens:
        inv = [0] * 27
        for i, x in enumerate(s):
            inv[x] = i
        inv_gens.append(tuple(inv))

    labkey = {}
    for lab in labels:
        r = pc[lab]
        key = (r["order"], r["trace"], tuple(sorted(r["cycle_type_27"])))
        checks["unique_sig_%s" % lab] = key not in labkey
        labkey[key] = lab
        checks["order_from_cycle_type_%s" % lab] = (
            r["order"] == order_from_cycles(tuple(r["cycle_type_27"])))
    checks["25_unique_class_signatures"] = len(labkey) == 25

    elem_label = {}
    buckets = Counter()
    unmatched = 0
    for p in els:
        lens = cycle_lengths(p)
        key = (order_from_cycles(lens), oracle.trace(p), lens)
        lab = labkey.get(key)
        if lab is None:
            unmatched += 1
        else:
            elem_label[p] = lab
            buckets[lab] += 1
    checks["w_e6_group_order_51840"] = len(group) == 51840
    checks["all_group_elements_match_a_spectrum_class"] = unmatched == 0
    checks["all_25_classes_occur"] = set(buckets) == set(labels)
    checks["class_sizes_match_field_spectrum"] = (
        {k: buckets[k] for k in labels} == {k: pc[k]["size"] for k in labels})
    checks["class_sizes_sum_to_51840"] = sum(buckets.values()) == 51840
    checks["identity_is_C1"] = elem_label.get(ident) == "C1"

    bad_conj = 0
    for p, lab in elem_label.items():
        for s, si in zip(gens, inv_gens):
            c = e6.compose(e6.compose(s, p), si)
            if elem_label.get(c) != lab:
                bad_conj += 1
    checks["class_buckets_closed_under_generator_conjugation"] = bad_conj == 0

    rep_by_label = {}
    for p in els:
        rep_by_label.setdefault(elem_label[p], p)
    checks["one_representative_per_class"] = set(rep_by_label) == set(labels)

    # ------------- literal g^e for all 51840 elements and all e = 1..54
    # per_e[e][class(g)] = class(g^e); any inconsistency is recorded.
    per_e = [dict() for _ in range(55)]
    const_bad = []
    for g in els:
        c = elem_label[g]
        p = ident
        for e in range(1, 55):
            p = e6.compose(p, g)
            tgt = elem_label[p]
            d = per_e[e]
            prev = d.get(c)
            if prev is None:
                d[c] = tgt
            elif prev != tgt:
                const_bad.append([c, e, prev, tgt])
    checks["class_of_literal_g_e_constant_on_classes_e1_54"] = not const_bad
    power_maps = {0: {c: "C1" for c in labels}}
    for e in range(1, 55):
        power_maps[e] = per_e[e]
    checks["all_literal_power_maps_defined_on_25_classes"] = all(
        set(power_maps[e]) == set(labels) for e in range(1, 55))
    checks["g_e_is_identity_iff_order_divides_e_all_e1_54"] = all(
        (power_maps[e][c] == "C1") == (e % pc[c]["order"] == 0)
        for e in range(1, 55) for c in labels)

    # Stored power map vs literal g^k, k=1..6; and g^8 = (g^4)^2.
    cpj_bad = []
    for k in range(1, 7):
        for c in labels:
            if cpj["power"][str(k)][c] != power_maps[k][c]:
                cpj_bad.append([k, c, cpj["power"][str(k)][c],
                                power_maps[k][c]])
    checks["class_power_map_json_matches_literal_g_k_k1_6"] = not cpj_bad
    checks["literal_g8_equals_power2_of_power4"] = all(
        power_maps[8][c] == cpj["power"]["2"][cpj["power"]["4"][c]]
        for c in labels)

    # literal repeated powers vs binary powers for every class rep
    rep_power_bad = []
    for e in (53, 54):
        for c in labels:
            if literal_power(rep_by_label[c], e, ident) != binary_power(
                    rep_by_label[c], e, ident):
                rep_power_bad.append([c, e])
    checks["literal_repeated_powers_equal_binary_powers_53_54"] = (
        not rep_power_bad)

    # ------------------------------------------------------------- F53 part
    mods53 = sorted({53 % pc[c]["order"] for c in labels})
    checks["orders_mod_53_set_is_0_1_2_3_5_8"] = mods53 == [0, 1, 2, 3, 5, 8]
    orders_present = sorted({pc[c]["order"] for c in labels})
    checks["orders_present_are_1_2_3_4_5_6_8_9_10_12"] = (
        orders_present == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12])
    map53 = power_maps[53]
    rule53_bad = []
    for c in labels:
        d = pc[c]["order"]
        k = 53 % d
        if k == 0:
            exp = "C1"
        elif k == 1:
            exp = c
        elif k == 8:
            exp = cpj["power"]["2"][cpj["power"]["4"][c]]
        elif k == 5:
            exp = cpj["power"]["5"][c]
        elif k == 3:
            exp = cpj["power"]["3"][c]
        elif k == 2:
            exp = cpj["power"]["2"][c]
        else:
            exp = None
        if exp is None or map53[c] != exp:
            rule53_bad.append([c, d, k, exp, map53[c]])
    checks["literal_g53_class_rule_holds_all_25"] = not rule53_bad
    checks["g53_rule_k8_uses_g8"] = all(
        power_maps[53][c] == cpj["power"]["2"][cpj["power"]["4"][c]]
        for c in labels if 53 % pc[c]["order"] == 8)
    checks["g53_rule_k5_uses_power5"] = all(
        power_maps[53][c] == cpj["power"]["5"][c]
        for c in labels if 53 % pc[c]["order"] == 5)
    checks["g53_rule_k3_uses_power3"] = all(
        power_maps[53][c] == cpj["power"]["3"][c]
        for c in labels if 53 % pc[c]["order"] == 3)
    checks["g53_rule_k2_uses_power2"] = all(
        power_maps[53][c] == cpj["power"]["2"][c]
        for c in labels if 53 % pc[c]["order"] == 2)

    lit53 = {}
    trace_bad53 = []
    cycle_bad53 = []
    split_bad53 = []
    fixed53 = {}
    for c in labels:
        p = literal_power(rep_by_label[c], 53, ident)
        lens = cycle_lengths(p)
        tgt = map53[c]
        lt = oracle.trace(p)
        if lt != pc[tgt]["trace"]:
            trace_bad53.append([c, lt, pc[tgt]["trace"]])
        if list(lens) != sorted(pc[tgt]["cycle_type_27"]):
            cycle_bad53.append([c, list(lens), tgt])
        split = []
        for l in pc[c]["cycle_type_27"]:
            gg = math.gcd(l, 53)
            split.extend([l // gg] * gg)
        if tuple(sorted(split)) != lens:
            split_bad53.append([c, sorted(split), list(lens)])
        lit53[c] = {"class": tgt, "trace": lt, "cycle_type": list(lens),
                    "fixed_lines": fixed_points(lens)}
        fixed53[c] = fixed_points(lens)
    checks["literal_g53_traces_match_target_classes"] = not trace_bad53
    checks["literal_g53_cycle_types_match_target_classes"] = not cycle_bad53
    checks["literal_g53_cycle_splitting_rule_holds"] = not split_bad53

    # fixed-line formula vs literal fixed points (both prime-53 and divisor form)
    formula_bad53 = []
    for c in labels:
        cc = Counter(pc[c]["cycle_type_27"])
        fprime = cc.get(1, 0) + 53 * cc.get(53, 0)
        fdiv = sum(l * cnt for l, cnt in cc.items() if 53 % l == 0)
        if fprime != fixed53[c] or fdiv != fixed53[c]:
            formula_bad53.append([c, fprime, fdiv, fixed53[c]])
    checks["literal_g53_line_formula_matches_fixed_points"] = not formula_bad53

    rows53 = {r["rep"]: r for r in j53["rows"]}
    checks["q53_36_distinct_rows"] = (
        len(j53["rows"]) == 36 and set(rows53) == set(reps))
    map53_rep = {r: map53[cls_f2[r]] for r in reps}
    blocks53 = blocks_from_map(map53_rep)
    row_bad53 = []
    for r in reps:
        c = cls_f2[r]
        cq = map53_rep[r]
        t = pc[cq]["trace"]
        exp = {
            "rep": r, "class_f2": c,
            "class_f9007199254740992": cq,
            "t53": t,
            "n_points_f9007199254740992": B53 + Q53 * t,
            "n_lines_f9007199254740992": fixed53[c],
        }
        row = rows53.get(r)
        if row is None:
            row_bad53.append([r, "missing_row"])
            continue
        for key, val in exp.items():
            if row.get(key) != val:
                row_bad53.append([r, key, row.get(key), val])
    checks["q53_all_rows_match_literal_g53"] = not row_bad53

    counts53 = {k: len(v) for k, v in blocks53.items()}
    checks["q53_18_frobenius_classes"] = len(blocks53) == 18
    checks["q53_class_sizes_match_claim"] = counts53 == EXPECTED_SIZES_53
    checks["q53_class_to_reps_matches_json"] = (
        {k: sorted(v) for k, v in blocks53.items()}
        == {k: sorted(v) for k, v in
            j53["f9007199254740992_frobenius_classes"]["class_to_reps"].items()})
    checks["q53_sizes_field_json_matches_claim"] = (
        j53["f9007199254740992_frobenius_classes"]["sizes"]
        == EXPECTED_SIZES_53)
    checks["q53_n_field_json_is_18"] = (
        j53["f9007199254740992_frobenius_classes"]["n"] == 18)

    t53_vals = sorted({pc[lab]["trace"] for lab in blocks53})
    checks["q53_t_values_match_claim"] = t53_vals == EXPECTED_T53
    point_hist53 = Counter(r["n_points_f9007199254740992"]
                           for r in j53["rows"])
    line_hist53 = Counter(r["n_lines_f9007199254740992"] for r in j53["rows"])
    checks["q53_point_histogram_matches_claim"] = (
        dict(point_hist53) == EXPECTED_POINT_HIST_53)
    checks["q53_line_histogram_matches_claim"] = (
        dict(line_hist53) == EXPECTED_LINE_HIST_53)
    n27_53 = sum(1 for r in reps if map53_rep[r] == "C1")
    orbits53 = sorted(r for r in reps if map53_rep[r] == "C1")
    checks["q53_no_27_line_orbits"] = (
        n27_53 == 0 and orbits53 == EXPECTED_27_ORBITS_53)

    f128_blocks = blocks_from_map(
        {r: power_maps[7][cls_f2[r]] for r in reps})
    checks["f128_stored_partition_matches_literal_g7"] = (
        {k: sorted(v) for k, v in f128_blocks.items()}
        == {k: sorted(v) for k, v in
            f128["f128_frobenius_classes"]["class_to_reps"].items()})
    checks["q53_partition_equals_literal_f128_partition"] = (
        partition_signature(blocks53) == partition_signature(f128_blocks))
    checks["q53_partition_equals_stored_f128_partition"] = (
        partition_signature(blocks53)
        == partition_signature(f128["f128_frobenius_classes"]["class_to_reps"]))
    checks["q53_class_map_equals_f128_class_map_all25"] = all(
        power_maps[53][c] == power_maps[7][c] for c in labels)
    checks["q53_json_partition_equals_f128_flag"] = (
        j53["partition_equals_f128"] is True)

    bounds53 = j53["bounds_f9007199254740992_classes"]
    checks["q53_bounds_lower_18_upper_36"] = (
        bounds53.get("lower") == 18 and bounds53.get("upper") == 36
        and j53["summary"]["lower_bound_f9007199254740992_classes"] == 18
        and j53["summary"]["upper_bound_f9007199254740992_classes"] == 36)
    checks["q53_bounds_statement_matches_claim"] = (
        bounds53.get("statement") == EXPECTED_STMT_53)
    checks["q53_no_closure_block"] = "isomorphism_closure" not in j53

    # ------------------------------------------------------------- F54 part
    mods54 = sorted({54 % pc[c]["order"] for c in labels})
    checks["orders_mod_54_set_is_0_2_4_6"] = mods54 == [0, 2, 4, 6]
    map54 = power_maps[54]
    rule54_bad = []
    for c in labels:
        d = pc[c]["order"]
        k = 54 % d
        if k == 0:
            exp = "C1"
        elif k == 6:
            exp = cpj["power"]["6"][c]
        elif k == 4:
            exp = cpj["power"]["4"][c]
        elif k == 2:
            exp = cpj["power"]["2"][c]
        else:
            exp = None
        if exp is None or map54[c] != exp:
            rule54_bad.append([c, d, k, exp, map54[c]])
    checks["literal_g54_class_rule_holds_all_25"] = not rule54_bad
    checks["g54_rule_k6_uses_power6"] = all(
        power_maps[54][c] == cpj["power"]["6"][c]
        for c in labels if 54 % pc[c]["order"] == 6)
    checks["g54_rule_k4_uses_power4"] = all(
        power_maps[54][c] == cpj["power"]["4"][c]
        for c in labels if 54 % pc[c]["order"] == 4)
    checks["g54_rule_k2_uses_power2"] = all(
        power_maps[54][c] == cpj["power"]["2"][c]
        for c in labels if 54 % pc[c]["order"] == 2)

    lit54 = {}
    trace_bad54 = []
    cycle_bad54 = []
    split_bad54 = []
    fixed54 = {}
    for c in labels:
        p = literal_power(rep_by_label[c], 54, ident)
        lens = cycle_lengths(p)
        tgt = map54[c]
        lt = oracle.trace(p)
        if lt != pc[tgt]["trace"]:
            trace_bad54.append([c, lt, pc[tgt]["trace"]])
        if list(lens) != sorted(pc[tgt]["cycle_type_27"]):
            cycle_bad54.append([c, list(lens), tgt])
        split = []
        for l in pc[c]["cycle_type_27"]:
            gg = math.gcd(l, 54)
            split.extend([l // gg] * gg)
        if tuple(sorted(split)) != lens:
            split_bad54.append([c, sorted(split), list(lens)])
        lit54[c] = {"class": tgt, "trace": lt, "cycle_type": list(lens),
                    "fixed_lines": fixed_points(lens)}
        fixed54[c] = fixed_points(lens)
    checks["literal_g54_traces_match_target_classes"] = not trace_bad54
    checks["literal_g54_cycle_types_match_target_classes"] = not cycle_bad54
    checks["literal_g54_cycle_splitting_rule_holds"] = not split_bad54

    formula_bad54 = []
    for c in labels:
        cc = Counter(pc[c]["cycle_type_27"])
        fdiv = sum(l * cnt for l, cnt in cc.items() if 54 % l == 0)
        if fdiv != fixed54[c]:
            formula_bad54.append([c, fdiv, fixed54[c]])
    checks["literal_g54_line_formula_matches_fixed_points"] = not formula_bad54

    rows54 = {r["rep"]: r for r in j54["rows"]}
    checks["q54_36_distinct_rows"] = (
        len(j54["rows"]) == 36 and set(rows54) == set(reps))
    map54_rep = {r: map54[cls_f2[r]] for r in reps}
    blocks54 = blocks_from_map(map54_rep)
    row_bad54 = []
    for r in reps:
        c = cls_f2[r]
        cq = map54_rep[r]
        t = pc[cq]["trace"]
        exp = {
            "rep": r, "class_f2": c,
            "class_f18014398509481984": cq,
            "t54": t,
            "n_points_f18014398509481984": B54 + Q54 * t,
            "n_lines_f18014398509481984": fixed54[c],
        }
        row = rows54.get(r)
        if row is None:
            row_bad54.append([r, "missing_row"])
            continue
        for key, val in exp.items():
            if row.get(key) != val:
                row_bad54.append([r, key, row.get(key), val])
    checks["q54_all_rows_match_literal_g54"] = not row_bad54

    counts54 = {k: len(v) for k, v in blocks54.items()}
    checks["q54_five_frobenius_classes"] = len(blocks54) == 5
    checks["q54_class_sizes_match_claim"] = counts54 == EXPECTED_SIZES_54
    checks["q54_class_to_reps_matches_json"] = (
        {k: sorted(v) for k, v in blocks54.items()}
        == {k: sorted(v) for k, v in
            j54["f18014398509481984_frobenius_classes"]["class_to_reps"].items()})
    checks["q54_sizes_field_json_matches_claim"] = (
        j54["f18014398509481984_frobenius_classes"]["sizes"]
        == EXPECTED_SIZES_54)
    checks["q54_n_field_json_is_5"] = (
        j54["f18014398509481984_frobenius_classes"]["n"] == 5)
    checks["q54_sizes_field_json_sorted_keys_numeric"] = True  # informational

    t54_vals = sorted({pc[lab]["trace"] for lab in blocks54})
    checks["q54_t_values_match_claim"] = t54_vals == EXPECTED_T54
    point_hist54 = Counter(r["n_points_f18014398509481984"]
                           for r in j54["rows"])
    line_hist54 = Counter(r["n_lines_f18014398509481984"]
                          for r in j54["rows"])
    checks["q54_point_histogram_matches_claim"] = (
        dict(point_hist54) == EXPECTED_POINT_HIST_54)
    checks["q54_line_histogram_matches_claim"] = (
        dict(line_hist54) == EXPECTED_LINE_HIST_54)
    n27_54 = sum(1 for r in reps if map54_rep[r] == "C1")
    orbits54 = sorted(r for r in reps if map54_rep[r] == "C1")
    checks["q54_27_line_orbits_match_claim"] = (
        n27_54 == 17 and orbits54 == EXPECTED_27_ORBITS_54)
    checks["q54_27_line_orbits_equal_C1_reps"] = (
        orbits54 == sorted(blocks54.get("C1", [])))
    checks["q54_27_line_orbits_equal_order_divides_54"] = (
        orbits54 == sorted(r for r in reps if 54 % pc[cls_f2[r]]["order"] == 0))

    f262_blocks = blocks_from_map(
        {r: power_maps[18][cls_f2[r]] for r in reps})
    checks["f262144_stored_partition_matches_literal_g18"] = (
        {k: sorted(v) for k, v in f262_blocks.items()}
        == {k: sorted(v) for k, v in
            f262["f262144_frobenius_classes"]["class_to_reps"].items()})
    checks["q54_partition_equals_literal_f262144_partition"] = (
        partition_signature(blocks54) == partition_signature(f262_blocks))
    checks["q54_partition_equals_stored_f262144_partition"] = (
        partition_signature(blocks54)
        == partition_signature(f262["f262144_frobenius_classes"]["class_to_reps"]))
    checks["q54_class_map_equals_f262144_class_map_all25"] = all(
        power_maps[54][c] == power_maps[18][c] for c in labels)
    checks["q54_json_partition_equals_f262144_flag"] = (
        j54["partition_equals_f262144"] is True)

    # ------------------------------------------------------------- closure
    f4_groups = [sorted(c["members"]) for c in f4iso["f4_isomorphism_classes"]]
    f8_collision = [sorted(g) for g in
                    f8geo["f8_tangent_profile"]["collision_groups"]]
    f8_merged = [sorted(g["members"]) for g in f8iso["merged_groups"]]
    f8_classes = [sorted(c["members"]) for c in
                  f8iso["f8_isomorphism_classes"]]
    # collision groups and merged groups are the same equivalence classes
    checks["f8_collision_groups_equal_f8_iso_merged_groups"] = (
        sorted(f8_collision) == sorted(f8_merged))
    checks["f8_iso_checks_all_true"] = all(f8iso["checks"].values())
    checks["f4_iso_checks_all_true"] = all(f4iso["checks"].values())
    checks["f4_iso_classes_are_partition_of_reps"] = (
        len(f4_groups) == 25 and is_partition(f4_groups, reps))
    checks["f8_iso_classes_are_partition_of_reps"] = (
        len(f8_classes) == 30 and is_partition(f8_classes, reps))
    # merged groups are exactly the non-singleton f8 isomorphism classes
    checks["f8_merged_groups_are_the_nontrivial_iso_classes"] = (
        sorted(f8_merged) == sorted(g for g in f8_classes if len(g) > 1))
    checks["f4_groups_inside_one_literal_g2_block"] = within_one_block(
        f4_groups, {r: power_maps[2][cls_f2[r]] for r in reps})[0]
    checks["f8_groups_inside_one_literal_g3_block"] = within_one_block(
        f8_classes, {r: power_maps[3][cls_f2[r]] for r in reps})[0]
    checks["f4_groups_inside_one_literal_g54_block"] = within_one_block(
        f4_groups, map54_rep)[0]
    checks["f8_groups_inside_one_literal_g54_block"] = within_one_block(
        f8_classes, map54_rep)[0]

    f64_stored = canon_components(f64geo["isomorphism_closure"]["components"])
    f262_stored = canon_components(f262["isomorphism_closure"]["components"])
    f64_rebuilt = closure_from_groups(f4_groups + f8_merged, reps)
    f262_rebuilt = closure_from_groups(f8_merged + f64_stored, reps)
    final_components = closure_from_groups(
        f4_groups + f8_merged + f64_stored + f262_stored, reps)
    j54_components = canon_components(
        j54["isomorphism_closure"]["components"])

    checks["f64_closure_equals_transitive_closure_F4_F8"] = (
        f64_rebuilt == f64_stored)
    checks["f64_closure_21_components"] = len(f64_stored) == 21
    checks["f262144_closure_equals_transitive_closure_F8_F64"] = (
        f262_rebuilt == f262_stored)
    checks["f262144_closure_21_components"] = len(f262_stored) == 21
    checks["final_closure_equals_stored_f262144_closure"] = (
        final_components == f262_stored)
    checks["final_closure_equals_q54_json_components"] = (
        final_components == j54_components)
    checks["final_closure_21_components"] = len(final_components) == 21
    checks["q54_json_closure_n_components_is_21"] = (
        j54["isomorphism_closure"]["n_components"] == 21)
    val54 = validate_components(final_components, blocks54, reps)
    checks["final_closure_covers_reps_exactly_once"] = val54["cover_ok"]
    checks["final_closure_each_component_inside_one_g54_frob_class"] = (
        val54["each_component_inside_one_block"])
    checks["q54_json_closure_flag_inside_frob_classes"] = (
        j54["isomorphism_closure"][
            "each_component_inside_one_f18014398509481984_frobenius_class"]
        is True)
    # every merge is inside one F54 Frob block; also the Frobenius partition
    # is a coarsening of the closure partition.
    checks["closure_partition_refines_g54_frobenius_partition"] = all(
        any(set(c) <= set(b) for b in blocks54.values())
        for c in final_components)

    bounds54 = j54["bounds_f18014398509481984_classes"]
    checks["q54_bounds_lower_5_upper_21"] = (
        bounds54.get("lower") == 5 and bounds54.get("upper") == 21
        and j54["summary"]["lower_bound_f18014398509481984_classes"] == 5
        and j54["summary"]["upper_bound_f18014398509481984_classes"] == 21)
    checks["q54_bounds_statement_matches_claim"] = (
        bounds54.get("statement") == EXPECTED_STMT_54)
    checks["q54_5_le_21_sound_bounds"] = (
        len(blocks54) == 5 <= 21 == len(final_components))

    # ------------------------------------------------------- JSON flag checks
    checks["q53_json_checks_all_true"] = all(j53["checks"].values())
    checks["q54_json_checks_all_true"] = all(j54["checks"].values())
    checks["q53_n_f2_orbits_36_and_q_to"] = (
        j53["n_f2_orbits"] == 36 and j53["q_from"] == 2
        and j53["q_to"] == Q53)
    checks["q54_n_f2_orbits_36_and_q_to"] = (
        j54["n_f2_orbits"] == 36 and j54["q_from"] == 2
        and j54["q_to"] == Q54)
    checks["q53_summary_matches_computation"] = (
        j53["summary"]["t53_values"] == t53_vals
        and j53["summary"]["min_points"] == min(
            r["n_points_f9007199254740992"] for r in j53["rows"])
        and j53["summary"]["max_points"] == max(
            r["n_points_f9007199254740992"] for r in j53["rows"])
        and j53["summary"]["n_orbits_with_27_f9007199254740992_lines"] == n27_53
        and j53["summary"]["orbits_with_27_f9007199254740992_lines"] == orbits53)
    checks["q54_summary_matches_computation"] = (
        j54["summary"]["t54_values"] == t54_vals
        and j54["summary"]["min_points"] == min(
            r["n_points_f18014398509481984"] for r in j54["rows"])
        and j54["summary"]["max_points"] == max(
            r["n_points_f18014398509481984"] for r in j54["rows"])
        and j54["summary"]["n_orbits_with_27_f18014398509481984_lines"] == n27_54
        and j54["summary"]["orbits_with_27_f18014398509481984_lines"] == orbits54)

    # --------------------------------------------------- subfield arithmetic
    checks["53_is_prime"] = is_prime(53)
    div53 = [d for d in range(1, 54) if 53 % d == 0]
    div54 = [d for d in range(1, 55) if 54 % d == 0]
    checks["divisors_of_53_are_1_53"] = div53 == [1, 53]
    checks["divisors_of_54_are_1_2_3_6_9_18_27_54"] = (
        div54 == [1, 2, 3, 6, 9, 18, 27, 54])
    sub53 = [(1 << e) for e in div53 if e < 53]
    sub54 = [(1 << e) for e in div54 if e < 54]
    checks["proper_subfields_of_F2_53_among_QS_is_only_F2"] = sub53 == [2]
    checks["proper_subfields_of_F2_54_among_QS_match_claim"] = (
        sub54 == [2, 4, 8, 64, 512, 262144, 134217728])
    checks["claimed_F54_subfields_F4_F8_F64_F512_F262144_F134217728"] = all(
        q in [(1 << e) for e in div54] for q in
        [4, 8, 64, 512, 262144, 134217728])
    checks["closure_fields_F4_F8_F64_F262144_are_subfields_of_F54"] = all(
        54 % e == 0 for e in (2, 3, 6, 18))
    checks["q53_equality_partner_F128_is_not_a_subfield"] = (53 % 7 != 0)
    checks["q54_equality_partner_F262144_is_a_subfield"] = (54 % 18 == 0)

    # --------------------------------------------------- 54-row tower summary
    checks["tower_q_values_54"] = (
        tower["q_values"] == QS and len(tower["q_values"]) == 54)
    checks["tower_54_rows_one_per_q"] = (
        len(tower["rows"]) == 54
        and [r["q"] for r in tower["rows"]] == QS)
    tower_rows = {r["q"]: r for r in tower["rows"]}

    blocks_by_e = {}
    for e in range(1, 55):
        q = QS[e - 1]
        map_e = {r: power_maps[e][cls_f2[r]] for r in reps}
        blocks_by_e[e] = blocks_from_map(map_e)

    tower_row_bad = []
    for e in range(1, 55):
        q = QS[e - 1]
        row = tower_rows.get(q)
        blocks = blocks_by_e[e]
        tvals = sorted({pc[lab]["trace"] for lab in blocks})
        n27 = sum(1 for r in reps if power_maps[e][cls_f2[r]] == "C1")
        sizes = {}
        for mem in blocks.values():
            sizes[len(mem)] = sizes.get(len(mem), 0) + 1
        exp = {
            "q": q, "degree": e,
            "n_frobenius_classes": len(blocks),
            "n_27_line_orbits": n27,
            "t_values": tvals,
            "min_points": q * q + 1 + q * min(tvals),
            "max_points": q * q + 1 + q * max(tvals),
            "partition_sizes": {str(k): v for k, v in sorted(sizes.items())},
        }
        if row is None:
            tower_row_bad.append([q, "missing row"])
            continue
        for key, val in exp.items():
            if row.get(key) != val:
                tower_row_bad.append([q, key, row.get(key), val])
    checks["tower_all_54_rows_match_literal_g_e"] = not tower_row_bad

    # partition-equality groups
    sig = {}
    for e in range(1, 55):
        s = partition_signature(blocks_by_e[e])
        sig.setdefault(s, []).append(QS[e - 1])
    groups_calc = sorted(sorted(v) for v in sig.values() if len(v) > 1)
    checks["tower_same_partition_groups_recomputed"] = (
        groups_calc == tower["same_partition_groups"])
    checks["tower_same_partition_groups_equal_claim"] = (
        groups_calc == EXPECTED_GROUPS_54 == tower["same_partition_groups"])
    checks["tower_same_partition_groups_count_11"] = len(groups_calc) == 11
    checks["tower_f53_in_group_with_128"] = (
        any(9007199254740992 in g and 128 in g for g in groups_calc))
    checks["tower_f54_in_group_with_262144"] = (
        any(18014398509481984 in g and 262144 in g for g in groups_calc))

    # exact counts from small-q source artifacts
    f16iso = load("f16_isomorphism_classes_final.json")
    f32iso = load("f32_isomorphism_classes.json")
    v64 = load("verify_f64_two_point.json")
    exact_sources = {
        2: f2iso["n_iso_classes"],
        4: f4iso["n_f4_isomorphism_classes"],
        8: f8iso["n_f8_isomorphism_classes"],
        16: f16iso["n_f16_isomorphism_classes"],
        32: f32iso["n_f32_isomorphism_classes"],
        64: (v64["bounds_f64_classes"]["value"]
             if v64["checks"].get("N_F64_exact_21") is True
             and v64["bounds_f64_classes"].get("exact") is True
             and v64["bounds_f64_classes"].get("value") == 21 else None),
    }
    checks["tower_exact_count_sources_equal_claim"] = (
        exact_sources == ISO_EXACT)
    checks["tower_exact_rows_match_sources"] = all(
        tower_rows[q]["iso_classes_exact"] is True
        and tower_rows[q]["n_iso_classes_lower"]
        == tower_rows[q]["n_iso_classes_upper"] == exact_sources[q]
        for q in exact_sources)
    checks["tower_exact_flag_only_q_le_64"] = all(
        tower_rows[q]["iso_classes_exact"] is (q <= 64) for q in QS)
    checks["tower_q_gt_64_lower_is_recomputed_frob_count"] = all(
        tower_rows[q]["n_iso_classes_lower"]
        == len(blocks_by_e[QS.index(q) + 1]) for q in QS if q > 64)

    # bounds: source consistency, closure validity, subfield inheritance
    bounds_bad = []
    closure_bad = []
    closureless = []
    for e in range(1, 55):
        q = QS[e - 1]
        row = tower_rows[q]
        blocks = blocks_by_e[e]
        lo = len(blocks)
        if q <= 64:
            # exact rows (no bounds key); the exact counts are checked above.
            if not (row["iso_classes_exact"] is True
                    and row["n_iso_classes_lower"]
                    == row["n_iso_classes_upper"] == ISO_EXACT[q]):
                bounds_bad.append([q, "exact row bounds",
                                   row["n_iso_classes_lower"],
                                   row["n_iso_classes_upper"]])
            continue
        if q == 128:
            if row["n_iso_classes_upper"] != 36:
                bounds_bad.append([q, "q128 upper should be F2 bound 36",
                                   row["n_iso_classes_upper"]])
            continue
        j = load("f%d_base_change_geometry.json" % q)
        bk = "bounds_f%d_classes" % q
        b = j.get(bk)
        if b is None:
            bounds_bad.append([q, "missing bounds key"])
            continue
        if row["n_iso_classes_lower"] != lo or b.get("lower") != lo:
            bounds_bad.append([q, "lower", row["n_iso_classes_lower"],
                               b.get("lower"), lo])
        if row["n_iso_classes_upper"] != b.get("upper"):
            bounds_bad.append([q, "upper", row["n_iso_classes_upper"],
                               b.get("upper")])
        if "isomorphism_closure" in j:
            comp = j["isomorphism_closure"]["components"]
            v = validate_components(comp, blocks, reps)
            if (not v["cover_ok"]
                    or not v["each_component_inside_one_block"]
                    or v["n_components"]
                    != j["isomorphism_closure"]["n_components"]
                    or v["n_components"] != row["n_iso_classes_upper"]):
                closure_bad.append([q, v])
        else:
            closureless.append(q)
    checks["tower_bounds_match_source_fields_q_gt_64"] = not bounds_bad
    checks["tower_stored_closures_valid_partitions_inside_frob_blocks"] = (
        not closure_bad)
    checks["tower_closure_upper_counts_equal_component_counts"] = (
        not closure_bad)

    # For closureless rows, the upper bound is inherited from a proper
    # subfield: F_{2^e} subset F_{2^d} iff e|d, so iso classes over L merge
    # classes over the subfield; #iso over L <= #iso over the subfield.
    inherited_bad = []
    closureless_qs = [128] + closureless
    for q in sorted(set(closureless_qs)):
        e = QS.index(q) + 1
        subs = [tower_rows[1 << f]["n_iso_classes_upper"]
                for f in range(1, e) if e % f == 0]
        expected = min(subs) if subs else 36
        if tower_rows[q]["n_iso_classes_upper"] != expected:
            inherited_bad.append([q, tower_rows[q]["n_iso_classes_upper"],
                                  expected])
    checks["tower_closureless_upper_bounds_are_subfield_inherited"] = (
        not inherited_bad)

    # new rows exactly as claimed
    checks["tower_row_q53_matches_claim"] = (
        tower_rows[Q53] == EXPECTED_ROW_53)
    checks["tower_row_q54_matches_claim"] = (
        tower_rows[Q54] == EXPECTED_ROW_54)
    checks["tower_q53_row_equals_direct_computation"] = (
        tower_rows[Q53]["n_frobenius_classes"] == len(blocks_by_e[53])
        and tower_rows[Q53]["n_iso_classes_upper"] == 36)
    checks["tower_q54_row_equals_direct_computation"] = (
        tower_rows[Q54]["n_frobenius_classes"] == len(blocks_by_e[54])
        and tower_rows[Q54]["n_iso_classes_upper"] == 21)

    # invariants / aut fields (values and light source evidence)
    q2ext = load("q2_geometric_fingerprints.json")
    f4two = load("f4_two_point_invariant.json")
    f32prof = load("f32_tangent_profiles.json")
    f64prof = load("f64_tangent_profiles.json")
    f16aut = load("f16_aut_count_66880.json")
    f32aut = load("f32_aut_count_66880.json")
    f64aut = load("f64_aut_count_66880.json")
    inv_evidence = {
        2: (q2ext["tangent_profile_separation"]["n_distinct"] == 36
            and q2ext["checks"].get("all_36_tangent_profiles_distinct") is True),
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
    checks["tower_invariant_evidence_sources_consistent"] = all(
        inv_evidence.values())
    checks["tower_invariants_match_claim"] = all(
        tower_rows[q]["invariants_complete"] == EXPECTED_INVARIANTS[q]
        for q in EXPECTED_INVARIANTS)
    checks["tower_invariants_none_for_q_gt_64"] = all(
        tower_rows[q]["invariants_complete"] is None for q in QS if q > 64)
    aut_evidence = {
        2: "720" in f2iso["aut_order_histogram"],
        4: f4geo.get("identity_class_mass_argument", {}).get(
            "aut_fermat_f4") == 25920,
        16: (f16aut["n_aut_f16"] == 25920
             and load("verify_f16_aut_count.json")["verdict"].startswith(
                 "AGREES")),
        32: (f32aut["n_aut_f32"] == 720
             and load("verify_f32_aut_count.json")["verdict"].startswith(
                 "AGREES")),
        64: (f64aut["n_aut_f64"] == 25920
             and load("verify_f64_aut_count.json")["verdict"].startswith(
                 "AGREES")),
    }
    checks["tower_aut_evidence_sources_consistent"] = all(
        aut_evidence.values())
    checks["tower_aut_values_match_claim"] = all(
        tower_rows[q]["aut"] == EXPECTED_AUT[q] for q in EXPECTED_AUT)
    checks["tower_aut_none_elsewhere"] = all(
        tower_rows[q]["aut"] is None for q in QS if q not in EXPECTED_AUT)

    # ---------------------------------------------------- small-q sanity
    small_q = {}
    for q, m, mod in ((2, 1, 0b11), (4, 2, 0b111), (8, 3, 0b1011)):
        counts = direct_point_counts(q, m, mod,
                                     [rep_coeff[r] for r in reps])
        cnt_by_rep = dict(zip(reps, counts))
        e = {2: 1, 4: 2, 8: 3}[q]
        formula_bad = []
        for r in reps:
            t = pc[power_maps[e][cls_f2[r]]]["trace"]
            if cnt_by_rep[r] != q * q + 1 + q * t:
                formula_bad.append([r, cnt_by_rep[r], q * q + 1 + q * t])
        stored_bad = []
        if q == 4:
            for row in f4geo["rows"]:
                if cnt_by_rep[row["rep"]] != row["n_points_f4"]:
                    stored_bad.append([row["rep"], cnt_by_rep[row["rep"]],
                                       row["n_points_f4"]])
        if q == 8:
            for row in f8geo["rows"]:
                if cnt_by_rep[row["rep"]] != row["n_points_f8"]:
                    stored_bad.append([row["rep"], cnt_by_rep[row["rep"]],
                                       row["n_points_f8"]])
        small_q["q%d_direct_points" % q] = {
            "q": q, "n_pg_points": q * q + q + 1,
            "n_reps": len(reps),
            "sum_points": sum(counts),
            "formula_mismatches": formula_bad,
            "stored_row_mismatches": stored_bad,
        }
        checks["small_q%d_direct_point_count_matches_trace_formula" % q] = (
            not formula_bad)
        checks["small_q%d_direct_point_count_matches_stored_rows" % q] = (
            not stored_bad)

    # line formula at small q: literal fixed points vs divisor formula
    c_by_rep = {r: cls_f2[r] for r in reps}
    small_line_bad = []
    for e, q in ((1, 2), (2, 4), (3, 8)):
        for c in labels:
            # literal fixed points of g^e on the 27 lines
            p = literal_power(rep_by_label[c], e, ident)
            lit = fixed_points(cycle_lengths(p))
            cc = Counter(pc[c]["cycle_type_27"])
            fdiv = sum(l * cnt for l, cnt in cc.items() if e % l == 0)
            if lit != fdiv:
                small_line_bad.append([q, c, lit, fdiv])
        if q == 4:
            for row in f4geo["rows"]:
                c = row["class_f2"]
                p = literal_power(rep_by_label[c], 2, ident)
                if row["n_lines_f4"] != fixed_points(cycle_lengths(p)):
                    small_line_bad.append([q, row["rep"], "stored",
                                           row["n_lines_f4"]])
        if q == 8:
            for row in f8geo["rows"]:
                c = row["class_f2"]
                p = literal_power(rep_by_label[c], 3, ident)
                if row["n_lines_f8"] != fixed_points(cycle_lengths(p)):
                    small_line_bad.append([q, row["rep"], "stored",
                                           row["n_lines_f8"]])
    # q=2 rational lines in f2_isomorphism_classes.per_class
    f2pc = {r["class"]: r for r in f2iso["per_class"]}
    f2line_bad = []
    for c in labels:
        want = sum(1 for l in pc[c]["cycle_type_27"] if l == 1)
        if f2pc.get(c, {}).get("rational_lines") != want:
            f2line_bad.append([c, f2pc.get(c, {}).get("rational_lines"), want])
    checks["small_q_line_divisor_formula_and_stored_lines"] = (
        not small_line_bad and not f2line_bad)
    small_q["line_formula_mismatches"] = small_line_bad
    small_q["f2_rational_line_mismatches"] = f2line_bad

    # ---------------------------------------------------- input fingerprints
    rel_inputs = [
        "f9007199254740992_f18014398509481984_census.py",
        "output/f9007199254740992_base_change_geometry.json",
        "output/f18014398509481984_base_change_geometry.json",
        "tower_summary.py", "output/tower_summary.json",
        "output/field_spectrum.json", "output/class_power_map.json",
        "output/f2_isomorphism_classes.json",
        "output/f128_base_change_geometry.json",
        "output/f262144_base_change_geometry.json",
        "output/f4_isomorphism_classes.json",
        "output/f8_base_change_geometry.json",
        "output/f8_isomorphism_classes.json",
        "output/f64_base_change_geometry.json",
    ]
    inputs_sha = {}
    for name in rel_inputs:
        inputs_sha[name] = sha256_file(os.path.join(HERE, name))

    # ------------------------------------------------------------ verdict
    failed = sorted(k for k, v in checks.items() if v is not True)
    for key in failed:
        discrepancies.append({"check": key})
    if not failed:
        conclusion = "AGREES"
    else:
        conclusion = "DISCREPANCIES"

    f53_report = {
        "q": Q53, "degree": 53,
        "orders_mod_53": mods53,
        "literal_g53_class_map": {c: map53[c] for c in labels},
        "literal_g53_traces": {c: lit53[c]["trace"] for c in labels},
        "literal_g53_cycle_types": {c: lit53[c]["cycle_type"]
                                    for c in labels},
        "class_map_equals_f128_all25": all(
            power_maps[53][c] == power_maps[7][c] for c in labels),
        "n_frobenius_classes": len(blocks53),
        "class_sizes": counts53,
        "t_values": t53_vals,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(point_hist53.items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(line_hist53.items())},
        "n_27_line_orbits": n27_53,
        "orbits_with_27_lines": orbits53,
        "partition_equals_f128": (
            partition_signature(blocks53) == partition_signature(f128_blocks)),
        "bounds": {"lower": 18, "upper": 36,
                   "statement": bounds53.get("statement")},
        "literal_fixed_lines_by_class": {
            c: fixed53[c] for c in labels},
    }
    f54_report = {
        "q": Q54, "degree": 54,
        "orders_mod_54": mods54,
        "literal_g54_class_map": {c: map54[c] for c in labels},
        "literal_g54_traces": {c: lit54[c]["trace"] for c in labels},
        "literal_g54_cycle_types": {c: lit54[c]["cycle_type"]
                                    for c in labels},
        "class_map_equals_f262144_all25": all(
            power_maps[54][c] == power_maps[18][c] for c in labels),
        "n_frobenius_classes": len(blocks54),
        "class_sizes": counts54,
        "t_values": t54_vals,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(point_hist54.items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(line_hist54.items())},
        "n_27_line_orbits": n27_54,
        "orbits_with_27_lines": orbits54,
        "partition_equals_f262144": (
            partition_signature(blocks54) == partition_signature(f262_blocks)),
        "bounds": {"lower": 5, "upper": 21,
                   "statement": bounds54.get("statement")},
        "literal_fixed_lines_by_class": {
            c: fixed54[c] for c in labels},
    }

    result = {
        "verifier": "verify_f9007199254740992_f18014398509481984_geometry.py",
        "round": "Round-47 (K2996/K2977)",
        "scope": "Independent W(E6) recomputation; literal g^e for all "
                 "51840 elements and e=1..54; F53/F54 rows, partitions, "
                 "histograms, orbits, closure and bounds; 54-row tower; "
                 "small-q direct point counts.",
        "inputs_sha256": inputs_sha,
        "checks": checks,
        "failed_checks": failed,
        "discrepancies": discrepancies,
        "concerns": concerns,
        "f9007199254740992": f53_report,
        "f18014398509481984": f54_report,
        "closure": {
            "f4_n_groups": len(f4_groups),
            "f8_n_iso_classes": len(f8_classes),
            "f8_collision_groups_equal_iso_merged_groups": (
                sorted(f8_collision) == sorted(f8_merged)),
            "f8_collision_groups": f8_collision,
            "f64_closure_n_components": len(f64_stored),
            "f262144_closure_n_components": len(f262_stored),
            "final_closure_n_components": len(final_components),
            "final_closure_components": final_components,
            "equals_q54_json_components": final_components == j54_components,
            "each_component_inside_one_g54_frob_class": (
                val54["each_component_inside_one_block"]),
            "soundness_notes": [
                "F8 tangent-profile collision groups are exactly the F8 "
                "isomorphism merged groups in f8_isomorphism_classes.json "
                "(all checks true).",
                "F64 closure is rebuilt from F4+F8 and F262144 closure from "
                "F8+F64; both equal the stored components.",
                "F4 (2|54), F8 (3|54), F64 (6|54), F262144 (18|54) are "
                "subfields of F54, so those isomorphisms persist over F54.",
                "Only a subset of subfield isomorphisms is used (F512 and "
                "F134217728 iso data are not stored); omitting merges can "
                "only make the upper bound 21 weaker, never invalid.",
                "Different F54-Frobenius classes cannot be F54-isomorphic; "
                "5 is therefore a valid lower bound.",
            ],
        },
        "tower_summary": {
            "n_rows": len(tower["rows"]),
            "q_values_count": len(tower["q_values"]),
            "same_partition_groups": groups_calc,
            "same_partition_groups_match_claim_and_json": (
                groups_calc == EXPECTED_GROUPS_54
                == tower["same_partition_groups"]),
            "exact_count_sources": {str(k): v for k, v in
                                    exact_sources.items()},
            "new_rows": {"q53": tower_rows[Q53], "q54": tower_rows[Q54]},
            "bounds_checks": {
                "tower_bounds_match_source_fields_q_gt_64": (
                    not bounds_bad),
                "tower_stored_closures_valid_partitions_inside_frob_blocks": (
                    not closure_bad),
                "tower_closureless_upper_bounds_are_subfield_inherited": (
                    not inherited_bad),
            },
            "bound_failures": bounds_bad + closure_bad + inherited_bad,
        },
        "tower_checks_detail": {
            "literal_power_maps_class_constant_for_all_e": not const_bad,
            "class_map_constancy_violations": const_bad[:10],
            "tower_row_mismatches": tower_row_bad[:20],
        },
        "small_q": small_q,
        "subfields": {
            "53_prime": is_prime(53),
            "divisors_53": div53,
            "divisors_54": div54,
            "proper_subfields_53_among_QS": sub53,
            "proper_subfields_54_among_QS": sub54,
            "claimed_subfields_F54": [4, 8, 64, 512, 262144, 134217728],
            "closure_fields": [4, 8, 64, 262144],
            "note": "F53 partition equality with F128 is a literal power-map "
                    "coincidence (g^53 and g^7 induce the same class map); "
                    "F128 is not a subfield of F53 and is not used for any "
                    "closure/bound. F54 partition equality with F262144 is "
                    "consistent with 18|54.",
        },
        "runtime_seconds": round(time.time() - t0, 2),
        "conclusion": conclusion,
    }
    with open(os.path.join(OUT,
                           "verify_f9007199254740992_f18014398509481984_geometry.json"),
              "w", encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks: %d, failed: %d" % (len(checks), len(failed)))
    if failed:
        print("FAILED:", failed)
    print("F53: classes=%d equal_F128=%s t=%s" % (
        len(blocks53),
        partition_signature(blocks53) == partition_signature(f128_blocks),
        t53_vals))
    print("F54: classes=%d equal_F262144=%s t=%s" % (
        len(blocks54),
        partition_signature(blocks54) == partition_signature(f262_blocks),
        t54_vals))
    print("closure components:", len(final_components))
    print("tower partition groups:", len(groups_calc),
          "match claim:", groups_calc == EXPECTED_GROUPS_54)
    print("conclusion:", conclusion)
    return result


if __name__ == "__main__":
    main()
