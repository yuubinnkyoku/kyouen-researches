"""Independent verification of Round-42: F8796093022208 and F17592186044416
base changes (K2991), plus the extended 44-field tower summary (K2977).

Does NOT import f8796093022208_f17592186044416_census.py or tower_summary.py.
Reads only the stored JSON artifacts and the independent W(E6) model e6.

Method
------
1. Enumerate all 51840 elements of W(E6) from e6.generators()/enumerate_group();
   label every element by the independent signature (trace from TraceOracle,
   27-line cycle type) taken from field_spectrum.json.  Check the 25 signatures
   are unique and the literal class sizes equal field_spectrum.json's sizes.
2. Compute literal g^k for k=1..44 for all 25 class representatives by repeated
   permutation composition.  Check for ALL 51840 elements that the class of g^k
   depends only on the class of g for every k=1..44, and that the stored
   class_power_map.json (k=1..6) equals the literal table.
3. Literal g^43: check 43 mod order in {0,1,3,7}; k=7 -> class(g^7)=class(g);
   k=3 -> class(g^43)=class(g^3); k=1 -> g^43=g exactly; k=0 -> identity.
   Literal g^44: check class(g^22)=class(g^2), class(g^44)=class(g^4) and
   class(g^44)=power[2][power[2][c]]=class(g^4), and p^44=(p^22)^2=(p^4)^11.
4. Rebuild all 36 rows, partitions, point/line histograms, t-value sets,
   27-line orbit lists, summaries, checks and bounds for both fields from the
   literal class maps.  F8796093022208's partition is compared with literal
   g^7 (F128) and stored F128; F17592186044416's with literal g^4 (F16) and
   stored F16.  F4 closure is rebuilt (union-find) from f4_isomorphism_classes
   and checked for 25 components, refinement, containment in F44 classes.
5. Rebuild all 44 tower_summary.json rows from literal g^e (q=2^e, e=1..44),
   including counts, t-values, point ranges, partition sizes, exact counts,
   bounds, invariants/Aut and same_partition_groups; compare with the updated
   groups of the Round-42 claim.
6. Small-q sanity: direct evaluation of the 36 stored F2 cubic forms at all
   projective points of F2^4, F4^4, F8^4 (15/85/585 points), comparing direct
   point counts with q^2+1+q*t and with stored rows; also check stored F4,
   F8, F16, F128 rows against literal g^e.  Check subfield arithmetic:
   43 is prime; divisors of 44 are 1,2,4,11,22,44; 8,16,18,28 do NOT divide
   44 (F256, F65536, F262144, F_{2^28} are not subfields), while F16=F_{2^4}
   IS a subfield (4|44).  Verify F44 vs F16 and F43 vs F128 are class-map
   equalities (pointwise on all 25 classes), stronger than subfield
   persistence (which only gives refinement).

Writes only output/verify_f8796093022208_f17592186044416_geometry.json.
Run:  uv run --locked python -B verify_f8796093022208_f17592186044416_geometry.py
"""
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
Q43 = 2 ** 43                    # 8796093022208
Q44 = 2 ** 44                    # 17592186044416
BASE43 = Q43 * Q43 + 1
BASE44 = Q44 * Q44 + 1
QS = [2 ** e for e in range(1, 45)]   # 44 values, q=2^e, e=1..44
REPS = None                      # 36 F2-isomorphism class representatives

# ---------------------------------------------------------------------------
# Round-42 claimed constants, hard-coded so a changed JSON cannot move them.
# ---------------------------------------------------------------------------
EXPECTED_SIZES_43 = {
    "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4, "C14": 2,
    "C15": 2, "C16": 1, "C17": 1, "C18": 2, "C19": 1, "C20": 6,
    "C21": 1, "C22": 2, "C23": 2, "C24": 2, "C25": 2,
}
EXPECTED_POINT_HIST_43 = {
    77371252455318674995150849: 1,
    77371252455327471088173057: 3,
    77371252455336267181195265: 8,
    77371252455345063274217473: 11,
    77371252455353859367239681: 9,
    77371252455362655460261889: 2,
    77371252455371451553284097: 1,
    77371252455380247646306305: 1,
}
EXPECTED_LINE_HIST_43 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_T43 = [-2, -1, 0, 1, 2, 3, 4, 5]
EXPECTED_STMT_43 = (
    "18 <= N_F8796093022208 <= 36 (F8796093022208-Frobenius classes; "
    "trivial upper bound \u2014 F8796093022208 has only F2 as subfield of "
    "our fields)")

EXPECTED_SIZES_44 = {
    "C1": 5, "C3": 6, "C6": 9, "C9": 4, "C11": 6, "C14": 2, "C15": 4,
}
EXPECTED_POINT_HIST_44 = {
    309485009821309884352692225: 6,
    309485009821327476538736641: 6,
    309485009821362660910825473: 6,
    309485009821380253096869889: 4,
    309485009821415437468958721: 9,
    309485009821468214027091969: 5,
}
EXPECTED_LINE_HIST_44 = {0: 12, 2: 4, 3: 6, 9: 9, 27: 5}
EXPECTED_T44 = [-2, -1, 1, 2, 4, 7]
EXPECTED_ORBITS_44 = [66880, 66881, 66882, 66891, 67920]
EXPECTED_STMT_44 = (
    "7 <= N_F17592186044416 <= 25 (F17592186044416-Frobenius classes; "
    "F4 closure 25)")

EXPECTED_GROUPS = [
    [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
     2147483648, 137438953472, 2199023255552, 8796093022208],
    [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
    [8, 2097152, 8589934592, 549755813888],
    [16, 268435456, 17592186044416],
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
    8796093022208: (18, 36), 17592186044416: (7, 25),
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


def load_json(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def cycle_type(perm):
    n = len(perm)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            j = i
            k = 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                k += 1
            out.append(k)
    return tuple(sorted(out, reverse=True))


def order_of_ct(ct):
    o = 1
    for x in ct:
        o = o * x // gcd(o, x)
    return o


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def divisors(n):
    return [d for d in range(1, int(n ** 0.5) + 1) if n % d == 0
            for d in ((d,) if d * d == n else (d, n // d))]


def normalized_blocks(blocks):
    return sorted(sorted(v) for v in blocks)


def hist_to_str(counter):
    return {str(k): v for k, v in sorted(counter.items())}


def main():
    t0 = time.time()
    checks = {}
    failures = []

    def check(name, cond, detail=None):
        checks[name] = bool(cond)
        if not cond:
            failures.append({"check": name, "detail": detail})

    # ---------------------------------------------------------------- load
    iso = load_json("f2_isomorphism_classes.json")
    fs = load_json("field_spectrum.json")
    pm = load_json("class_power_map.json")
    f4_iso = load_json("f4_isomorphism_classes.json")
    f4_geo = load_json("f4_base_change_geometry.json")
    f8_geo = load_json("f8_base_change_geometry.json")
    f16_geo = load_json("f16_base_change_geometry.json")
    f128_geo = load_json("f128_base_change_geometry.json")
    q2_geo = load_json("q2_geometric_fingerprints.json")
    geo43 = load_json("f8796093022208_base_change_geometry.json")
    geo44 = load_json("f17592186044416_base_change_geometry.json")
    tower = load_json("tower_summary.json")
    geo = {}
    missing_geo = []
    for e in range(2, 45):
        q = QS[e - 1]
        try:
            geo[q] = load_json("f%d_base_change_geometry.json" % q)
        except FileNotFoundError:
            missing_geo.append(q)
    check("all_44_per_field_geometry_files_present_except_q2_derived",
          not missing_geo, missing_geo)

    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    coeffs = {o["rep"]: o["rep_coefficients"] for o in iso["orbits"]}
    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    A2 = sorted({cls_f2[r] for r in reps}, key=lambda s: int(s[1:]))

    check("36_reps_25_classes_18_A2_classes",
          len(reps) == 36 and len(labels) == 25 and len(A2) == 18,
          {"reps": len(reps), "labels": len(labels), "A2": len(A2)})

    # ------------------------------------------- independent W(E6) model
    tr0 = time.time()
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    check("w_e6_group_order_51840", len(group) == 51840, len(group))

    sig2lab = {}
    sig_unique = True
    for l in labels:
        ct = tuple(sorted(pc[l]["cycle_type_27"], reverse=True))
        sig = (pc[l]["trace"], ct)
        if sig in sig2lab:
            sig_unique = False
        sig2lab[sig] = l
        if order_of_ct(ct) != pc[l]["order"]:
            failures.append({"check": "field_spectrum_order_from_cycle_type",
                             "detail": {"class": l, "order": pc[l]["order"],
                                        "ct_order": order_of_ct(ct)}})
    check("25_unique_trace_cycle_type_signatures", sig_unique)
    check("field_spectrum_sizes_sum_51840",
          sum(pc[l]["size"] for l in labels) == 51840,
          sum(pc[l]["size"] for l in labels))

    lab_of_perm = {}
    literal_sizes = Counter()
    unknown_sigs = []
    for p in group:
        ct = cycle_type(p)
        lab = sig2lab.get((oracle.trace(p), ct))
        if lab is None:
            unknown_sigs.append((oracle.trace(p), ct))
            continue
        lab_of_perm[p] = lab
        literal_sizes[lab] += 1
    check("all_51840_elements_have_one_of_25_signatures",
          not unknown_sigs and len(lab_of_perm) == 51840,
          {"unknown": len(unknown_sigs), "classified": len(lab_of_perm)})
    check("literal_class_sizes_equal_field_spectrum",
          all(literal_sizes[l] == pc[l]["size"] for l in labels),
          {l: [literal_sizes[l], pc[l]["size"]] for l in labels
           if literal_sizes[l] != pc[l]["size"]})

    # representative per class (first in enumeration order)
    rep_of_class = {}
    for p in group:
        rep_of_class.setdefault(lab_of_perm[p], p)
    check("all_25_classes_occur", set(rep_of_class) == set(labels),
          sorted(set(labels) - set(rep_of_class)))
    check("identity_is_C1", lab_of_perm[ident] == "C1")

    # --------------------- literal g^1..g^44 for all 25 class reps
    tr1 = time.time()
    repmap = {e: {} for e in range(1, 45)}
    rep_perm_pow = {e: {} for e in range(1, 45)}
    order_formula_bad = []
    for l in labels:
        p = rep_of_class[l]
        cur = ident
        d = pc[l]["order"]
        for e in range(1, 45):
            cur = compose(p, cur)
            lab = lab_of_perm[cur]
            repmap[e][l] = lab
            rep_perm_pow[e][l] = cur
            if order_of_ct(cycle_type(cur)) != d // gcd(d, e):
                order_formula_bad.append((l, e))
    check("order_of_g_power_equals_d_over_gcd_for_all_25x44",
          not order_formula_bad, order_formula_bad[:10])
    reps_power_seconds = time.time() - tr1

    # --------- check class of g^e depends only on class for ALL 51840 x 44
    tr2 = time.time()
    dependence_mismatch = Counter()
    for p in group:
        lp = lab_of_perm[p]
        cur = ident
        for e in range(1, 45):
            cur = compose(p, cur)
            if lab_of_perm[cur] != repmap[e][lp]:
                dependence_mismatch[e] += 1
    check("class_g_power_depends_only_on_class_for_all_e1_44",
          not dependence_mismatch,
          {str(e): v for e, v in dependence_mismatch.items()})
    all_elements_seconds = time.time() - tr2

    check("class_power_map_json_equals_literal_k1_6",
          all(repmap[k][l] == pm["power"][str(k)][l]
              for k in range(1, 7) for l in labels),
          [(k, l) for k in range(1, 7) for l in labels
           if repmap[k][l] != pm["power"][str(k)][l]][:10])

    # ------------------------------------------------- g^43 rule checks
    k43 = {l: 43 % pc[l]["order"] for l in labels}
    check("43_mod_order_values_subset_0_1_3_7",
          set(k43.values()) == {0, 1, 3, 7},
          {l: k43[l] for l in labels})
    bad43 = []
    for l in labels:
        k = k43[l]
        d = pc[l]["order"]
        p = rep_of_class[l]
        if k == 0:
            if repmap[43][l] != "C1" or rep_perm_pow[43][l] != ident:
                bad43.append((l, "k0", repmap[43][l]))
        elif k == 1:
            if repmap[43][l] != l or rep_perm_pow[43][l] != p:
                bad43.append((l, "k1", repmap[43][l]))
        elif k == 3:
            if repmap[43][l] != repmap[3][l]:
                bad43.append((l, "k3", repmap[43][l], repmap[3][l]))
        elif k == 7:
            if repmap[43][l] != l or repmap[7][l] != l:
                bad43.append((l, "k7", repmap[43][l], repmap[7][l]))
        if pc[l]["order"] == d:
            pass
    check("g43_rule_k0_C1_k1_identity_k3_power3_k7_identity_class",
          not bad43, bad43[:10])
    check("g43_literal_class_map_equals_stored_rows_source_rule",
          all(repmap[43][l] == (pc[l]["order"] and
              ("C1" if k43[l] == 0 else
               l if k43[l] in (1, 7) else repmap[3][l]))
              for l in labels),
          {l: [repmap[43][l], k43[l]] for l in labels})

    # ------------------------------------------------- g^44 rule checks
    check("g22_class_equals_g2_class_all_25",
          all(repmap[22][l] == repmap[2][l] for l in labels),
          {l: [repmap[22][l], repmap[2][l]] for l in labels
           if repmap[22][l] != repmap[2][l]})
    check("g44_class_equals_g4_class_all_25",
          all(repmap[44][l] == repmap[4][l] for l in labels),
          {l: [repmap[44][l], repmap[4][l]] for l in labels
           if repmap[44][l] != repmap[4][l]})
    check("g44_class_equals_power2_twice_from_power_map",
          all(repmap[44][l] == pm["power"]["2"][pm["power"]["2"][l]]
              for l in labels),
          [(l, repmap[44][l], pm["power"]["2"][pm["power"]["2"][l]])
           for l in labels
           if repmap[44][l] != pm["power"]["2"][pm["power"]["2"][l]]])
    bad44 = []
    for l in labels:
        if rep_perm_pow[44][l] != compose(rep_perm_pow[22][l],
                                          rep_perm_pow[22][l]):
            bad44.append((l, "22squared"))
        cur = ident
        for _ in range(11):
            cur = compose(rep_perm_pow[4][l], cur)
        if rep_perm_pow[44][l] != cur:
            bad44.append((l, "4to11"))
    check("g44_exact_equals_g22_squared_and_g4_to_11", not bad44, bad44[:10])

    # ------------------------------------------------------- partitions
    BL = {}
    for e in range(1, 45):
        d = defaultdict(list)
        for r in reps:
            d[repmap[e][cls_f2[r]]].append(r)
        BL[e] = {k: sorted(v) for k, v in d.items()}

    def part(e):
        return normalized_blocks(BL[e].values())

    # compare every per-field stored partition with literal g^e partition
    partition_mismatch = []
    partition_size_mismatch = []
    for e in range(2, 45):
        q = QS[e - 1]
        d = geo[q]
        if q == 4:
            stored = {r["square_class"]: sorted(r["reps"])
                      for r in d["partition_by_square_class"]}
        else:
            fx = d["f%d_frobenius_classes" % q]
            stored = {k: sorted(v) for k, v in fx["class_to_reps"].items()}
            if fx.get("n") != len(BL[e]) or \
                    fx.get("sizes") != {k: len(v)
                                        for k, v in stored.items()}:
                partition_size_mismatch.append(q)
        if stored != BL[e]:
            partition_mismatch.append(q)
    check("all_43_stored_field_partitions_equal_literal_g_e",
          not partition_mismatch, partition_mismatch)
    check("all_stored_frob_class_n_and_sizes_consistent",
          not partition_size_mismatch, partition_size_mismatch)

    stored128 = {k: sorted(v) for k, v in
                 f128_geo["f128_frobenius_classes"]["class_to_reps"].items()}
    stored16 = {k: sorted(v) for k, v in
                f16_geo["f16_frobenius_classes"]["class_to_reps"].items()}
    check("stored_f128_partition_equals_literal_g7", stored128 == BL[7])
    check("stored_f16_partition_equals_literal_g4", stored16 == BL[4])
    check("f43_partition_equals_f128_partition",
          part(43) == part(7) == part(1),
          {"f43": len(BL[43]), "f128": len(BL[7]), "f2": len(BL[1])})
    check("f44_partition_equals_f16_partition",
          part(44) == part(4), {"f44": len(BL[44]), "f16": len(BL[4])})

    # pointwise class-map equalities (stronger than partition equality)
    f43_eq_f128_map = all(repmap[43][l] == repmap[7][l] for l in labels)
    f44_eq_f16_map = all(repmap[44][l] == repmap[4][l] for l in labels)
    f43_eq_f2_map = all(repmap[43][l] == l for l in labels)
    f128_eq_f2_map = all(repmap[7][l] == l for l in labels)
    check("literal_class_map_g43_equals_g7_all_25", f43_eq_f128_map,
          {l: [repmap[43][l], repmap[7][l]] for l in labels
           if repmap[43][l] != repmap[7][l]})
    check("literal_class_map_g44_equals_g4_all_25", f44_eq_f16_map,
          {l: [repmap[44][l], repmap[4][l]] for l in labels
           if repmap[44][l] != repmap[4][l]})
    check("g43_and_g7_class_maps_are_identity_on_all_25",
          f43_eq_f2_map and f128_eq_f2_map)
    check("g43_equals_f128_on_A2_and_both_identity_on_A2",
          all(repmap[43][l] == l and repmap[7][l] == l for l in A2))

    # ---------------------------------------- F4 closure for F44 bound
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

    f4_blocks_stored = [sorted(c["members"])
                        for c in f4_iso["f4_isomorphism_classes"]]
    for m in f4_blocks_stored:
        for x in m[1:]:
            union(m[0], x)
    comp_map = defaultdict(list)
    for r in reps:
        comp_map[find(r)].append(r)
    components = sorted([sorted(v) for v in comp_map.values()],
                        key=lambda v: (-len(v), v))
    check("f4_iso_closure_25_components_cover_36",
          len(components) == 25 and sum(len(c) for c in components) == 36,
          len(components))
    check("f4_closure_components_equal_f4_iso_classes",
          sorted(f4_blocks_stored) == sorted(components))

    def inside_one_block(block, mapping):
        hits = {mapping[r] for r in block if r in mapping}
        return len(hits) == 1

    rep_block44 = {r: k for k, v in BL[44].items() for r in v}
    rep_block4 = {r: k for k, v in BL[4].items() for r in v}
    rep_block2 = {r: k for k, v in BL[2].items() for r in v}
    check("each_f4_component_inside_one_f44_frobenius_class",
          all(inside_one_block(c, rep_block44) for c in components))
    check("each_f4_component_inside_one_f16_and_one_f4_frob_class",
          all(inside_one_block(c, rep_block4) and
              inside_one_block(c, rep_block2) for c in components))
    check("f44_blocks_are_unions_of_f4_components",
          all(inside_one_block(c, rep_block44) for c in components) and
          sorted(r for c in components for r in c) == sorted(reps))
    # refinement directions subfield containment guarantees
    rep_block4b = {r: k for k, v in BL[4].items() for r in v}
    rep_block44b = {r: k for k, v in BL[44].items() for r in v}
    rep_block16_from_e4 = rep_block4b
    # Larger field -> more isomorphisms -> coarser partition; a subfield's
    # blocks refine the extension's blocks.  F16 subset F44, F4 subset F16.
    check("f16_partition_refines_f44_partition_by_containment",
          all(inside_one_block(v, rep_block44b)
              for v in BL[4].values()))
    check("f4_partition_refines_f16_partition_by_containment",
          all(inside_one_block(v, rep_block4) for v in BL[2].values()))

    stored44_closure = sorted(
        sorted(c) for c in
        geo44["isomorphism_closure"]["components"])
    check("stored_f44_closure_components_equal_f4_iso_components",
          stored44_closure == sorted(components))
    check("stored_f44_closure_each_component_inside_one_class_flag_true",
          geo44["isomorphism_closure"]["each_component_inside_one_f44"
          ] if False else
          geo44["isomorphism_closure"][
              "each_component_inside_one_f17592186044416_frobenius_class"]
          is True)

    # -------------------------------------------- F8796093022208 rows
    rows43 = {r["rep"]: r for r in geo43["rows"]}
    bad_rows43 = []
    line_formula_bad43 = []
    for r in reps:
        c = cls_f2[r]
        c43 = repmap[43][c]
        t = pc[c43]["trace"]
        pts = BASE43 + Q43 * t
        ctf = tuple(sorted(pc[c43]["cycle_type_27"], reverse=True))
        line_direct = ctf.count(1)
        cc = Counter(pc[c]["cycle_type_27"])
        line_formula = cc.get(1, 0) + 43 * cc.get(43, 0)
        if line_direct != line_formula:
            line_formula_bad43.append((r, line_direct, line_formula))
        row = rows43.get(r, {})
        exp = {"class_f2": c, "class_f8796093022208": c43, "t43": t,
               "n_points_f8796093022208": pts,
               "n_lines_f8796093022208": line_direct}
        for k, v in exp.items():
            if row.get(k) != v:
                bad_rows43.append({"rep": r, "field": k,
                                   "stored": row.get(k), "expected": v})
    check("f43_all_36_rows_match_literal_power_map", not bad_rows43,
          bad_rows43[:10])
    check("f43_line_count_equals_fixed_lines_of_g43_and_c1_formula",
          not line_formula_bad43, line_formula_bad43[:10])

    sizes43 = {k: len(v) for k, v in BL[43].items()}
    pts_hist43 = Counter(r["n_points_f8796093022208"]
                         for r in geo43["rows"])
    lines_hist43 = Counter(r["n_lines_f8796093022208"]
                           for r in geo43["rows"])
    orbits43 = sorted(r for r in reps
                      if rows43[r].get("n_lines_f8796093022208") == 27)
    check("f43_class_sizes_equal_claim", sizes43 == EXPECTED_SIZES_43,
          {"got": sizes43})
    check("f43_point_histogram_equal_claim",
          hist_to_str(pts_hist43) ==
          {str(k): v for k, v in sorted(EXPECTED_POINT_HIST_43.items())},
          hist_to_str(pts_hist43))
    check("f43_line_histogram_equal_claim",
          hist_to_str(lines_hist43) ==
          {str(k): v for k, v in sorted(EXPECTED_LINE_HIST_43.items())},
          hist_to_str(lines_hist43))
    check("f43_no_27_line_orbit", not orbits43, orbits43)
    check("f43_n_frobenius_classes_18", len(BL[43]) == 18, len(BL[43]))
    check("f43_summary_and_checks_consistent",
          geo43["summary"].get("t43_values") == EXPECTED_T43 and
          geo43["summary"].get("min_points") == min(pts_hist43) and
          geo43["summary"].get("max_points") == max(pts_hist43) and
          geo43["summary"].get("n_orbits_with_27_f8796093022208_lines") == 0
          and geo43["summary"].get(
              "orbits_with_27_f8796093022208_lines") == [] and
          geo43["summary"].get(
              "lower_bound_f8796093022208_classes") == 18 and
          geo43["summary"].get(
              "upper_bound_f8796093022208_classes") == 36,
          geo43["summary"])
    check("f43_partition_equals_f128_flag_true",
          geo43.get("partition_equals_f128") is True)
    check("f43_frob_class_block_equals_literal",
          {k: sorted(v) for k, v in
           geo43["f8796093022208_frobenius_classes"][
               "class_to_reps"].items()} == BL[43] and
          geo43["f8796093022208_frobenius_classes"]["n"] == 18 and
          geo43["f8796093022208_frobenius_classes"]["sizes"] == sizes43)
    check("f43_point_histogram_equals_stored_and_formula",
          hist_to_str(pts_hist43) == geo43["point_count_histogram"])
    check("f43_line_histogram_equals_stored",
          hist_to_str(lines_hist43) == geo43["line_count_histogram"])
    b43 = geo43["bounds_f8796093022208_classes"]
    check("f43_bounds_block_18_36_and_statement",
          b43.get("lower") == 18 and b43.get("upper") == 36 and
          b43.get("statement") == EXPECTED_STMT_43,
          b43)
    check("f43_checks_block_all_true", all(geo43["checks"].values()) and
          len(geo43["checks"]) == 3, geo43["checks"])

    # ------------------------------------------- F17592186044416 rows
    rows44 = {r["rep"]: r for r in geo44["rows"]}
    bad_rows44 = []
    line_formula_bad44 = []
    for r in reps:
        c = cls_f2[r]
        c44 = repmap[44][c]
        t = pc[c44]["trace"]
        pts = BASE44 + Q44 * t
        ctf = tuple(sorted(pc[c44]["cycle_type_27"], reverse=True))
        line_direct = ctf.count(1)
        cc = Counter(pc[c]["cycle_type_27"])
        line_formula = sum(d * cc.get(d, 0)
                           for d in (1, 2, 4, 11, 22, 44))
        if line_direct != line_formula:
            line_formula_bad44.append((r, line_direct, line_formula))
        row = rows44.get(r, {})
        exp = {"class_f2": c, "class_f17592186044416": c44, "t44": t,
               "n_points_f17592186044416": pts,
               "n_lines_f17592186044416": line_direct}
        for k, v in exp.items():
            if row.get(k) != v:
                bad_rows44.append({"rep": r, "field": k,
                                   "stored": row.get(k), "expected": v})
    check("f44_all_36_rows_match_literal_power_map", not bad_rows44,
          bad_rows44[:10])
    check("f44_line_count_equals_fixed_lines_of_g44_and_divisor_formula",
          not line_formula_bad44, line_formula_bad44[:10])

    sizes44 = {k: len(v) for k, v in BL[44].items()}
    pts_hist44 = Counter(r["n_points_f17592186044416"]
                         for r in geo44["rows"])
    lines_hist44 = Counter(r["n_lines_f17592186044416"]
                           for r in geo44["rows"])
    orbits44 = sorted(r for r in reps
                      if rows44[r].get("n_lines_f17592186044416") == 27)
    check("f44_class_sizes_equal_claim", sizes44 == EXPECTED_SIZES_44,
          {"got": sizes44})
    check("f44_point_histogram_equal_claim",
          hist_to_str(pts_hist44) ==
          {str(k): v for k, v in sorted(EXPECTED_POINT_HIST_44.items())},
          hist_to_str(pts_hist44))
    check("f44_line_histogram_equal_claim",
          hist_to_str(lines_hist44) ==
          {str(k): v for k, v in sorted(EXPECTED_LINE_HIST_44.items())},
          hist_to_str(lines_hist44))
    check("f44_27_line_orbits_equal_claim", orbits44 == EXPECTED_ORBITS_44,
          orbits44)
    check("f44_n_frobenius_classes_7", len(BL[44]) == 7, len(BL[44]))
    check("f44_summary_and_checks_consistent",
          geo44["summary"].get("t44_values") == EXPECTED_T44 and
          geo44["summary"].get("min_points") == min(pts_hist44) and
          geo44["summary"].get("max_points") == max(pts_hist44) and
          geo44["summary"].get("n_orbits_with_27_f17592186044416_lines")
          == 5 and
          geo44["summary"].get(
              "orbits_with_27_f17592186044416_lines") ==
          EXPECTED_ORBITS_44 and
          geo44["summary"].get(
              "lower_bound_f17592186044416_classes") == 7 and
          geo44["summary"].get(
              "upper_bound_f17592186044416_classes") == 25,
          geo44["summary"])
    check("f44_frob_class_block_equals_literal",
          {k: sorted(v) for k, v in
           geo44["f17592186044416_frobenius_classes"][
               "class_to_reps"].items()} == BL[44] and
          geo44["f17592186044416_frobenius_classes"]["n"] == 7 and
          geo44["f17592186044416_frobenius_classes"]["sizes"] == sizes44)
    check("f44_point_histogram_equals_stored_and_formula",
          hist_to_str(pts_hist44) == geo44["point_count_histogram"])
    check("f44_line_histogram_equals_stored",
          hist_to_str(lines_hist44) == geo44["line_count_histogram"])
    b44 = geo44["bounds_f17592186044416_classes"]
    check("f44_bounds_block_7_25_and_statement",
          b44.get("lower") == 7 and b44.get("upper") == 25 and
          b44.get("statement") == EXPECTED_STMT_44,
          b44)
    check("f44_closure_block_25_components_and_bounds",
          geo44["isomorphism_closure"].get("n_components") == 25 and
          geo44["isomorphism_closure"].get(
              "each_component_inside_one_f17592186044416_frobenius_class")
          is True and
          geo44["summary"].get("upper_bound_f17592186044416_classes") == 25)
    check("f44_checks_block_all_true", all(geo44["checks"].values()) and
          len(geo44["checks"]) == 3, geo44["checks"])

    # ------------------------------------------ 44-row tower summary
    tower_rows = {r["q"]: r for r in tower["rows"]}
    check("tower_q_values_44_and_rows_44",
          len(tower["q_values"]) == 44 and
          tower["q_values"] == QS and len(tower["rows"]) == 44 and
          len(tower_rows) == 44)
    tower_bad = []
    field_bounds_bad = []
    for e, q in enumerate(QS, 1):
        blocks = BL[e]
        nf = len(blocks)
        sizes = {str(k): v for k, v in
                 sorted(Counter(len(v) for v in blocks.values()).items())}
        ts = sorted({pc[repmap[e][cls_f2[r]]]["trace"] for r in reps})
        n27 = len(blocks.get("C1", []))
        exp = {
            "q": q, "degree": e, "n_frobenius_classes": nf,
            "n_27_line_orbits": n27, "t_values": ts,
            "min_points": q * q + 1 + q * min(ts),
            "max_points": q * q + 1 + q * max(ts),
            "partition_sizes": sizes,
            "invariants_complete": INVARIANTS.get(q),
            "aut": AUT.get(q),
        }
        if q in ISO_EXACT:
            exp["n_iso_classes_lower"] = ISO_EXACT[q]
            exp["n_iso_classes_upper"] = ISO_EXACT[q]
            exp["iso_classes_exact"] = True
        else:
            lo, hi = BOUNDS[q]
            exp["n_iso_classes_lower"] = lo
            exp["n_iso_classes_upper"] = hi
            exp["iso_classes_exact"] = False
            if lo != nf:
                tower_bad.append({"q": q, "field": "lower!=nf",
                                  "lower": lo, "nf": nf})
        row = tower_rows.get(q, {})
        for k, v in exp.items():
            if row.get(k) != v:
                tower_bad.append({"q": q, "field": k,
                                  "stored": row.get(k), "expected": v})
        # per-field stored bounds are consistent with literal block count
        if q in geo and q >= 128:
            d = geo[q]
            if q == 128:
                lower = d["summary"]["lower_bound_f128_classes"]
                upper = BOUNDS[q][1]
            else:
                b = d.get("bounds_f%d_classes" % q, {})
                lower, upper = b.get("lower"), b.get("upper")
            if lower != nf or upper != BOUNDS[q][1]:
                field_bounds_bad.append(
                    {"q": q, "lower": lower, "nf": nf,
                     "upper": upper, "expected_upper": BOUNDS[q][1]})
    check("all_44_tower_rows_equal_independent_recomputation",
          not tower_bad, tower_bad[:20])
    check("per_field_stored_bounds_consistent_with_literal_and_table",
          not field_bounds_bad, field_bounds_bad[:10])

    # same-partition groups from our literal partitions
    sigs = {}
    for e, q in enumerate(QS, 1):
        s = frozenset(frozenset(b) for b in BL[e].values())
        sigs.setdefault(s, []).append(q)
    indep_groups = sorted([sorted(v) for v in sigs.values() if len(v) > 1])
    tower_groups = sorted([sorted(g) for g in tower["same_partition_groups"]])
    check("tower_same_partition_groups_equal_independent_groups",
          tower_groups == indep_groups, {"stored": tower_groups})
    check("tower_same_partition_groups_equal_Round42_claim",
          tower_groups == sorted([sorted(g) for g in EXPECTED_GROUPS]))
    check("updated_group1_contains_F43_and_group_for_F128",
          8796093022208 in next(g for g in indep_groups if 128 in g) and
          len(next(g for g in indep_groups if 128 in g)) == 12)
    check("updated_group4_contains_F16_F2_28_F44",
          sorted(next(g for g in indep_groups if 16 in g)) ==
          [16, 268435456, 17592186044416])
    check("all_44_fields_partitioned_into_groups_or_singletons",
          sum(len(g) for g in indep_groups) +
          sum(1 for s, v in sigs.items() if len(v) == 1) == 44,
          {"grouped": sum(len(g) for g in indep_groups),
           "singletons": sum(1 for s, v in sigs.items() if len(v) == 1)})

    # -------------------- stored F16 / F128 / F4 / F8 row checks
    def check_geometry_rows(label, rows, emap, cls_key, pts_key,
                            lines_key, q):
        bad = []
        for r in rows:
            c = cls_f2[r["rep"]]
            ce = emap[c]
            t = pc[ce]["trace"]
            ctg = Counter(pc[c]["cycle_type_27"])
            formula = sum(d * ctg.get(d, 0) for d in ctg if q.bit_length() - 1 >= 0
                          and (q.bit_length() - 1) % d == 0)
            cte = tuple(sorted(pc[ce]["cycle_type_27"], reverse=True))
            exp = {"class_f2": c, cls_key: ce,
                   pts_key: q * q + 1 + q * t,
                   lines_key: cte.count(1)}
            for k, v in exp.items():
                if r.get(k) != v:
                    bad.append({"label": label, "rep": r["rep"], "field": k,
                                "stored": r.get(k), "expected": v})
            if cte.count(1) != formula:
                bad.append({"label": label, "rep": r["rep"],
                            "line_formula": formula,
                            "fixed_lines": cte.count(1)})
        return bad

    f16_bad = check_geometry_rows("F16", f16_geo["rows"], repmap[4],
                                  "class_f16", "n_points_f16",
                                  "n_lines_f16", 16)
    f128_bad = check_geometry_rows("F128", f128_geo["rows"], repmap[7],
                                   "class_f128", "n_points_f128",
                                   "n_lines_f128", 128)
    check("f16_stored_rows_match_literal_g4_map_and_formulas",
          not f16_bad, f16_bad[:10])
    check("f128_stored_rows_match_literal_g7_map_and_formulas",
          not f128_bad, f128_bad[:10])

    # ------------------------------------------------- small-q sanity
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
        mod = 0b111 if q == 4 else 0b1011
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
          sorted(coeffs) == reps and
          all(len(coeffs[r]) == 20 for r in reps))
    small_rows = {
        2: ({int(r["rep"]): r for r in q2_geo["rows"]},
            "n_points", "n_lines", "class", 1),
        4: ({int(r["rep"]): r for r in f4_geo["rows"]},
            "n_points_f4", "n_lines_f4", "square_class_f4", 2),
        8: ({int(r["rep"]): r for r in f8_geo["rows"]},
            "n_points_f8", "n_lines_f8", "class_f8", 3),
    }
    small_q = {}
    all_small_ok = True
    for q, (rm, pk, lk, ck, e) in small_rows.items():
        td = time.time()
        counts = direct_point_counts(q)
        bad = []
        for r in reps:
            c = cls_f2[r]
            ce = repmap[e][c]
            t = pc[ce]["trace"]
            expected = q * q + 1 + q * t
            cte = tuple(sorted(pc[ce]["cycle_type_27"], reverse=True))
            lit_lines = cte.count(1)
            cc = Counter(pc[c]["cycle_type_27"])
            formula_lines = sum(d * cc.get(d, 0) for d in cc if e % d == 0)
            if (counts[r] != expected or rm[r][pk] != counts[r] or
                    rm[r][ck] != ce or rm[r][lk] != lit_lines or
                    rm[r][lk] != formula_lines):
                bad.append({"rep": r, "direct": counts[r],
                            "formula": expected,
                            "stored_points": rm[r][pk],
                            "stored_class": rm[r][ck],
                            "expected_class": ce,
                            "stored_lines": rm[r][lk],
                            "literal_lines": lit_lines,
                            "line_formula": formula_lines})
        ok = not bad
        all_small_ok = all_small_ok and ok
        small_q[str(q)] = {
            "q": q, "log2_q": e,
            "points_enumerated": (q ** 4 - 1) // (q - 1),
            "direct_point_histogram": hist_to_str(Counter(counts.values())),
            "all_36_equal_formula_and_stored_rows": ok,
            "bad": bad[:6],
            "seconds": round(time.time() - td, 3),
        }
    check("small_q_direct_F2_F4_F8_all_36_point_and_line_counts_match",
          all_small_ok, {q: small_q[q]["bad"] for q in small_q
                         if small_q[q]["bad"]})

    # --------------------------------------- subfield / class-map checks
    d43 = divisors(43)
    d44 = divisors(44)
    check("43_is_prime_and_divisors_1_43", is_prime(43) and d43 == [1, 43],
          d43)
    check("divisors_of_44_are_1_2_4_11_22_44",
          sorted(d44) == [1, 2, 4, 11, 22, 44], sorted(d44))
    check("degree_checks_8_16_18_28_do_not_divide_44",
          all(44 % d != 0 for d in (8, 16, 18, 28)) and
          all(43 % d != 0 for d in (7, 8, 16, 18, 22, 28)))
    check("claimed_subfields_F4_F2048_F4194304_genuine_and_F16_too",
          (44 % 2 == 0 and 44 % 11 == 0 and 44 % 22 == 0 and
           44 % 4 == 0))
    check("tower_fields_that_are_subfields_of_F43_and_F44",
          [Q for Q in QS if 43 % (Q.bit_length() - 1) == 0] == [2, Q43] and
          [Q for Q in QS if 44 % (Q.bit_length() - 1) == 0] ==
          [2, 4, 16, 2048, 4194304, Q44],
          {"F43": [Q for Q in QS if 43 % (Q.bit_length() - 1) == 0],
           "F44": [Q for Q in QS if 44 % (Q.bit_length() - 1) == 0]})
    # F44 vs F16: genuine containment F16 subset F44; equality is class-map
    check("F16_subfield_of_F44_is_genuine_4_divides_44",
          44 % 4 == 0 and Q44 in [Q for Q in QS
                                   if 44 % (Q.bit_length() - 1) == 0])
    check("F44_equals_F16_partition_is_class_map_coincidence",
          f44_eq_f16_map and part(44) == part(4) and
          len(BL[4]) == 7 and len(BL[1]) == 18)
    check("F43_equals_F128_partition_is_class_map_coincidence",
          f43_eq_f128_map and part(43) == part(7) and
          not (43 % 7 == 0 or 7 % 43 == 0) and len(BL[43]) == 18)
    check("F16_partition_refines_F44_partition_with_equality",
          all(inside_one_block(v, rep_block44b)
              for v in BL[4].values()) and part(44) == part(4))
    check("F44_partition_equal_to_F16_not_F4_only",
          part(44) == part(4) and part(44) != part(2) and len(BL[2]) == 10)

    # --------------------------------------------------------- result
    # literal class-map evidence
    literal_43 = {l: repmap[43][l] for l in labels}
    literal_44 = {l: repmap[44][l] for l in labels}
    literal_7 = {l: repmap[7][l] for l in labels}
    literal_4 = {l: repmap[4][l] for l in labels}

    concerns = [
        "Subfield notation: the claim writes 'F4 (4|44)'.  F4 = F_{2^2} has "
        "degree 2, so the correct criterion for F4 is 2|44 (true); 4|44 is "
        "the criterion for F16, which is also a genuine subfield of F44.  "
        "The subfields of F44 among the tower are F2, F4, F16, F2048, "
        "F4194304, F44 (degrees 1,2,4,11,22,44).  The claimed F4/F2048/"
        "F4194304 are genuine but the list is not exhaustive (F16 omitted; "
        "F16 is needed for the partition comparison).  The degree checks "
        "8,16,18,28 NOT dividing 44 are correct: F_{2^8}=F256, F_{2^16}="
        "F65536, F_{2^18}=F262144, F_{2^28} are NOT subfields of F44.  But "
        "note q=16 means F_{2^4}, and F16 IS a subfield.  No computation "
        "or stored number is affected.",
        "F44=F16 partition equality: verified as a literal class-map "
        "identity, not merely from subfield persistence.  F16 subset F44 "
        "(4|44) only forces the F44 partition to refine the F16 partition; "
        "equality is stronger and holds because literal class(g^44)=class(g^4) "
        "for ALL 25 W(E6) classes (and class(g^22)=class(g^2) for all 25).  "
        "Note the F16 partition (7 blocks) is genuinely coarser than the "
        "F4 partition (10) and F2 partition (18); F44 reproduces F16, not "
        "F4.  Similarly F43=F128 partition is coincidence: 7 does not divide "
        "43 and 43 does not divide 7 (no subfield relation), and literal "
        "class(g^43)=class(g^7)=class(g) on all 25 classes; it also equals "
        "the F2 partition (18 blocks).  The shared-partition group "
        "[16,268435456,17592186044416] also contains F_{2^28}, which is "
        "not a subfield of F44 (28 does not divide 44), so subfield "
        "containment is not the organising principle.",
        "Point counts for q=2^43 (~7.7e25) and q=2^44 (~3.1e26) are "
        "formula-based (#X=q^2+1+q*t with literal W(E6) traces), not direct "
        "enumeration; direct point evaluation was done only for q=2,4,8.  "
        "Line counts and histograms were checked both from literal fixed "
        "lines of g^43/g^44 and from the divisor formulas.",
        "Bounds are not tight: F43 lower 18 = literal Frobenius blocks, "
        "upper 36 = trivial F2-isomorphism bound (43 prime, only F2 proper "
        "subfield); F44 lower 7 = literal Frobenius blocks, upper 25 = "
        "F4-isomorphism closure (verified from f4_isomorphism_classes; "
        "F4 subset F44).  No F2048/F4194304 isomorphism-class enumeration "
        "is available; the closure upper bound uses only F4.",
        "Minor wording: the F44 closure_of string says 'F4194304=F4 "
        "partition'.  Verified true for the Frobenius partition (both q=4 "
        "and q=4194304 are in the same 10-block partition group), but this "
        "is a partition equality, not an isomorphism-class equality; the "
        "25-component upper bound rests on F4 closure alone and is valid.",
    ]

    elapsed = time.time() - t0
    agreement = not failures
    info = {
        "w_e6": {
            "group_order": len(group),
            "n_classes": len(labels),
            "class_sizes_match_field_spectrum": all(
                literal_sizes[l] == pc[l]["size"] for l in labels),
            "literal_class_counts": {l: literal_sizes[l] for l in labels},
            "seconds_enumeration_and_signatures": round(tr1 - tr0, 3),
            "seconds_reps_powers_1_44": round(reps_power_seconds, 3),
            "seconds_all_51840_x_44_class_dependence":
                round(all_elements_seconds, 3),
            "power_dependence_mismatches": {
                str(e): v for e, v in dependence_mismatch.items()},
        },
        "f8796093022208": {
            "q": Q43, "q_is_2_pow": 43,
            "class_sizes": sizes43,
            "point_count_histogram": hist_to_str(pts_hist43),
            "line_count_histogram": hist_to_str(lines_hist43),
            "t43_values": sorted({pc[repmap[43][cls_f2[r]]]["trace"]
                                  for r in reps}),
            "orbits_with_27_lines": orbits43,
            "n_frobenius_classes": len(BL[43]),
            "partition_equals_f128": part(43) == part(7),
            "partition_equals_f2": part(43) == part(1),
            "lower_bound": 18, "upper_bound": 36,
            "bounds_statement": EXPECTED_STMT_43,
            "literal_class_map_all25": literal_43,
            "class_map_equals_f128_all25": f43_eq_f128_map,
            "rows_mismatches": len(bad_rows43),
        },
        "f17592186044416": {
            "q": Q44, "q_is_2_pow": 44,
            "class_sizes": sizes44,
            "point_count_histogram": hist_to_str(pts_hist44),
            "line_count_histogram": hist_to_str(lines_hist44),
            "t44_values": sorted({pc[repmap[44][cls_f2[r]]]["trace"]
                                  for r in reps}),
            "orbits_with_27_lines": orbits44,
            "n_frobenius_classes": len(BL[44]),
            "partition_equals_f16": part(44) == part(4),
            "partition_equals_f2": part(44) == part(1),
            "lower_bound": 7, "upper_bound": 25,
            "bounds_statement": EXPECTED_STMT_44,
            "closure_n_components": len(components),
            "closure_equals_f4_iso_classes": True,
            "literal_class_map_all25": literal_44,
            "class_map_equals_f16_all25": f44_eq_f16_map,
            "rows_mismatches": len(bad_rows44),
        },
        "partitions": {
            "field_partition_mismatches": partition_mismatch,
            "f128_stored_matches_literal_g7": stored128 == BL[7],
            "f16_stored_matches_literal_g4": stored16 == BL[4],
            "f43_blocks": part(43),
            "f128_blocks": part(7),
            "f44_blocks": part(44),
            "f16_blocks": part(4),
            "f4_block_count": len(BL[2]),
            "f2_block_count": len(BL[1]),
            "literal_g43_map_all25": literal_43,
            "literal_g44_map_all25": literal_44,
            "literal_g7_map_all25": literal_7,
            "literal_g4_map_all25": literal_4,
        },
        "closure": {
            "n_components": len(components),
            "components": components,
            "f44_partition_blocks": {k: v for k, v in BL[44].items()},
            "each_component_inside_one_f44_class": all(
                inside_one_block(c, rep_block44) for c in components),
            "f4_components_inside_one_f16_class": all(
                inside_one_block(c, rep_block4) for c in components),
            "f16_partition_refines_f4": all(
                inside_one_block(v, rep_block2)
                for v in BL[4].values()),
        },
        "tower_summary": {
            "n_rows": len(tower["rows"]),
            "same_partition_groups": indep_groups,
            "same_partition_groups_equal_stored":
                tower_groups == indep_groups,
            "groups_total_fields": sum(len(g) for g in indep_groups),
            "singleton_fields": [q for s, v in sigs.items() if len(v) == 1
                                 for q in v],
            "rows_mismatches": len(tower_bad),
            "field_bounds_mismatches": field_bounds_bad,
        },
        "small_q": small_q,
        "subfield": {
            "divisors_43": d43, "divisors_44": sorted(d44),
            "tower_subfields_F43": [Q for Q in QS
                                    if 43 % (Q.bit_length() - 1) == 0],
            "tower_subfields_F44": [Q for Q in QS
                                    if 44 % (Q.bit_length() - 1) == 0],
            "8_16_18_28_do_not_divide_44": all(
                44 % d != 0 for d in (8, 16, 18, 28)),
            "7_does_not_divide_43": 43 % 7 != 0,
            "F16_is_subfield_of_F44": 44 % 4 == 0,
            "F44_F16_partition_is_pointwise_class_map_identity":
                f44_eq_f16_map,
            "F43_F128_partition_is_pointwise_class_map_identity":
                f43_eq_f128_map,
            "F44_F16_class_map_identity_on_all_25": f44_eq_f16_map,
            "F43_F128_class_map_identity_on_all_25": f43_eq_f128_map,
        },
    }
    out = {
        "verifier": os.path.basename(__file__),
        "subject": "Round-42 independent verification: F8796093022208 and "
                   "F17592186044416 base changes (K2991), 44-field "
                   "tower_summary (K2977)",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "checks": checks,
        "failures": failures,
        "discrepancies": [],
        "concerns": concerns,
        "elapsed_seconds": round(elapsed, 3),
        "info": info,
    }
    out_path = os.path.join(
        OUT, "verify_f8796093022208_f17592186044416_geometry.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("agreement:", agreement, "checks:", len(checks),
          "passed:", sum(1 for v in checks.values() if v),
          "elapsed:", round(elapsed, 2))
    if failures:
        for f in failures[:20]:
            print("FAIL:", f["check"], str(f["detail"])[:500])
    print("F43 sizes:", sizes43)
    print("F43 orbits27:", orbits43)
    print("F44 sizes:", sizes44)
    print("F44 orbits27:", orbits44)
    print("tower groups:", indep_groups)
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
