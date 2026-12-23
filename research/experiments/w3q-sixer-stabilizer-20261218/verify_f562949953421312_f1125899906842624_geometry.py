"""Independent verification of the F_{2^49} and F_{2^50} base changes (K2994)
and of the extended 50-field tower summary (K2977).

What is recomputed independently of f562949953421312_f1125899906842624_census.py
and tower_summary.py:

  * W(E6): fresh 51840-element enumeration (e6.enumerate_group), TraceOracle,
    27-line permutation cycle types, class-size buckets via the
    (order, trace, cycle type) key, closure under conjugation by the
    generators, literal repeated powers g^k for k = 1..50 for all 25 classes
    (including literal g^49 and g^50), and for ALL 51840 elements literal
    g^49, g^50 by binary exponentiation; classes, traces and fixed-line counts
    are compared with the claims.
  * F49 and F50 Frobenius partitions / class maps / t-values / point and line
    histograms / 27-line orbits / bounds, plus equality of the F49 partition
    with F128's and of the F50 partition with F1024's.
  * The line formula (fixed 27-lines of g^k = sum_{l|k} l*c_l) is checked for
    all 25 classes and k=1..50; the point formula #X = q^2+1+q*tr(g|Pic) is
    checked by DIRECT evaluation of the 36 cubic forms at every point of
    PG(3,q) for q = 2,4,8,16,32 (all 36 reps), and against the stored
    small-q geometry; then used at k=49,50 with the literal group traces.
  * Subfields of F_{2^49} and F_{2^50}: explicit GF(2) polynomial arithmetic
    (Rabin irreducibility, gcd(x^(2^d)-x, f)), for degrees 7,10,25,49,50.
  * F4/F32/F1024 isomorphism closure: recomputed from raw class lists;
    24 components; containment in one F50-Frobenius class; bounds 9 <= N <= 24.
  * All 50 rows of output/tower_summary.json: class labels from literal g^d
    (d = log2 q), partitions, t-values, point/line formulas, min/max, iso
    bounds, invariants, Aut, and the updated same-partition groups.

Writes only output/verify_f562949953421312_f1125899906842624_geometry.json.
Run:  uv run --locked python verify_f562949953421312_f1125899906842624_geometry.py
"""
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
if R131 not in sys.path:
    sys.path.insert(0, R131)
import e6  # noqa: E402

Q49 = 562949953421312
Q50 = 1125899906842624

CHECKS = []
FAILED = []


def check(name, ok, detail=None):
    ok = bool(ok)
    rec = {"name": name, "ok": ok}
    if detail is not None:
        rec["detail"] = detail
    CHECKS.append(rec)
    if not ok:
        FAILED.append(name)
    return ok


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# GF(2)[x] arithmetic in integers (independent of any field module)
# ---------------------------------------------------------------------------
def poly_mul_mod(a, b, f, n):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if (a >> n) & 1:
            a ^= f
    return r


def poly_mod(a, b):
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        a ^= b << (a.bit_length() - 1 - db)
    return a


def poly_gcd(a, b):
    while b:
        a, b = b, poly_mod(a, b)
    return a


def frob_x(d, f, n):
    """x^(2^d) mod f, by d squarings."""
    x = 2
    for _ in range(d):
        x = poly_mul_mod(x, x, f, n)
    return x


def prime_divisors(n):
    out = []
    d = 2
    m = n
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def is_irreducible(f, n):
    """Rabin irreducibility test over GF(2); f monic of degree n."""
    if f.bit_length() != n + 1 or not (f & 1):
        return False
    if frob_x(n, f, n) != 2:
        return False
    for p in prime_divisors(n):
        h = frob_x(n // p, f, n)
        if poly_gcd(h ^ 2, f) != 1:
            return False
    return True


def find_irreducible(n):
    # try trinomials x^n + x^k + 1 first, then general odd candidates
    for k in range(1, n // 2 + 1):
        f = (1 << n) | (1 << k) | 1
        if is_irreducible(f, n):
            return f
    base = 1 << n
    for f in range(base | 1, base + 200000, 2):
        if is_irreducible(f, n):
            return f
    raise RuntimeError("no irreducible polynomial of degree %d found" % n)


def poly_str(f, n):
    terms = []
    for i in range(n, -1, -1):
        if (f >> i) & 1:
            terms.append("x^%d" % i if i > 1 else ("x" if i == 1 else "1"))
    return " + ".join(terms)


def poly_mul_plain(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


class GF2k(object):
    """Small GF(2^k) with log/exp tables from an independently found modulus."""

    def __init__(self, k):
        self.k = k
        self.q = 1 << k
        if k == 1:
            self.mod = 3
            self.gen = 1
            self.order = 1
            self.exp = [1]
            self.log = [None, 0]
            return
        self.mod = find_irreducible(k)
        q = self.q
        gen = None
        for cand in range(2, q):
            x = 1
            for i in range(1, q):
                x = poly_mul_mod(x, cand, self.mod, k)
                if x == 1:
                    if i == q - 1:
                        gen = cand
                    break
            if gen is not None:
                break
        if gen is None:
            raise RuntimeError("no primitive element in GF(2^%d)" % k)
        self.gen = gen
        self.order = q - 1
        exp = [1]
        while len(exp) < q - 1:
            exp.append(poly_mul_mod(exp[-1], gen, self.mod, k))
        self.exp = exp
        log = [None] * q
        for i, v in enumerate(exp):
            log[v] = i
        self.log = log

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[(self.log[a] + self.log[b]) % self.order]


def pg3_points(q):
    pts = []
    for b in range(q):
        for c in range(q):
            for d in range(q):
                pts.append((1, b, c, d))
    for c in range(q):
        for d in range(q):
            pts.append((0, 1, c, d))
    for d in range(q):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    return pts


def monomial_value(pt, exps, gf):
    s = 0
    for x, e in zip(pt, exps):
        if e:
            if x == 0:
                return 0
            s += e * gf.log[x]
    return gf.exp[s % gf.order]


def direct_point_counts(gf, masks, mono):
    """#X(F_q) by evaluating every cubic monomial at every point of PG(3,q)."""
    q = gf.q
    pts = pg3_points(q)
    bit_lists = [[i for i in range(len(mono)) if (mask >> i) & 1] for mask in masks]
    counts = [0] * len(masks)
    for pt in pts:
        mons = [monomial_value(pt, exps, gf) for exps in mono]
        for k, bits in enumerate(bit_lists):
            v = 0
            for i in bits:
                v ^= mons[i]
            if v == 0:
                counts[k] += 1
    return counts, len(pts)


# ---------------------------------------------------------------------------
# W(E6) helpers
# ---------------------------------------------------------------------------
def comp(a, b):
    """(a o b)(i) = a[b[i]]."""
    return tuple(a[b[i]] for i in range(27))


IDENT = tuple(range(27))


def perm_inv(p):
    q = [0] * 27
    for i, v in enumerate(p):
        q[v] = i
    return tuple(q)


def cycle_type(p):
    seen = [False] * 27
    out = []
    for i in range(27):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            out.append(l)
    return tuple(sorted(out, reverse=True))


def elem_order(ct):
    o = 1
    for x in ct:
        o = o * x // math.gcd(o, x)
    return o


def perm_pow(p, k):
    res, base = IDENT, p
    while k:
        if k & 1:
            res = comp(res, base)
        base = comp(base, base)
        k >>= 1
    return res


def fixed_points(p):
    return sum(1 for i in range(27) if p[i] == i)


def partition_of(mapping):
    g = defaultdict(list)
    for rep, lab in mapping.items():
        g[lab].append(rep)
    return {lab: sorted(v) for lab, v in g.items()}


def block_set(part):
    return frozenset(frozenset(v) for v in part.values())


def dlog2(q):
    d = q.bit_length() - 1
    assert (1 << d) == q
    return d


def divisors(q):
    return [d for d in range(1, q + 1) if q % d == 0]


# ---------------------------------------------------------------------------
def main():
    iso = load("f2_isomorphism_classes.json")
    fs = load("field_spectrum.json")
    pm = load("class_power_map.json")
    f128 = load("f128_base_change_geometry.json")
    f1024 = load("f1024_base_change_geometry.json")
    f4 = load("f4_isomorphism_classes.json")
    f32 = load("f32_isomorphism_classes.json")
    claim49 = load("f562949953421312_base_change_geometry.json")
    claim50 = load("f1125899906842624_base_change_geometry.json")
    tower = load("tower_summary.json")

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    assert len(labels) == 25
    reps = sorted(o["rep"] for o in iso["orbits"])
    rep_cls = {o["rep"]: o["class"] for o in iso["orbits"]}
    assert len(reps) == 36 and len(set(reps)) == 36

    check("inputs_shape_25_classes_36_reps",
          len(labels) == 25 and len(reps) == 36 and
          set(rep_cls.values()) <= set(labels) and
          sum(pc[c]["size"] for c in labels) == 51840,
          {"n_classes": len(labels), "n_reps": len(reps),
           "sum_class_sizes": sum(pc[c]["size"] for c in labels)})

    # =====================================================================
    # 1. W(E6) group: enumeration, class buckets, literal powers
    # =====================================================================
    t_group = time.time()
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    check("W_E6_enumerated_order_51840",
          len(group) == 51840 and len(set(group)) == 51840,
          {"n": len(group)})

    key_to_label = {}
    for c in labels:
        r = pc[c]
        key = (r["order"], r["trace"],
               tuple(sorted(r["cycle_type_27"], reverse=True)))
        assert key not in key_to_label
        key_to_label[key] = c
    check("field_spectrum_25_unique_order_trace_cycletype_keys",
          len(key_to_label) == 25)

    elem_label = {}
    buckets = Counter()
    unknown = 0
    for p in group:
        ct = cycle_type(p)
        lab = key_to_label.get((elem_order(ct), oracle.trace(p), ct))
        if lab is None:
            unknown += 1
        else:
            elem_label[p] = lab
            buckets[lab] += 1
    check("every_group_element_has_a_class", unknown == 0, {"unknown": unknown})
    size_mismatch = {c: [buckets[c], pc[c]["size"]] for c in labels
                     if buckets[c] != pc[c]["size"]}
    check("group_class_sizes_equal_field_spectrum_sizes",
          not size_mismatch, size_mismatch or "all 25 match")
    check("all_25_classes_occur", set(buckets) == set(labels))

    # each (order, trace, cycle type) bucket is closed under conjugation by
    # the group generators (and the sizes match) => it is a single class.
    gens = e6.generators()
    gen_invs = [perm_inv(g) for g in gens]
    bad_conj = 0
    for p, lab in elem_label.items():
        for g, gi in zip(gens, gen_invs):
            if elem_label[comp(comp(g, p), gi)] != lab:
                bad_conj += 1
    check("class_buckets_closed_under_generator_conjugation", bad_conj == 0,
          {"bad_edges": bad_conj})

    rep_elem = {}
    for p in group:
        rep_elem.setdefault(elem_label[p], p)
    check("one_representative_per_class", len(rep_elem) == 25)

    # literal repeated powers g^k, k=1..50, for all 25 classes
    pow_lab_seq = {}
    trace_seq = {}
    class49 = {}
    class50 = {}
    k49_set, k50_set = set(), set()
    pow_map_bad = []
    trace_cycle_bad = []
    fixed_formula_bad = []
    order_bad = []
    script_formula_bad = []
    class49_info, class50_info = {}, {}

    for c in labels:
        p = rep_elem[c]
        d = pc[c]["order"]
        cc = Counter(pc[c]["cycle_type_27"])
        cur = IDENT
        labs, trs, cts, fxs = [], [], [], []
        for k in range(1, 51):
            cur = comp(cur, p)  # literal repeated composition: cur = g^k
            labs.append(elem_label[cur])
            trs.append(oracle.trace(cur))
            cts.append(cycle_type(cur))
            fxs.append(fixed_points(cur))
        pow_lab_seq[c] = {k: labs[k - 1] for k in range(1, 51)}
        trace_seq[c] = {k: trs[k - 1] for k in range(1, 51)}
        for k in range(1, 7):
            if labs[k - 1] != pm["power"][str(k)][c]:
                pow_map_bad.append([c, k, labs[k - 1], pm["power"][str(k)][c]])
        for k in range(1, 51):
            tgt = pc[labs[k - 1]]
            if (trs[k - 1] != tgt["trace"] or
                    cts[k - 1] != tuple(sorted(tgt["cycle_type_27"], reverse=True))):
                trace_cycle_bad.append([c, k, labs[k - 1]])
            # fixed 27-lines of g^k = sum over cycles whose length divides k
            if fxs[k - 1] != sum(l for l in pc[c]["cycle_type_27"] if k % l == 0):
                fixed_formula_bad.append([c, k])
            # ord(g^k) = ord(g)/gcd(ord(g),k)
            if elem_order(cts[k - 1]) != d // math.gcd(d, k):
                order_bad.append([c, k])

        # formula claimed by the census script
        kk = 49 % d
        k49_set.add(kk)
        if kk == 0:
            s49 = "C1"
        elif kk == 9:
            s49 = pm["power"]["3"][pm["power"]["3"][c]]
        else:
            s49 = pm["power"][str(kk)][c]
        class49[c] = labs[48]
        if s49 != labs[48] or pm["power"]["3"][pm["power"]["3"][c]] != labs[8]:
            script_formula_bad.append(["49", c, s49, labs[48]])
        kk = 50 % d
        k50_set.add(kk)
        s50 = "C1" if kk == 0 else pm["power"][str(kk)][c]
        class50[c] = labs[49]
        if s50 != labs[49]:
            script_formula_bad.append(["50", c, s50, labs[49]])

        class49_info[c] = {
            "order": d, "k49": 49 % d, "class_g49": labs[48],
            "trace_g49": trs[48], "cycle_type_g49": list(cts[48]),
            "order_g49": elem_order(cts[48]),
            "class_claimed_trace": pc[labs[48]]["trace"],
            "target_cycle_type_matches":
                cts[48] == tuple(sorted(pc[labs[48]]["cycle_type_27"],
                                        reverse=True)),
            "fixed_lines_g49": fxs[48],
            "formula_lines_g49": sum(l for l in pc[c]["cycle_type_27"]
                                     if 49 % l == 0),
            "class_g9_via_power3": pm["power"]["3"][pm["power"]["3"][c]],
        }
        class50_info[c] = {
            "order": d, "k50": 50 % d, "class_g50": labs[49],
            "trace_g50": trs[49], "cycle_type_g50": list(cts[49]),
            "order_g50": elem_order(cts[49]),
            "class_claimed_trace": pc[labs[49]]["trace"],
            "target_cycle_type_matches":
                cts[49] == tuple(sorted(pc[labs[49]]["cycle_type_27"],
                                        reverse=True)),
            "fixed_lines_g50": fxs[49],
            "formula_lines_g50": sum(l for l in pc[c]["cycle_type_27"]
                                     if 50 % l == 0),
        }

    check("power_map_json_k1_6_matches_literal_powers", not pow_map_bad,
          pow_map_bad[:10] or "25 classes x k=1..6 match")
    check("literal_gk_trace_and_cycletype_match_target_class_k1_50",
          not trace_cycle_bad, trace_cycle_bad[:10] or "25x50 match")
    check("literal_gk_fixed_lines_equal_sum_l_dividing_k_l_c_l_k1_50",
          not fixed_formula_bad, fixed_formula_bad[:10] or "25x50 match")
    check("literal_gk_order_equals_d_over_gcd(d,k)_k1_50", not order_bad,
          order_bad[:10] or "25x50 match")
    check("census_class_formulas_for_g49_and_g50_match_literal",
          not script_formula_bad, script_formula_bad[:10] or "all 25 classes")
    check("k49_values_are_0_1_4_9", k49_set == {0, 1, 4, 9}, sorted(k49_set))
    check("k50_values_are_0_2_5", k50_set == {0, 2, 5}, sorted(k50_set))
    check("no_class_order_divisible_by_7",
          all(pc[c]["order"] % 7 != 0 for c in labels),
          sorted(set(pc[c]["order"] for c in labels)))
    check("all_orders_equal_lcm_of_cycle_type",
          all(pc[c]["order"] == elem_order(tuple(sorted(pc[c]["cycle_type_27"],
                                                        reverse=True)))
              for c in labels))

    # all 51840 elements: literal g^49 and g^50 by binary exponentiation
    bad49_class = bad50_class = bad49_trace = bad50_trace = 0
    bad49_lines = bad50_lines = 0
    for p in group:
        lab = elem_label[p]
        ct_src = pc[lab]["cycle_type_27"]
        p49 = perm_pow(p, 49)
        p50 = comp(p, p49)  # g^50 = g * g^49
        if elem_label[p49] != class49[lab]:
            bad49_class += 1
        if elem_label[p50] != class50[lab]:
            bad50_class += 1
        if oracle.trace(p49) != pc[class49[lab]]["trace"]:
            bad49_trace += 1
        if oracle.trace(p50) != pc[class50[lab]]["trace"]:
            bad50_trace += 1
        if fixed_points(p49) != sum(l for l in ct_src if 49 % l == 0):
            bad49_lines += 1
        if fixed_points(p50) != sum(l for l in ct_src if 50 % l == 0):
            bad50_lines += 1
    check("literal_g49_class_on_all_51840_elements", bad49_class == 0,
          {"bad": bad49_class})
    check("literal_g50_class_on_all_51840_elements", bad50_class == 0,
          {"bad": bad50_class})
    check("literal_g49_trace_on_all_51840_elements", bad49_trace == 0,
          {"bad": bad49_trace})
    check("literal_g50_trace_on_all_51840_elements", bad50_trace == 0,
          {"bad": bad50_trace})
    check("literal_g49_fixed_lines_on_all_51840_elements", bad49_lines == 0,
          {"bad": bad49_lines})
    check("literal_g50_fixed_lines_on_all_51840_elements", bad50_lines == 0,
          {"bad": bad50_lines})

    group_seconds = round(time.time() - t_group, 2)

    # =====================================================================
    # 2. Load per-field data for the whole 50-field tower
    # =====================================================================
    QS = [1 << d for d in range(1, 51)]
    field_rows = {}
    field_meta = {}
    field_json = {}
    for q in QS:
        j = load("q2_geometric_fingerprints.json" if q == 2
                 else "f%d_base_change_geometry.json" % q)
        field_json[q] = j
        if q == 2:
            ck, pk, lk = "class", "n_points", "n_lines"
        elif q == 4:
            ck, pk, lk = "square_class_f4", "n_points_f4", "n_lines_f4"
        else:
            ck, pk, lk = ("class_f%d" % q, "n_points_f%d" % q,
                          "n_lines_f%d" % q)
        rr = {r["rep"]: r for r in j["rows"]}
        field_rows[q] = rr
        field_meta[q] = (ck, pk, lk)
    check("per_field_geometry_rows_cover_all_36_reps_all_50_fields",
          all(len(field_rows[q]) == 36 and set(field_rows[q]) == set(reps)
              for q in QS))

    # =====================================================================
    # 3. F_{2^49} claim
    # =====================================================================
    claim_rows49 = {r["rep"]: r for r in claim49["rows"]}
    check("f49_claim_rows_cover_36_reps",
          len(claim49["rows"]) == 36 and sorted(claim_rows49) == reps)
    row_fields49 = ("class_f2", "class_f562949953421312", "t49",
                    "n_points_f562949953421312", "n_lines_f562949953421312")
    rows49_mismatch = []
    rows49_re = {}
    for r in reps:
        c2 = rep_cls[r]
        c49 = class49[c2]
        t49 = trace_seq[c2][49]
        npts = Q49 * Q49 + 1 + Q49 * t49
        nl = sum(l for l in pc[c2]["cycle_type_27"] if 49 % l == 0)
        rec = {"rep": r, "class_f2": c2, "class_f562949953421312": c49,
               "t49": t49, "n_points_f562949953421312": npts,
               "n_lines_f562949953421312": nl}
        rows49_re[r] = rec
        cr = claim_rows49.get(r, {})
        if set(cr) != set(row_fields49) | {"rep"}:
            rows49_mismatch.append([r, "keys", sorted(cr)])
            continue
        for k in row_fields49:
            if cr.get(k) != rec[k]:
                rows49_mismatch.append([r, k, cr.get(k), rec[k]])
    check("f49_claim_rows_exact_match_recomputed", not rows49_mismatch,
          rows49_mismatch[:10] or "36 rows x 5 fields match")

    by49 = partition_of({r: rows49_re[r]["class_f562949953421312"]
                         for r in reps})
    part49_claim = {k: sorted(v) for k, v in
                    claim49["f562949953421312_frobenius_classes"]
                    ["class_to_reps"].items()}
    part128 = {k: sorted(v) for k, v in
               f128["f128_frobenius_classes"]["class_to_reps"].items()}
    sizes49 = {k: len(v) for k, v in by49.items()}
    expected_sizes49 = {"C11": 1, "C12": 1, "C13": 4, "C14": 2, "C15": 2,
                        "C16": 1, "C17": 1, "C18": 2, "C19": 1, "C20": 6,
                        "C21": 1, "C22": 2, "C23": 2, "C24": 2, "C25": 2,
                        "C6": 1, "C7": 3, "C8": 2}
    check("f49_18_frobenius_classes_sizes_match_claim_and_expected",
          len(by49) == 18 and sizes49 == expected_sizes49 and
          claim49["f562949953421312_frobenius_classes"]["sizes"]
          == expected_sizes49 and
          claim49["f562949953421312_frobenius_classes"]["n"] == 18,
          sizes49)
    check("f49_claim_class_to_reps_matches_recomputed",
          part49_claim == by49)
    check("f49_partition_equals_f128_partition",
          block_set(by49) == block_set(part128) and
          claim49["partition_equals_f128"] is True and
          claim49["checks"]["partition_equals_f128"] is True,
          {"n_f49": len(by49), "n_f128": len(part128)})
    check("f49_sizes_equal_f128_sizes", sizes49 ==
          f128["f128_frobenius_classes"]["sizes"])

    f128_rows = {r["rep"]: r for r in f128["rows"]}
    f128_label_bad = []
    f128_formula_bad = []
    for r in reps:
        c2 = rep_cls[r]
        fr = f128_rows[r]
        t7 = trace_seq[c2][7]
        if (fr["class_f128"] != class49[c2] or
                fr["class_f128"] != claim_rows49[r]["class_f562949953421312"] or
                fr["class_f2"] != c2):
            f128_label_bad.append(r)
        exp_pts = (1 << 14) + 1 + 128 * t7
        exp_lines = sum(l for l in pc[c2]["cycle_type_27"] if 7 % l == 0)
        if (fr["t7"] != t7 or fr["n_points_f128"] != exp_pts or
                fr["n_lines_f128"] != exp_lines):
            f128_formula_bad.append(r)
    check("f49_label_map_equals_f128_label_map_all_36", not f128_label_bad,
          f128_label_bad[:10])
    check("f128_rows_t7_points_lines_match_literal_group_all_36",
          not f128_formula_bad, f128_formula_bad[:10] or "36 rows match")

    pt_hist49 = {str(k): v for k, v in
                 sorted(Counter(v["n_points_f562949953421312"]
                                for v in rows49_re.values()).items())}
    ln_hist49 = {str(k): v for k, v in
                 sorted(Counter(v["n_lines_f562949953421312"]
                                for v in rows49_re.values()).items())}
    expected_pt_hist49 = {
        "316912650057056224474268958721": 1,
        "316912650057056787424222380033": 3,
        "316912650057057350374175801345": 8,
        "316912650057057913324129222657": 11,
        "316912650057058476274082643969": 9,
        "316912650057059039224036065281": 2,
        "316912650057059602173989486593": 1,
        "316912650057060165123942907905": 1}
    expected_ln_hist49 = {"0": 14, "1": 11, "2": 2, "3": 5, "5": 2,
                          "9": 1, "15": 1}
    check("f49_point_histogram_matches_claim_and_expected",
          claim49["point_count_histogram"] == pt_hist49 == expected_pt_hist49,
          pt_hist49)
    check("f49_line_histogram_matches_claim_and_expected",
          claim49["line_count_histogram"] == ln_hist49 == expected_ln_hist49,
          ln_hist49)
    t49_set = sorted({v["t49"] for v in rows49_re.values()})
    orbs27_49 = sorted(v["rep"] for v in rows49_re.values()
                       if v["n_lines_f562949953421312"] == 27)
    check("f49_t_values_claim_and_minmax",
          t49_set == claim49["summary"]["t49_values"] ==
          [-2, -1, 0, 1, 2, 3, 4, 5] and
          claim49["summary"]["min_points"] ==
          min(v["n_points_f562949953421312"] for v in rows49_re.values()) and
          claim49["summary"]["max_points"] ==
          max(v["n_points_f562949953421312"] for v in rows49_re.values()),
          t49_set)
    check("f49_no_27_line_orbits",
          orbs27_49 == [] and
          claim49["summary"]["orbits_with_27_f562949953421312_lines"] == [] and
          claim49["summary"]["n_orbits_with_27_f562949953421312_lines"] == 0 and
          all(v["n_lines_f562949953421312"] != 27
              for v in rows49_re.values()) and
          all(class49[c2] != "C1" for c2 in set(rep_cls.values())))
    check("f49_bounds_fields_and_summary_18_36",
          claim49["bounds_f562949953421312_classes"]["lower"] == 18 and
          claim49["bounds_f562949953421312_classes"]["upper"] == 36 and
          claim49["summary"]["lower_bound_f562949953421312_classes"] == 18 and
          claim49["summary"]["upper_bound_f562949953421312_classes"] == 36 and
          claim49["n_f2_orbits"] == 36 and claim49["q_from"] == 2 and
          claim49["q_to"] == Q49 and
          all(claim49["checks"].values()))
    check("f49_bounds_hold_18_le_N_le_36",
          18 == len(by49) <= 36 and len(by49) == 18)
    # upper bound 36: 36 F2-isomorphism classes can only merge over F49
    check("f49_upper_bound_36_trivial_from_36_F2_isomorphism_classes",
          len(reps) == 36)
    # every order has no factor 7, so fixed 27-lines of g^49 = c1(g)
    no7 = all(pc[c]["order"] % 7 != 0 for c in labels)
    c1_ok = all(
        sum(1 for l in pc[c]["cycle_type_27"] if l == 1) ==
        sum(l for l in pc[c]["cycle_type_27"] if 49 % l == 0) and
        Counter(pc[c]["cycle_type_27"]).get(7, 0) == 0 and
        Counter(pc[c]["cycle_type_27"]).get(49, 0) == 0
        for c in labels)
    check("f49_line_formula_collapses_to_c1_no_7_or_49_cycles",
          no7 and c1_ok)
    check("f49_c1_not_present_in_A2",
          "C1" not in set(rep_cls.values()) and pc["C1"]["P_at_2"] == 0)

    # =====================================================================
    # 4. F_{2^50} claim
    # =====================================================================
    claim_rows50 = {r["rep"]: r for r in claim50["rows"]}
    check("f50_claim_rows_cover_36_reps",
          len(claim50["rows"]) == 36 and sorted(claim_rows50) == reps)
    row_fields50 = ("class_f2", "class_f1125899906842624", "t50",
                    "n_points_f1125899906842624",
                    "n_lines_f1125899906842624")
    rows50_mismatch = []
    rows50_re = {}
    for r in reps:
        c2 = rep_cls[r]
        c50 = class50[c2]
        t50 = trace_seq[c2][50]
        npts = Q50 * Q50 + 1 + Q50 * t50
        nl = sum(l for l in pc[c2]["cycle_type_27"] if 50 % l == 0)
        rec = {"rep": r, "class_f2": c2,
               "class_f1125899906842624": c50, "t50": t50,
               "n_points_f1125899906842624": npts,
               "n_lines_f1125899906842624": nl}
        rows50_re[r] = rec
        cr = claim_rows50.get(r, {})
        if set(cr) != set(row_fields50) | {"rep"}:
            rows50_mismatch.append([r, "keys", sorted(cr)])
            continue
        for k in row_fields50:
            if cr.get(k) != rec[k]:
                rows50_mismatch.append([r, k, cr.get(k), rec[k]])
    check("f50_claim_rows_exact_match_recomputed", not rows50_mismatch,
          rows50_mismatch[:10] or "36 rows x 5 fields match")

    by50 = partition_of({r: rows50_re[r]["class_f1125899906842624"]
                         for r in reps})
    part50_claim = {k: sorted(v) for k, v in
                    claim50["f1125899906842624_frobenius_classes"]
                    ["class_to_reps"].items()}
    part1024 = {k: sorted(v) for k, v in
                f1024["f1024_frobenius_classes"]["class_to_reps"].items()}
    sizes50 = {k: len(v) for k, v in by50.items()}
    expected_sizes50 = {"C1": 6, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                        "C9": 4, "C11": 2, "C12": 4, "C14": 2}
    check("f50_9_frobenius_classes_sizes_match_claim_and_expected",
          len(by50) == 9 and sizes50 == expected_sizes50 and
          claim50["f1125899906842624_frobenius_classes"]["sizes"]
          == expected_sizes50 and
          claim50["f1125899906842624_frobenius_classes"]["n"] == 9,
          sizes50)
    check("f50_claim_class_to_reps_matches_recomputed",
          part50_claim == by50)
    check("f50_partition_equals_f1024_partition",
          block_set(by50) == block_set(part1024) and
          claim50["partition_equals_f1024"] is True and
          claim50["checks"]["partition_equals_f1024"] is True,
          {"n_f50": len(by50), "n_f1024": len(part1024)})
    check("f50_sizes_equal_f1024_sizes", sizes50 ==
          f1024["f1024_frobenius_classes"]["sizes"])

    f1024_rows = {r["rep"]: r for r in f1024["rows"]}
    f1024_label_bad = []
    f1024_formula_bad = []
    for r in reps:
        c2 = rep_cls[r]
        fr = f1024_rows[r]
        t10 = trace_seq[c2][10]
        if (fr["class_f1024"] != class50[c2] or
                fr["class_f1024"] != claim_rows50[r]["class_f1125899906842624"] or
                fr["class_f2"] != c2):
            f1024_label_bad.append(r)
        exp_pts = 1024 * 1024 + 1 + 1024 * t10
        exp_lines = sum(l for l in pc[c2]["cycle_type_27"] if 10 % l == 0)
        if (fr["t10"] != t10 or fr["n_points_f1024"] != exp_pts or
                fr["n_lines_f1024"] != exp_lines):
            f1024_formula_bad.append(r)
    check("f50_label_map_equals_f1024_label_map_all_36", not f1024_label_bad,
          f1024_label_bad[:10])
    check("f1024_rows_t10_points_lines_match_literal_group_all_36",
          not f1024_formula_bad, f1024_formula_bad[:10] or "36 rows match")

    pt_hist50 = {str(k): v for k, v in
                 sorted(Counter(v["n_points_f1125899906842624"]
                                for v in rows50_re.values()).items())}
    ln_hist50 = {str(k): v for k, v in
                 sorted(Counter(v["n_lines_f1125899906842624"]
                                for v in rows50_re.values()).items())}
    expected_pt_hist50 = {
        "1267650600228227149696889520129": 2,
        "1267650600228229401496703205377": 2,
        "1267650600228230527396610048001": 6,
        "1267650600228231653296516890625": 4,
        "1267650600228232779196423733249": 9,
        "1267650600228233905096330575873": 7,
        "1267650600228237282796051103745": 6}
    expected_ln_hist50 = {"0": 12, "1": 2, "3": 6, "7": 3, "9": 7, "27": 6}
    check("f50_point_histogram_matches_claim_and_expected",
          claim50["point_count_histogram"] == pt_hist50 == expected_pt_hist50,
          pt_hist50)
    check("f50_line_histogram_matches_claim_and_expected",
          claim50["line_count_histogram"] == ln_hist50 == expected_ln_hist50,
          ln_hist50)
    t50_set = sorted({v["t50"] for v in rows50_re.values()})
    orbs27_50 = sorted(v["rep"] for v in rows50_re.values()
                       if v["n_lines_f1125899906842624"] == 27)
    check("f50_t_values_claim_and_minmax",
          t50_set == claim50["summary"]["t50_values"] ==
          [-2, 0, 1, 2, 3, 4, 7] and
          claim50["summary"]["min_points"] ==
          min(v["n_points_f1125899906842624"] for v in rows50_re.values()) and
          claim50["summary"]["max_points"] ==
          max(v["n_points_f1125899906842624"] for v in rows50_re.values()),
          t50_set)
    check("f50_27_line_orbits_match_claim_and_C1_class",
          orbs27_50 == [66880, 66881, 69936, 70162, 73248, 73250] and
          orbs27_50 == sorted(by50["C1"]) and
          claim50["summary"]["orbits_with_27_f1125899906842624_lines"] ==
          orbs27_50 and
          claim50["summary"]["n_orbits_with_27_f1125899906842624_lines"] == 6,
          orbs27_50)
    check("f50_line_formula_c1_plus_2c2_plus_5c5_plus_10c10_plus_25c25_plus_50c50",
          all(sum(l for l in pc[c]["cycle_type_27"] if 50 % l == 0)
              == (Counter(pc[c]["cycle_type_27"]).get(1, 0) +
                  2 * Counter(pc[c]["cycle_type_27"]).get(2, 0) +
                  5 * Counter(pc[c]["cycle_type_27"]).get(5, 0) +
                  10 * Counter(pc[c]["cycle_type_27"]).get(10, 0) +
                  25 * Counter(pc[c]["cycle_type_27"]).get(25, 0) +
                  50 * Counter(pc[c]["cycle_type_27"]).get(50, 0))
              for c in labels) and
          all(Counter(pc[c]["cycle_type_27"]).get(25, 0) == 0 and
              Counter(pc[c]["cycle_type_27"]).get(50, 0) == 0
              for c in labels))

    # =====================================================================
    # 5. Closure (F4, F32, F1024) and F50 bounds
    # =====================================================================
    f4_classes = [sorted(c["members"])
                  for c in f4["f4_isomorphism_classes"]]
    f32_classes = [sorted(m) for m in f32["isomorphism_classes"]]
    f1024_comps = [sorted(m) for m in
                   f1024["isomorphism_closure"]["components"]]

    def components_from(classes):
        idx = {r: i for i, r in enumerate(reps)}
        par = list(range(36))

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        for m in classes:
            for x in m[1:]:
                a, b = find(idx[m[0]]), find(idx[x])
                if a != b:
                    par[a] = b
        g = defaultdict(list)
        for r in reps:
            g[find(idx[r])].append(r)
        return sorted([sorted(v) for v in g.values()],
                      key=lambda v: (-len(v), v))

    check("f4_isomorphism_classes_partition_36_reps_into_25",
          sorted(x for m in f4_classes for x in m) == reps and
          len(f4_classes) == 25)
    check("f32_isomorphism_classes_partition_36_reps_into_35",
          sorted(x for m in f32_classes for x in m) == reps and
          len(f32_classes) == 35)
    check("f1024_closure_components_partition_36_reps_into_24",
          sorted(x for m in f1024_comps for x in m) == reps and
          len(f1024_comps) == 24)

    union4 = components_from(f4_classes)
    union32 = components_from(f32_classes)
    union432 = components_from(f4_classes + f32_classes)
    union_all = components_from(f4_classes + f32_classes + f1024_comps)
    check("closure_F4_alone_25_F32_alone_35",
          len(union4) == 25 and len(union32) == 35,
          {"F4": len(union4), "F32": len(union32)})
    check("union_F4_F32_closure_has_24_components",
          len(union432) == 24,
          {"n": len(union432),
           "sizes": sorted([len(c) for c in union432], reverse=True)})
    check("union_equals_f1024_closure_and_including_f1024_adds_nothing",
          union432 == f1024_comps and union_all == f1024_comps)
    check("each_f4_class_inside_some_f1024_closure_component",
          all(any(set(m) <= set(c) for c in f1024_comps)
              for m in f4_classes))
    check("each_f32_class_inside_some_f1024_closure_component",
          all(any(set(m) <= set(c) for c in f1024_comps)
              for m in f32_classes))

    comp_class_ok = True
    comp_class_bad = []
    for c in union432:
        labs = {class50[rep_cls[r]] for r in c}
        if len(labs) != 1:
            comp_class_ok = False
            comp_class_bad.append([c, sorted(labs)])
    check("each_closure_component_inside_one_F50_frobenius_class",
          comp_class_ok, comp_class_bad[:5] or "all 24 inside one class")
    check("closure_for_f50_is_strictly_inside_lower_bound_upper_bound_relation",
          len(by50) == 9 and len(union432) == 24 and 9 <= 24)

    claim_comps = [sorted(x) for x in
                   claim50["isomorphism_closure"]["components"]]
    check("f50_claim_closure_components_match_recomputed",
          claim_comps == union432 and
          claim50["isomorphism_closure"]["n_components"] == 24 and
          claim50["isomorphism_closure"]
          ["each_component_inside_one_f1125899906842624_frobenius_class"]
          is True)
    check("f50_bounds_fields_and_summary_9_24",
          claim50["bounds_f1125899906842624_classes"]["lower"] == 9 and
          claim50["bounds_f1125899906842624_classes"]["upper"] == 24 and
          claim50["summary"]["lower_bound_f1125899906842624_classes"] == 9 and
          claim50["summary"]["upper_bound_f1125899906842624_classes"] == 24 and
          claim50["n_f2_orbits"] == 36 and claim50["q_from"] == 2 and
          claim50["q_to"] == Q50 and
          all(claim50["checks"].values()))
    check("f50_bounds_hold_9_le_N_le_24",
          9 == len(by50) <= 24 and len(by50) == len(by50) and
          all(len({class50[rep_cls[r]] for r in c}) == 1
              for c in union432))

    # =====================================================================
    # 6. Subfields via explicit GF(2) polynomial arithmetic
    # =====================================================================
    # F_{2^d} embeds in F_{2^n} iff the irreducible g_d of degree d splits
    # over F_{2^n}, i.e. X^(2^n) = X in GF(2)[X]/(g_d).
    irr_cache = {}

    def irr_of(d):
        if d not in irr_cache:
            irr_cache[d] = 3 if d == 1 else find_irreducible(d)
        return irr_cache[d]

    def embeds_in(n, d):
        g = irr_of(d)
        x = poly_mod(2, g)
        v = x
        for _ in range(n):
            v = poly_mul_mod(v, v, g, d)
        return v == x

    subfields = {}
    for n in (7, 10, 25, 49, 50):
        f = find_irreducible(n)
        irr = is_irreducible(f, n)
        order_ok = frob_x(n, f, n) == 2
        proper_ok = all(frob_x(d, f, n) != 2 for d in divisors(n) if d < n)
        emb = {d: embeds_in(n, d) for d in range(1, 51)}
        mismatch = [d for d in range(1, 51) if emb[d] != (n % d == 0)]
        contained = [d for d in range(1, 51) if emb[d]]
        subfields[n] = {
            "modulus_int": f, "modulus_poly": poly_str(f, n),
            "irreducible_rabin": irr,
            "frobenius_order_n_on_x": order_ok and proper_ok,
            "embedding_test": "X^(2^n)=X in GF(2)[X]/(g_d); "
                              "g_d independently found irreducible degree-d modulus",
            "embedding_mismatches_d1_50": mismatch,
            "contained_tower_degrees_d1_50": contained,
            "contained_proper_tower_degrees": [d for d in contained if d < n],
            "divisors_of_n": divisors(n),
        }
    check("irreducible_moduli_for_7_10_25_49_50_verified_rabin",
          all(subfields[n]["irreducible_rabin"] and
              subfields[n]["frobenius_order_n_on_x"] for n in subfields))
    check("explicit_embedding_matches_d_divides_n_all_d1_50_all_n",
          all(not subfields[n]["embedding_mismatches_d1_50"]
              for n in subfields))
    check("F49_subfields_among_tower_are_F2_F128_F49_only",
          subfields[49]["contained_tower_degrees_d1_50"] == [1, 7, 49])
    check("F49_contains_F128_7_divides_49",
          subfields[49]["contained_tower_degrees_d1_50"].count(7) == 1 and
          49 % 7 == 0 and subfields[7]["contained_tower_degrees_d1_50"]
          == [1, 7])
    check("F50_subfields_among_tower_are_F2_F4_F32_F1024_F33554432_F50",
          subfields[50]["contained_tower_degrees_d1_50"]
          == [1, 2, 5, 10, 25, 50])
    check("F50_contains_F4_F32_F1024_F33554432",
          all(d in subfields[50]["contained_tower_degrees_d1_50"]
              for d in (2, 5, 10, 25)))
    check("F1024_contains_F4_and_F32_not_F8_F16_F128",
          subfields[10]["contained_tower_degrees_d1_50"]
          == [1, 2, 5, 10] and
          all(d not in subfields[10]["contained_tower_degrees_d1_50"]
              for d in (3, 4, 7, 8)))
    check("F33554432_contains_F32_5_divides_25",
          subfields[25]["contained_tower_degrees_d1_50"] == [1, 5, 25])
    check("closure_soundness_all_iso_fields_F4_F32_F1024_F33554432_embed_in_F50",
          all(d in subfields[50]["contained_tower_degrees_d1_50"]
              for d in (2, 5, 10, 25)))

    # =====================================================================
    # 7. Small-q sanity: direct PG(3,q) counts vs formula and geometry
    # =====================================================================
    mono = [(a, b, c, d) for a in range(4) for b in range(4)
            for c in range(4) for d in range(4) if a + b + c + d == 3]
    byrep_iso = {o["rep"]: o for o in iso["orbits"]}
    masks = [sum(b << i for i, b in enumerate(byrep_iso[r]["rep_coefficients"]))
             for r in reps]
    small_q = {}
    small_point_bad = []
    small_geom_bad = []
    for k in range(1, 6):
        q = 1 << k
        gf = GF2k(k)
        counts, npts = direct_point_counts(gf, masks, mono)
        mism = []
        for i, r in enumerate(reps):
            c2 = rep_cls[r]
            expected = q * q + 1 + q * trace_seq[c2][k]
            if counts[i] != expected:
                mism.append([r, counts[i], expected])
        small_point_bad.extend(mism)
        # compare with stored geometry point and line counts
        ck, pk, lk = field_meta[q]
        rows = field_rows[q]
        gbad = []
        for r in reps:
            # literal fixed lines of p^k (class representative)
            p = rep_elem[rep_cls[r]]
            cur = IDENT
            for _ in range(k):
                cur = comp(cur, p)
            fx = fixed_points(cur)
            if (rows[r][pk] != counts[reps.index(r)] or
                    rows[r][lk] != fx):
                gbad.append(r)
        small_geom_bad.extend([[q, x] for x in gbad])
        small_q[str(q)] = {
            "k": k, "q": q, "n_points_pg3": npts,
            "point_histogram": {str(v): c for v, c in
                                sorted(Counter(counts).items())},
            "n_point_formula_mismatch": len(mism),
            "n_geometry_mismatch": len(gbad),
            "gf_modulus_int": gf.mod,
            "gf_generator": gf.gen,
        }
    check("direct_PG3q_point_counts_equal_q2_plus_1_plus_q_trace_gk_q2_to_32",
          not small_point_bad, small_point_bad[:10] or "36x5 match")
    check("direct_counts_and_literal_fixed_lines_match_geometry_q2_to_32",
          not small_geom_bad, small_geom_bad[:10] or "36x5 point+line match")

    # =====================================================================
    # 8. Full 50-field tower summary verification
    # =====================================================================
    check("tower_has_50_rows_and_q_values",
          len(tower["rows"]) == 50 and tower["q_values"] == QS and
          [r["q"] for r in tower["rows"]] == QS)
    tower_rows = {r["q"]: r for r in tower["rows"]}

    part_q = {}
    stored_part_bad = []
    line_formula_bad = []
    point_formula_bad = []
    literal_label_bad = []
    for q in QS:
        d = dlog2(q)
        ck, pk, lk = field_meta[q]
        rows = field_rows[q]
        part = partition_of({r: rows[r][ck] for r in reps})
        part_q[q] = part
        # stored partition must match rows
        j = field_json[q]
        if q == 2:
            stored = partition_of(rep_cls)
        elif q == 4:
            stored = {g["square_class"]: sorted(g["reps"])
                      for g in j["partition_by_square_class"]}
        else:
            stored = {lab: sorted(v) for lab, v in
                      j["f%d_frobenius_classes" % q]["class_to_reps"].items()}
        if stored != part:
            stored_part_bad.append(q)
        for r in reps:
            c2 = rep_cls[r]
            # literal class of g^d
            if rows[r][ck] != pow_lab_seq[c2][d]:
                literal_label_bad.append([q, r])
            # point formula using class trace
            tr = pc[rows[r][ck]]["trace"]
            if rows[r][pk] != q * q + 1 + q * tr:
                point_formula_bad.append([q, r])
            # line formula: fixed 27-lines of g^d from the F2 cycle type
            if rows[r][lk] != sum(l for l in pc[c2]["cycle_type_27"]
                                  if d % l == 0):
                line_formula_bad.append([q, r])
    check("all_50_field_partitions_match_stored_partition_data",
          not stored_part_bad, stored_part_bad[:10] or "all 50")
    check("all_50x36_row_class_labels_equal_literal_W_E6_class_of_gd",
          not literal_label_bad, literal_label_bad[:10] or "1800 labels match")
    check("all_50x36_point_counts_equal_q2_plus_1_plus_q_class_trace",
          not point_formula_bad, point_formula_bad[:10] or "1800 match")
    check("all_50x36_line_counts_equal_fixed_lines_of_gd_from_F2_cycle_type",
          not line_formula_bad, line_formula_bad[:10] or "1800 match")

    # exact iso counts and their sources
    f16_final = load("f16_isomorphism_classes_final.json")
    v64 = load("verify_f64_two_point.json")
    iso_sources = {
        2: iso["n_iso_classes"],
        4: f4["n_f4_isomorphism_classes"],
        8: load("f8_isomorphism_classes.json")["n_f8_isomorphism_classes"],
        16: f16_final["n_f16_isomorphism_classes"],
        32: f32["n_f32_isomorphism_classes"],
        64: 21 if v64["checks"]["N_F64_exact_21"] else None,
    }
    check("exact_iso_sources_match_expected_36_25_30_22_35_21",
          iso_sources == {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21})

    row_mismatches = []
    closure_upper_bad = []
    bounds_evidence = {}
    for q in QS:
        tr = tower_rows[q]
        d = dlog2(q)
        part = part_q[q]
        labs = set(part)
        sizes = Counter(len(v) for v in part.values())
        tvals = sorted({pc[c]["trace"] for c in labs})
        ck, pk, lk = field_meta[q]
        rows = field_rows[q]
        n27_c1 = len(part.get("C1", []))
        n27_lines = sum(1 for r in reps if rows[r][lk] == 27)
        pts = [rows[r][pk] for r in reps]
        rc = {
            "q": q, "degree": d,
            "n_frobenius_classes": len(part),
            "partition_sizes": {str(k): v for k, v in sorted(sizes.items())},
            "n_27_line_orbits": n27_c1,
            "t_values": tvals,
            "min_points": min(pts),
            "max_points": max(pts),
        }
        for key in ("q", "degree", "n_frobenius_classes", "partition_sizes",
                    "n_27_line_orbits", "t_values", "min_points", "max_points"):
            if tr[key] != rc[key]:
                row_mismatches.append([q, key, tr[key], rc[key]])
        if n27_c1 != n27_lines:
            row_mismatches.append([q, "n27_C1_vs_lines", n27_c1, n27_lines])
        if min(pts) != q * q + 1 + q * min(tvals) or \
                max(pts) != q * q + 1 + q * max(tvals):
            row_mismatches.append([q, "minmax_formula"])
        # iso exact/bounds
        if q in iso_sources:
            if not (tr["iso_classes_exact"] is True and
                    tr["n_iso_classes_lower"] == iso_sources[q] and
                    tr["n_iso_classes_upper"] == iso_sources[q]):
                row_mismatches.append([q, "iso_exact", tr["n_iso_classes_lower"],
                                       iso_sources[q]])
        else:
            if tr["iso_classes_exact"] is not False:
                row_mismatches.append([q, "iso_exact_flag", tr["iso_classes_exact"]])
            if tr["n_iso_classes_lower"] != len(part):
                row_mismatches.append([q, "lower_ne_frob_count",
                                       tr["n_iso_classes_lower"], len(part)])
            if q == 128:
                lo = f128["summary"]["lower_bound_f128_classes"]
                up = 36
                src = "f128 summary lower + trivial upper 36"
            else:
                b = field_json[q]["bounds_f%d_classes" % q]
                lo, up = b["lower"], b["upper"]
                src = "bounds_f%d_classes" % q
            bounds_evidence[str(q)] = {"lower": lo, "upper": up, "source": src}
            if (tr["n_iso_classes_lower"] != lo or
                    tr["n_iso_classes_upper"] != up or lo > up):
                row_mismatches.append([q, "bounds", lo, up,
                                       tr["n_iso_classes_lower"],
                                       tr["n_iso_classes_upper"]])
            # explicit closure data, if present: cover, inside one class, count
            if "isomorphism_closure" in field_json[q]:
                comps = [sorted(c) for c in
                         field_json[q]["isomorphism_closure"]["components"]]
                cover = sorted(x for c in comps for x in c) == reps
                inside = all(len({rows[r][ck] for r in c}) == 1 for c in comps)
                if not (cover and inside and len(comps) == up):
                    closure_upper_bad.append(q)
    check("tower_rows_all_50_match_recomputation_of_8_fields",
          not row_mismatches, row_mismatches[:15] or "50 rows x 8 fields match")
    check("tower_closure_components_validate_upper_bounds_when_present",
          not closure_upper_bad, closure_upper_bad or "all present closures OK")

    # invariants_complete and aut
    INV = {
        2: "tangent profile complete (36 values)",
        4: "two-point complete (25 values)",
        8: "tangent profile complete (30 values)",
        16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
        32: "tangent profile complete (35 values)",
        64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
    }
    f4_two = load("f4_two_point_invariant.json")
    f8j = field_json[8]
    f32p = load("f32_tangent_profiles.json")
    f64p = load("f64_tangent_profiles.json")
    q2j = field_json[2]
    inv_sources = {
        2: q2j["tangent_profile_separation"]["n_distinct"],
        4: f4_two["n_distinct"],
        8: f8j["f8_tangent_profile"]["n_distinct"],
        16: [f16_final["n_f16_tangent_profiles"],
             f16_final["n_f16_two_point_values"]],
        32: f32p["summary"]["f32_profile_values"],
        64: f64p["n_profile_values"],
    }
    check("invariant_values_in_sources_match_expected",
          inv_sources[2] == 36 and inv_sources[4] == 25 and
          inv_sources[8] == 30 and inv_sources[16] == [21, 22] and
          inv_sources[32] == 35 and inv_sources[64] == 19 and
          f4_two["equals_f4_isomorphism_classes"] is True and
          f16_final["tangent_profile_complete"] is False and
          f16_final["two_point_complete"] is True)
    inv_mismatch = [[q, tower_rows[q]["invariants_complete"], INV.get(q)]
                    for q in QS
                    if tower_rows[q]["invariants_complete"] != INV.get(q)]
    check("tower_invariants_complete_column_matches_expected",
          not inv_mismatch, inv_mismatch[:10] or "q=2..64 only, None after")

    aut_sources = {
        2: max(int(k) for k in iso["aut_order_histogram"]),
        4: field_json[4]["identity_class_mass_argument"]["aut_fermat_f4"],
        16: load("f16_aut_count_66880.json")["n_aut_f16"],
        32: load("f32_aut_count_66880.json")["n_aut_f32"],
        64: load("f64_aut_count_66880.json")["n_aut_f64"],
    }
    AUT = {2: 720, 4: 25920, 16: 25920, 32: 720, 64: 25920}
    check("aut_source_values_match_expected",
          aut_sources == AUT)
    aut_mismatch = [[q, tower_rows[q]["aut"], AUT.get(q)] for q in QS
                    if tower_rows[q]["aut"] != AUT.get(q)]
    check("tower_aut_column_matches_expected_and_None_elsewhere",
          not aut_mismatch, aut_mismatch[:10] or "matches")

    # same-partition groups recomputed from the 50 partitions
    sig = defaultdict(list)
    for q in QS:
        sig[frozenset(frozenset(b) for b in part_q[q].values())].append(q)
    groups_re = sorted([sorted(v) for v in sig.values() if len(v) > 1])
    expected_groups = [
        [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
         2147483648, 137438953472, 2199023255552, 8796093022208,
         140737488355328, 562949953421312],
        [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
         70368744177664],
        [8, 2097152, 8589934592, 549755813888],
        [16, 268435456, 17592186044416],
        [32, 33554432, 34359738368],
        [64, 4398046511104],
        [256, 65536, 4294967296],
        [512, 134217728],
        [1024, 1125899906842624],
        [16777216, 281474976710656],
    ]
    check("tower_same_partition_groups_reproduced_from_50_partitions",
          groups_re == tower["same_partition_groups"] == expected_groups,
          {"n_groups": len(groups_re),
           "n_fields_in_groups": sum(len(g) for g in groups_re)})
    check("F49_joins_F128_partition_group_and_F50_joins_F1024_group",
          any(562949953421312 in g and 128 in g for g in groups_re) and
          any(1125899906842624 in g and 1024 in g for g in groups_re) and
          any(2 in g for g in groups_re))
    check("same_partition_equivalence_has_exactly_10_nontrivial_groups_and_no_other_pairs",
          all(part_q[a] != part_q[b]
              for i, a in enumerate(QS) for b in QS[i + 1:]
              if not any(a in g and b in g for g in groups_re)) and
          sum(len(g) for g in groups_re) == 42 and
          len(QS) - sum(len(g) for g in groups_re) == 8)
    # updated q=2 convention (prior audit had 36/18 and omitted F2)
    check("tower_q2_strict_convention_fixed_18_classes_partition_1_7_2_8_3_1_4_1_6_1",
          tower_rows[2]["n_frobenius_classes"] == 18 and
          tower_rows[2]["partition_sizes"] ==
          {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1} and
          tower_rows[2]["n_27_line_orbits"] == 0 and
          2 in groups_re[0])

    # F49/F50 tower rows agree with the two claim JSONs
    r49 = tower_rows[Q49]
    r50 = tower_rows[Q50]
    check("tower_rows_49_50_match_claim_summaries",
          r49["n_frobenius_classes"] == 18 and
          r49["partition_sizes"] == {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1} and
          r49["n_27_line_orbits"] == 0 and
          r49["t_values"] == claim49["summary"]["t49_values"] and
          r49["min_points"] == claim49["summary"]["min_points"] and
          r49["max_points"] == claim49["summary"]["max_points"] and
          r49["n_iso_classes_lower"] == 18 and
          r49["n_iso_classes_upper"] == 36 and
          r50["n_frobenius_classes"] == 9 and
          r50["partition_sizes"] ==
          {"2": 3, "3": 1, "4": 2, "6": 2, "7": 1} and
          r50["n_27_line_orbits"] == 6 and
          r50["t_values"] == claim50["summary"]["t50_values"] and
          r50["min_points"] == claim50["summary"]["min_points"] and
          r50["max_points"] == claim50["summary"]["max_points"] and
          r50["n_iso_classes_lower"] == 9 and
          r50["n_iso_classes_upper"] == 24)

    # =====================================================================
    # 9. Assemble output
    # =====================================================================
    concerns = [
        "F49 bounds statement says 'F128 closure is trivial = 36 singletons', "
        "but no F128-isomorphism closure artifact exists in the repo (the "
        "f128 base-change JSON has no isomorphism_closure; verify_f128_geometry "
        "derives only the lower bound 18). The upper bound 36 is nevertheless "
        "valid trivially: the 36 F2-isomorphism classes can only merge over "
        "F49, so the phrase is unsupported but immaterial.",
        "F50 upper bound 24 uses the union of F4/F32/F1024 isomorphism "
        "closures; F33554432 isomorphisms are not computed. Since "
        "F32 subset F33554432 subset F50, any extra F33554432 isomorphisms "
        "could only refine the closure, so 24 remains a valid (not necessarily "
        "tight) upper bound. The four subfields F4/F32/F1024/F33554432 and "
        "F1024's containment of F4,F32 were checked with explicit polynomial "
        "gcd degrees.",
        "F49 upper bound 36 and F50 upper bound 24 are bounds, not exact "
        "counts; exact isomorphism-class counts for these fields are not "
        "claimed and are not derived here.",
        "F49/F50 point counts are not obtained by enumerating PG(3,2^49) or "
        "PG(3,2^50); they use #X(F_q)=q^2+1+q*tr(g|Pic), which was verified by "
        "direct point counts for q=2,4,8,16,32 (36 reps each) and is combined "
        "here with literal traces of g^49/g^50 computed from the W(E6) group.",
        "F49 has no 27-line orbit: no class order is divisible by 7, and the "
        "split class C1 is absent from A_2 (P_C1(2)=0); checked directly via "
        "literal fixed lines of g^49 on the 27 lines.",
    ]

    out = {
        "meta": {
            "what": "independent verification of output/"
                    "f562949953421312_base_change_geometry.json, output/"
                    "f1125899906842624_base_change_geometry.json (K2994) and "
                    "output/tower_summary.json (K2977, 50 fields)",
            "script": "verify_f562949953421312_f1125899906842624_geometry.py",
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "seconds_total": None,
            "group_seconds": group_seconds,
            "method": "fresh 51840-element W(E6) enumeration; literal g^k "
                      "(k=1..50) for all 25 classes, literal g^49/g^50 for "
                      "all 51840 elements; direct PG(3,q) counts for "
                      "q=2,4,8,16,32; GF(2) polynomial subfield gcd tests; "
                      "tower rebuilt from per-field rows and literal power map.",
        },
        "checks": CHECKS,
        "n_checks": len(CHECKS),
        "n_failed": len(FAILED),
        "failed_checks": FAILED,
        "agreement": len(FAILED) == 0,
        "all_checks_pass": len(FAILED) == 0,
        "verdict": ("AGREES: all %d independent checks pass; F49 and F50 "
                    "Frobenius classes, traces, cycle types, partitions, "
                    "histograms, line/point formulas, 27-line orbits, closure "
                    "and bounds, subfields, small-q direct counts, and all 50 "
                    "tower_summary rows / same-partition groups match the "
                    "claims." % len(CHECKS)) if not FAILED else
                   ("DISAGREEMENTS: " + ", ".join(FAILED)),
        "w_e6_group": {
            "order": len(group),
            "n_classes": len(labels),
            "class_sizes_match_field_spectrum": not size_mismatch,
            "bad_conjugation_edges": bad_conj,
            "literal_power_table_k1_50":
                {c: {"order": pc[c]["order"],
                     "class_g49": class49[c], "trace_g49": class49_info[c]["trace_g49"],
                     "cycle_type_g49": class49_info[c]["cycle_type_g49"],
                     "class_g50": class50[c], "trace_g50": class50_info[c]["trace_g50"],
                     "cycle_type_g50": class50_info[c]["cycle_type_g50"]}
                 for c in labels},
            "class_power_map_json_mismatch_k1_6": pow_map_bad[:10],
            "all_51840_bad_counts": {
                "g49_class": bad49_class, "g50_class": bad50_class,
                "g49_trace": bad49_trace, "g50_trace": bad50_trace,
                "g49_lines": bad49_lines, "g50_lines": bad50_lines},
            "k49_values": sorted(k49_set),
            "k50_values": sorted(k50_set),
            "orders_all_25": sorted(set(pc[c]["order"] for c in labels)),
        },
        "f562949953421312": {
            "claim_rows_match": not rows49_mismatch,
            "n_frobenius_classes": len(by49),
            "sizes": sizes49,
            "class_to_reps": by49,
            "partition_equals_f128": block_set(by49) == block_set(part128),
            "partition_equals_f128_claimed": claim49["partition_equals_f128"],
            "point_count_histogram": pt_hist49,
            "line_count_histogram": ln_hist49,
            "t49_values": t49_set,
            "min_points": min(v["n_points_f562949953421312"]
                              for v in rows49_re.values()),
            "max_points": max(v["n_points_f562949953421312"]
                              for v in rows49_re.values()),
            "orbits_with_27_lines": orbs27_49,
            "bounds": {"lower": 18, "upper": 36},
            "class_g49_by_f2_class": class49,
            "t49_by_f2_class": {c: trace_seq[c][49] for c in labels},
        },
        "f1125899906842624": {
            "claim_rows_match": not rows50_mismatch,
            "n_frobenius_classes": len(by50),
            "sizes": sizes50,
            "class_to_reps": by50,
            "partition_equals_f1024": block_set(by50) == block_set(part1024),
            "partition_equals_f1024_claimed": claim50["partition_equals_f1024"],
            "point_count_histogram": pt_hist50,
            "line_count_histogram": ln_hist50,
            "t50_values": t50_set,
            "min_points": min(v["n_points_f1125899906842624"]
                              for v in rows50_re.values()),
            "max_points": max(v["n_points_f1125899906842624"]
                              for v in rows50_re.values()),
            "orbits_with_27_lines": orbs27_50,
            "bounds": {"lower": 9, "upper": 24},
            "class_g50_by_f2_class": class50,
            "t50_by_f2_class": {c: trace_seq[c][50] for c in labels},
        },
        "closure_f50": {
            "n_f4_classes": len(f4_classes),
            "n_f32_classes": len(f32_classes),
            "n_f1024_closure_components": len(f1024_comps),
            "n_union_f4_f32_f1024_components": len(union432),
            "union_equals_f1024_closure": union432 == f1024_comps,
            "component_sizes": sorted([len(c) for c in union432], reverse=True),
            "components": union432,
            "each_component_inside_one_f50_frobenius_class": comp_class_ok,
            "f33554432_iso_not_computed_refines_f32_closure":
                "F32 subset F33554432 subset F50; valid upper bound 24",
        },
        "subfields": {
            str(n): {k: v for k, v in subfields[n].items()
                     if k != "embedding_mismatches_d1_50"}
            for n in subfields
        },
        "small_q": small_q,
        "tower_summary": {
            "n_rows": len(tower["rows"]),
            "q_values_match": tower["q_values"] == QS,
            "row_mismatches": row_mismatches,
            "same_partition_groups_recomputed": groups_re,
            "same_partition_groups_tower": tower["same_partition_groups"],
            "same_partition_groups_match_expected": groups_re == expected_groups,
            "invariant_source_values": {str(k): v for k, v in
                                        inv_sources.items()},
            "aut_source_values": {str(k): v for k, v in aut_sources.items()},
            "bounds_evidence_q_ge_128": bounds_evidence,
            "closure_upper_bounds_invalid": closure_upper_bad,
            "q2_row": tower_rows[2],
            "q49_row": r49,
            "q50_row": r50,
        },
        "discrepancies": list(FAILED),
        "concerns": concerns,
    }
    out["meta"]["seconds_total"] = round(time.time() - T0, 2)

    with open(os.path.join(OUT,
              "verify_f562949953421312_f1125899906842624_geometry.json"),
              "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks:", len(CHECKS), "failed:", len(FAILED))
    if FAILED:
        print("FAILED:", FAILED[:20])
    print("f49 classes:", len(by49), sizes49)
    print("  point hist:", pt_hist49)
    print("  line hist:", ln_hist49)
    print("  t49:", t49_set, "| 27-orbits:", orbs27_49)
    print("f50 classes:", len(by50), sizes50)
    print("  point hist:", pt_hist50)
    print("  line hist:", ln_hist50)
    print("  t50:", t50_set, "| 27-orbits:", orbs27_50)
    print("closure union:", len(union432), "| inside F50 class:", comp_class_ok)
    print("subfields F49:", subfields[49]["contained_tower_degrees_d1_50"])
    print("subfields F50:", subfields[50]["contained_tower_degrees_d1_50"])
    print("tower groups:", groups_re)
    print("elapsed: %.2f s (group %.2f s)" % (time.time() - T0, group_seconds))
    return 0 if not FAILED else 1


if __name__ == "__main__":
    sys.exit(main())
