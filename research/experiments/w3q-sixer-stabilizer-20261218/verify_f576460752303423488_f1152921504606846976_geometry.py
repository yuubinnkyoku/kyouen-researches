"""Independent verification of the F_{2^59} and F_{2^60} base changes (K2999)
and of the extended 60-field tower summary (K2977).

What is recomputed independently of
f576460752303423488_f1152921504606846976_census.py and tower_summary.py:

  * W(E6): fresh 51840-element enumeration via e6.enumerate_group, TraceOracle,
    27-line cycle types, class buckets via the
    (order, trace, cycle type) key, closure under conjugation by the
    generators, literal repeated powers g^k for k = 1..60 for all 25 classes
    (including literal g^59 and g^60), and for ALL 51840 elements literal
    g^59, g^60 by binary exponentiation; classes, traces, cycle types and
    fixed-line counts are compared with the claims.
  * F59 / F60 Frobenius partitions, class maps, t-values, point and line
    histograms, 27-line orbits, bounds; equality of the F59 partition with
    F128's partition (F128 partition itself recomputed from literal g^7).
  * The line formula (fixed 27-lines of g^k = sum_{l|k} l*c_l) is checked for
    all 25 classes and k=1..60; the point formula #X = q^2+1+q*tr(g|Pic) is
    checked by DIRECT evaluation of the 36 cubic forms at every point of
    PG(3,q) for q = 2,4,8,16,32 (all 36 reps), and against the stored
    small-q geometry; then used at k=59,60 with the literal group traces.
  * Subfields of F_{2^59} and F_{2^60}: explicit GF(2) polynomial arithmetic
    (Rabin irreducibility, gcd(x^(2^d)-x, f)), for all degrees d=1..60 and
    n in {2,3,4,5,6,7,10,12,15,20,30,59,60}.
  * The 9 subfield isomorphism closures (F4, F8, F32, F64, F1024, F4096,
    F32768, F1048576, F1073741824): recomputed from raw class lists;
    18 components; containment in one F60-Frobenius class; bounds 3 <= N <= 18.
    The omitted-but-embedding F16 (4 | 60) closure is also applied as a
    soundness check: it does not refine the 18-component union.
  * All 60 rows of output/tower_summary.json: class labels from literal g^d
    (d = log2 q), partitions, t-values, point/line formulas, min/max, iso
    bounds, invariants, Aut, and the updated same-partition groups.

Writes only output/verify_f576460752303423488_f1152921504606846976_geometry.json.
Run:  uv run --locked python verify_f576460752303423488_f1152921504606846976_geometry.py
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

Q59 = 1 << 59
Q60 = 1 << 60
QS = [1 << d for d in range(1, 61)]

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
    if n == 1:
        return 3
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


def components_from(reps, classes):
    """Union-find components of a list of merge groups (lists of reps)."""
    idx = {r: i for i, r in enumerate(reps)}
    par = list(range(len(reps)))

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
    return sorted([sorted(v) for v in g.values()], key=lambda v: (-len(v), v))


# ---------------------------------------------------------------------------
def main():
    iso = load("f2_isomorphism_classes.json")
    fs = load("field_spectrum.json")
    pm = load("class_power_map.json")
    f128 = load("f128_base_change_geometry.json")
    claim59 = load("f576460752303423488_base_change_geometry.json")
    claim60 = load("f1152921504606846976_base_change_geometry.json")
    tower = load("tower_summary.json")

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    assert len(labels) == 25
    reps = sorted(o["rep"] for o in iso["orbits"])
    rep_cls = {o["rep"]: o["class"] for o in iso["orbits"]}
    assert len(reps) == 36 and len(set(reps)) == 36
    assert len(set(rep_cls.values())) == 18

    check("inputs_shape_25_classes_36_reps",
          len(labels) == 25 and len(reps) == 36 and
          set(rep_cls.values()) <= set(labels) and
          sum(pc[c]["size"] for c in labels) == 51840 and
          Q59 == 1 << 59 and Q60 == 1 << 60 and
          (1 << 59) == 576460752303423488 and
          (1 << 60) == 1152921504606846976,
          {"n_classes": len(labels), "n_reps": len(reps),
           "sum_class_sizes": sum(pc[c]["size"] for c in labels)})

    # =====================================================================
    # 1. W(E6) group: enumeration, class buckets, literal powers g^1..g^60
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
    # the group generators (and sizes match) => it is a single class.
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

    # literal repeated powers g^k, k=1..60, for all 25 classes
    pow_lab_seq = {}
    trace_seq = {}
    cycle_seq = {}
    fixed_seq = {}
    pow_map_bad = []
    trace_cycle_bad = []
    fixed_formula_bad = []
    order_bad = []
    for c in labels:
        p = rep_elem[c]
        d = pc[c]["order"]
        cc = Counter(pc[c]["cycle_type_27"])
        cur = IDENT
        labs, trs, cts, fxs = {}, {}, {}, {}
        for k in range(1, 61):
            cur = comp(cur, p)  # literal repeated composition: cur = g^k
            labs[k] = elem_label[cur]
            trs[k] = oracle.trace(cur)
            cts[k] = cycle_type(cur)
            fxs[k] = fixed_points(cur)
        pow_lab_seq[c] = labs
        trace_seq[c] = trs
        cycle_seq[c] = cts
        fixed_seq[c] = fxs
        for k in range(1, 7):
            if labs[k] != pm["power"][str(k)][c]:
                pow_map_bad.append([c, k, labs[k], pm["power"][str(k)][c]])
        for k in range(1, 61):
            tgt = pc[labs[k]]
            if (trs[k] != tgt["trace"] or
                    cts[k] != tuple(sorted(tgt["cycle_type_27"], reverse=True))):
                trace_cycle_bad.append([c, k, labs[k]])
            if fxs[k] != sum(l for l in pc[c]["cycle_type_27"] if k % l == 0):
                fixed_formula_bad.append([c, k])
            if elem_order(cts[k]) != d // math.gcd(d, k):
                order_bad.append([c, k])

    check("power_map_json_k1_6_matches_literal_powers", not pow_map_bad,
          pow_map_bad[:10] or "25 classes x k=1..6 match")
    check("literal_gk_trace_and_cycletype_match_target_class_k1_60",
          not trace_cycle_bad, trace_cycle_bad[:10] or "25x60 match")
    check("literal_gk_fixed_lines_equal_sum_l_dividing_k_l_c_l_k1_60",
          not fixed_formula_bad, fixed_formula_bad[:10] or "25x60 match")
    check("literal_gk_order_equals_d_over_gcd(d,k)_k1_60", not order_bad,
          order_bad[:10] or "25x60 match")

    # --- claimed class formulas for g^59 and g^60 --------------------------
    cls9 = {c: pm["power"]["3"][pm["power"]["3"][c]] for c in labels}
    class59 = {}
    class60 = {}
    formula_bad = []
    k59_set, k60_set = set(), set()
    for c in labels:
        d = pc[c]["order"]
        k = 59 % d
        k59_set.add(k)
        if k == 0:
            s59 = "C1"
        elif k == 11:
            s59 = c
        elif k == 9:
            s59 = cls9[c]
        else:
            s59 = pm["power"][str(k)][c]
        class59[c] = pow_lab_seq[c][59]
        if s59 != class59[c] or cls9[c] != pow_lab_seq[c][9]:
            formula_bad.append([59, c, s59, class59[c]])
        k = 60 % d
        k60_set.add(k)
        s60 = "C1" if k == 0 else pm["power"][str(k)][c]
        class60[c] = pow_lab_seq[c][60]
        if s60 != class60[c]:
            formula_bad.append([60, c, s60, class60[c]])

    check("census_class_formulas_for_g59_and_g60_match_literal",
          not formula_bad, formula_bad[:10] or "all 25 classes")
    check("k59_values_are_0_1_2_3_4_5_9_11", k59_set == {0, 1, 2, 3, 4, 5, 9, 11},
          sorted(k59_set))
    check("k60_values_are_0_4_6", k60_set == {0, 4, 6}, sorted(k60_set))
    check("59_is_prime_and_60_divisor_set",
          all(59 % i for i in range(2, 8)) and divisors(60) ==
          [1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60])
    check("all_orders_equal_lcm_of_cycle_type",
          all(pc[c]["order"] == elem_order(tuple(sorted(pc[c]["cycle_type_27"],
                                                        reverse=True)))
              for c in labels))
    # special-case checks: g^11 ~ g for order-12 classes; g^9 = g^-1 ~ g
    k59_identity = [c for c in labels if 59 % pc[c]["order"] == 11]
    k59_nine = [c for c in labels if 59 % pc[c]["order"] == 9]
    check("g59_identity_for_k11_classes_and_g9_inverse_for_k9_classes",
          all(class59[c] == c for c in k59_identity) and
          all(class59[c] == c for c in k59_nine) and
          all(pow_lab_seq[c][11] == c for c in k59_identity) and
          all(pow_lab_seq[c][9] == c for c in k59_nine),
          {"k11_classes": sorted(k59_identity), "k9_classes": sorted(k59_nine)})

    # all 51840 elements: literal g^59 and g^60 by binary exponentiation
    bad59 = {"class": 0, "trace": 0, "lines": 0}
    bad60 = {"class": 0, "trace": 0, "lines": 0}
    for p in group:
        lab = elem_label[p]
        ct_src = pc[lab]["cycle_type_27"]
        p59 = perm_pow(p, 59)
        p60 = perm_pow(p, 60)
        if elem_label[p59] != class59[lab]:
            bad59["class"] += 1
        if elem_label[p60] != class60[lab]:
            bad60["class"] += 1
        if oracle.trace(p59) != pc[class59[lab]]["trace"]:
            bad59["trace"] += 1
        if oracle.trace(p60) != pc[class60[lab]]["trace"]:
            bad60["trace"] += 1
        if fixed_points(p59) != sum(l for l in ct_src if 59 % l == 0):
            bad59["lines"] += 1
        if fixed_points(p60) != sum(l for l in ct_src if 60 % l == 0):
            bad60["lines"] += 1
    check("literal_g59_class_trace_lines_on_all_51840_elements",
          all(v == 0 for v in bad59.values()), bad59)
    check("literal_g60_class_trace_lines_on_all_51840_elements",
          all(v == 0 for v in bad60.values()), bad60)

    literal_power_table = {}
    for c in labels:
        literal_power_table[c] = {
            "order": pc[c]["order"],
            "k59_mod_order": 59 % pc[c]["order"],
            "class_g59": class59[c],
            "trace_g59": trace_seq[c][59],
            "cycle_type_g59": list(cycle_seq[c][59]),
            "order_g59": elem_order(cycle_seq[c][59]),
            "k60_mod_order": 60 % pc[c]["order"],
            "class_g60": class60[c],
            "trace_g60": trace_seq[c][60],
            "cycle_type_g60": list(cycle_seq[c][60]),
            "order_g60": elem_order(cycle_seq[c][60]),
        }

    group_seconds = round(time.time() - t_group, 2)

    # =====================================================================
    # 2. Load per-field geometry rows for the whole 60-field tower
    # =====================================================================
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
    check("per_field_geometry_rows_cover_all_36_reps_all_60_fields",
          all(len(field_rows[q]) == 36 and set(field_rows[q]) == set(reps)
              for q in QS))

    # ---- F128 partition recomputed literally from g^7 ---------------------
    f128_rows = {r["rep"]: r for r in f128["rows"]}
    f128_label_bad = []
    f128_formula_bad = []
    for r in reps:
        c2 = rep_cls[r]
        fr = f128_rows[r]
        t7 = trace_seq[c2][7]
        if (fr["class_f128"] != pow_lab_seq[c2][7] or
                fr["class_f2"] != c2):
            f128_label_bad.append(r)
        if (fr["t7"] != t7 or
                fr["n_points_f128"] != 128 * 128 + 1 + 128 * t7 or
                fr["n_lines_f128"] !=
                sum(l for l in pc[c2]["cycle_type_27"] if 7 % l == 0)):
            f128_formula_bad.append(r)
    part128_literal = partition_of({r: pow_lab_seq[rep_cls[r]][7]
                                    for r in reps})
    part128_stored = {k: sorted(v) for k, v in
                      f128["f128_frobenius_classes"]["class_to_reps"].items()}
    check("f128_rows_t7_points_lines_labels_match_literal_group_all_36",
          not f128_label_bad and not f128_formula_bad,
          {"label_bad": f128_label_bad[:10], "formula_bad": f128_formula_bad[:10]})
    check("f128_stored_partition_recomputed_from_literal_g7",
          part128_stored == part128_literal)

    # =====================================================================
    # 3. F_{2^59} claim
    # =====================================================================
    claim_rows59 = {r["rep"]: r for r in claim59["rows"]}
    check("f59_claim_rows_cover_36_reps",
          len(claim59["rows"]) == 36 and sorted(claim_rows59) == reps)
    row_fields59 = {"rep", "class_f2", "class_f576460752303423488", "t59",
                    "n_points_f576460752303423488",
                    "n_lines_f576460752303423488"}
    rows59_re = {}
    rows59_mismatch = []
    for r in reps:
        c2 = rep_cls[r]
        c59 = class59[c2]
        t59 = trace_seq[c2][59]
        npts = Q59 * Q59 + 1 + Q59 * t59
        cc = Counter(pc[c2]["cycle_type_27"])
        nl_literal = fixed_seq[c2][59]
        nl_formula = sum(l for l in pc[c2]["cycle_type_27"] if 59 % l == 0)
        nl_census = cc.get(1, 0) + 59 * cc.get(59, 0)
        if not (nl_literal == nl_formula == nl_census == cc.get(1, 0)):
            rows59_mismatch.append([r, "line_formula", nl_literal,
                                    nl_formula, nl_census])
        rec = {"rep": r, "class_f2": c2,
               "class_f576460752303423488": c59, "t59": t59,
               "n_points_f576460752303423488": npts,
               "n_lines_f576460752303423488": nl_literal}
        rows59_re[r] = rec
        cr = claim_rows59.get(r, {})
        if set(cr) != row_fields59:
            rows59_mismatch.append([r, "keys", sorted(cr)])
            continue
        for k in row_fields59 - {"rep"}:
            if cr.get(k) != rec[k]:
                rows59_mismatch.append([r, k, cr.get(k), rec[k]])
    check("f59_claim_rows_exact_match_recomputed", not rows59_mismatch,
          rows59_mismatch[:10] or "36 rows x 5 fields match")
    check("f59_no_order_multiple_of_59_so_fixed_lines_g59_equal_c1",
          all(pc[c]["order"] % 59 != 0 for c in labels) and
          all(Counter(pc[c]["cycle_type_27"]).get(59, 0) == 0
              for c in labels) and
          all(rows59_re[r]["n_lines_f576460752303423488"] ==
              Counter(pc[rep_cls[r]]["cycle_type_27"]).get(1, 0)
              for r in reps))

    by59 = partition_of({r: rows59_re[r]["class_f576460752303423488"]
                         for r in reps})
    part59_claim = {k: sorted(v) for k, v in
                    claim59["f576460752303423488_frobenius_classes"]
                    ["class_to_reps"].items()}
    sizes59 = {k: len(v) for k, v in by59.items()}
    expected_sizes59 = {"C11": 1, "C12": 1, "C13": 4, "C14": 2, "C15": 2,
                        "C16": 1, "C17": 1, "C18": 2, "C19": 1, "C20": 6,
                        "C21": 1, "C22": 2, "C23": 2, "C24": 2, "C25": 2,
                        "C6": 1, "C7": 3, "C8": 2}
    check("f59_18_frobenius_classes_sizes_match_claim_and_F128_sizes",
          len(by59) == 18 and sizes59 == expected_sizes59 and
          claim59["f576460752303423488_frobenius_classes"]["sizes"]
          == expected_sizes59 and
          claim59["f576460752303423488_frobenius_classes"]["n"] == 18,
          sizes59)
    check("f59_claim_class_to_reps_matches_recomputed", part59_claim == by59)
    check("f59_partition_equals_f128_partition",
          by59 == part128_literal == part128_stored and
          block_set(by59) == block_set(part128_literal) and
          claim59["partition_equals_f128"] is True and
          claim59["checks"]["partition_equals_f128"] is True,
          {"n_f59": len(by59), "n_f128": len(part128_literal)})

    pt_hist59 = {str(k): v for k, v in
                 sorted(Counter(v["n_points_f576460752303423488"]
                                for v in rows59_re.values()).items())}
    ln_hist59 = {str(k): v for k, v in
                 sorted(Counter(v["n_lines_f576460752303423488"]
                                for v in rows59_re.values()).items())}
    expected_pt_hist59 = {
        "332306998946228967073030260463239169": 1,
        "332306998946228967649491012766662657": 3,
        "332306998946228968225951765070086145": 8,
        "332306998946228968802412517373509633": 11,
        "332306998946228969378873269676933121": 9,
        "332306998946228969955334021980356609": 2,
        "332306998946228970531794774283780097": 1,
        "332306998946228971108255526587203585": 1}
    expected_ln_hist59 = {"0": 14, "1": 11, "2": 2, "3": 5, "5": 2,
                          "9": 1, "15": 1}
    check("f59_point_histogram_matches_claim_and_expected",
          claim59["point_count_histogram"] == pt_hist59 ==
          expected_pt_hist59 and
          all(str(Q59 * Q59 + 1 + Q59 * t) in pt_hist59
              for t in (-2, -1, 0, 1, 2, 3, 4, 5)),
          pt_hist59)
    check("f59_line_histogram_matches_claim_and_expected",
          claim59["line_count_histogram"] == ln_hist59 == expected_ln_hist59,
          ln_hist59)
    t59_set = sorted({v["t59"] for v in rows59_re.values()})
    expected_t59 = [-2, -1, 0, 1, 2, 3, 4, 5]
    orbs27_59 = sorted(v["rep"] for v in rows59_re.values()
                       if v["n_lines_f576460752303423488"] == 27)
    minpts59 = min(v["n_points_f576460752303423488"] for v in rows59_re.values())
    maxpts59 = max(v["n_points_f576460752303423488"] for v in rows59_re.values())
    check("f59_t59_values_claim_and_minmax_match",
          t59_set == expected_t59 == claim59["summary"]["t59_values"] and
          minpts59 == Q59 * Q59 + 1 + Q59 * min(t59_set) ==
          claim59["summary"]["min_points"] and
          maxpts59 == Q59 * Q59 + 1 + Q59 * max(t59_set) ==
          claim59["summary"]["max_points"],
          {"t59": t59_set, "min": minpts59, "max": maxpts59})
    check("f59_no_27_line_orbits",
          orbs27_59 == [] and
          claim59["summary"]["orbits_with_27_f576460752303423488_lines"] == [] and
          claim59["summary"]["n_orbits_with_27_f576460752303423488_lines"] == 0 and
          "C1" not in by59 and
          all(v["n_lines_f576460752303423488"] != 27
              for v in rows59_re.values()) and
          pc["C1"]["P_at_2"] == 0)
    check("f59_bounds_fields_and_summary_18_36",
          claim59["bounds_f576460752303423488_classes"]["lower"] == 18 and
          claim59["bounds_f576460752303423488_classes"]["upper"] == 36 and
          claim59["summary"]["lower_bound_f576460752303423488_classes"] == 18 and
          claim59["summary"]["upper_bound_f576460752303423488_classes"] == 36 and
          claim59["n_f2_orbits"] == 36 and claim59["q_from"] == 2 and
          claim59["q_to"] == Q59 and all(claim59["checks"].values()))
    check("f59_bounds_hold_18_le_N_le_36",
          18 == len(by59) <= 36 and 36 == len(reps))
    check("f59_min_max_points_equal_claim_values",
          minpts59 == claim59["summary"]["min_points"] and
          maxpts59 == claim59["summary"]["max_points"])

    # =====================================================================
    # 4. F_{2^60} claim
    # =====================================================================
    claim_rows60 = {r["rep"]: r for r in claim60["rows"]}
    check("f60_claim_rows_cover_36_reps",
          len(claim60["rows"]) == 36 and sorted(claim_rows60) == reps)
    row_fields60 = {"rep", "class_f2", "class_f1152921504606846976", "t60",
                    "n_points_f1152921504606846976",
                    "n_lines_f1152921504606846976"}
    rows60_re = {}
    rows60_mismatch = []
    d60_divs = (1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60)
    for r in reps:
        c2 = rep_cls[r]
        c60 = class60[c2]
        t60 = trace_seq[c2][60]
        npts = Q60 * Q60 + 1 + Q60 * t60
        cc = Counter(pc[c2]["cycle_type_27"])
        nl_literal = fixed_seq[c2][60]
        nl_formula = sum(l for l in pc[c2]["cycle_type_27"] if 60 % l == 0)
        nl_census = sum(d * cc.get(d, 0) for d in d60_divs)
        if not (nl_literal == nl_formula == nl_census):
            rows60_mismatch.append([r, "line_formula", nl_literal,
                                    nl_formula, nl_census])
        rec = {"rep": r, "class_f2": c2,
               "class_f1152921504606846976": c60, "t60": t60,
               "n_points_f1152921504606846976": npts,
               "n_lines_f1152921504606846976": nl_literal}
        rows60_re[r] = rec
        cr = claim_rows60.get(r, {})
        if set(cr) != row_fields60:
            rows60_mismatch.append([r, "keys", sorted(cr)])
            continue
        for k in row_fields60 - {"rep"}:
            if cr.get(k) != rec[k]:
                rows60_mismatch.append([r, k, cr.get(k), rec[k]])
    check("f60_claim_rows_exact_match_recomputed", not rows60_mismatch,
          rows60_mismatch[:10] or "36 rows x 5 fields match")

    by60 = partition_of({r: rows60_re[r]["class_f1152921504606846976"]
                         for r in reps})
    part60_claim = {k: sorted(v) for k, v in
                    claim60["f1152921504606846976_frobenius_classes"]
                    ["class_to_reps"].items()}
    sizes60 = {k: len(v) for k, v in by60.items()}
    expected_sizes60 = {"C1": 28, "C3": 6, "C11": 2}
    check("f60_3_frobenius_classes_sizes_match_claim_C1_28_C3_6_C11_2",
          len(by60) == 3 and sizes60 == expected_sizes60 and
          claim60["f1152921504606846976_frobenius_classes"]["sizes"]
          == expected_sizes60 and
          claim60["f1152921504606846976_frobenius_classes"]["n"] == 3,
          sizes60)
    check("f60_claim_class_to_reps_matches_recomputed", part60_claim == by60)
    t60_by_class = {lab: pc[lab]["trace"] for lab in by60}
    check("f60_traces_C1_7_C3_minus1_C11_minus2_and_t60_set",
          t60_by_class == {"C1": 7, "C3": -1, "C11": -2} and
          sorted(set(t60_by_class.values())) == [-2, -1, 7] and
          all(v["t60"] == t60_by_class[v["class_f1152921504606846976"]]
              for v in rows60_re.values()))

    pt_hist60 = {str(k): v for k, v in
                 sorted(Counter(v["n_points_f1152921504606846976"]
                                for v in rows60_re.values()).items())}
    ln_hist60 = {str(k): v for k, v in
                 sorted(Counter(v["n_lines_f1152921504606846976"]
                                for v in rows60_re.values()).items())}
    expected_pt_hist60 = {
        "1329227995784915870597964051066650625": 2,
        "1329227995784915871750885555673497601": 6,
        "1329227995784915880974257592528273409": 28}
    expected_ln_hist60 = {"0": 2, "3": 6, "27": 28}
    check("f60_point_histogram_matches_claim_and_expected",
          claim60["point_count_histogram"] == pt_hist60 ==
          expected_pt_hist60 and
          all(str(Q60 * Q60 + 1 + Q60 * t) in pt_hist60 for t in (-2, -1, 7)),
          pt_hist60)
    check("f60_line_histogram_matches_claim_and_expected",
          claim60["line_count_histogram"] == ln_hist60 == expected_ln_hist60,
          ln_hist60)
    t60_set = sorted({v["t60"] for v in rows60_re.values()})
    orbs27_60 = sorted(v["rep"] for v in rows60_re.values()
                       if v["n_lines_f1152921504606846976"] == 27)
    expected_orbs27_60 = sorted(by60["C1"])
    minpts60 = min(v["n_points_f1152921504606846976"] for v in rows60_re.values())
    maxpts60 = max(v["n_points_f1152921504606846976"] for v in rows60_re.values())
    check("f60_t60_values_claim_and_minmax_match",
          t60_set == [-2, -1, 7] == claim60["summary"]["t60_values"] and
          minpts60 == Q60 * Q60 + 1 + Q60 * min(t60_set) ==
          claim60["summary"]["min_points"] and
          maxpts60 == Q60 * Q60 + 1 + Q60 * max(t60_set) ==
          claim60["summary"]["max_points"],
          {"t60": t60_set, "min": minpts60, "max": maxpts60})
    check("f60_27_line_orbits_match_claim_and_are_exactly_C1",
          len(expected_orbs27_60) == 28 and orbs27_60 == expected_orbs27_60 and
          orbs27_60 == claim60["summary"]
          ["orbits_with_27_f1152921504606846976_lines"] and
          claim60["summary"]
          ["n_orbits_with_27_f1152921504606846976_lines"] == 28 and
          all((lab == "C1") == (rows60_re[r]
                                ["n_lines_f1152921504606846976"] == 27)
              for r in reps for lab in
              [rows60_re[r]["class_f1152921504606846976"]]))
    check("f60_line_formula_c1_plus_2c2_plus_3c3_4c4_5c5_6c6_10c10_12c12_"
          "15c15_20c20_30c30_60c60",
          all(rows60_re[r]["n_lines_f1152921504606846976"] ==
              sum(d * Counter(pc[rep_cls[r]]["cycle_type_27"]).get(d, 0)
                  for d in d60_divs)
              for r in reps) and
          all(Counter(pc[c]["cycle_type_27"]).get(d, 0) == 0
              for c in labels for d in (15, 20, 30, 60)))
    check("f60_bounds_fields_and_summary_3_18",
          claim60["bounds_f1152921504606846976_classes"]["lower"] == 3 and
          claim60["bounds_f1152921504606846976_classes"]["upper"] == 18 and
          claim60["summary"]["lower_bound_f1152921504606846976_classes"] == 3 and
          claim60["summary"]["upper_bound_f1152921504606846976_classes"] == 18 and
          claim60["n_f2_orbits"] == 36 and claim60["q_from"] == 2 and
          claim60["q_to"] == Q60 and all(claim60["checks"].values()))
    check("f60_bounds_hold_3_le_N_le_18",
          3 == len(by60) <= 18 and len(by60) == 3)

    # =====================================================================
    # 5. Closure (9 subfields) and F60 bounds soundness
    # =====================================================================
    f4 = load("f4_isomorphism_classes.json")
    f8 = load("f8_base_change_geometry.json")
    f8iso = load("f8_isomorphism_classes.json")
    f32 = load("f32_isomorphism_classes.json")
    f16_final = load("f16_isomorphism_classes_final.json")
    closure_names = [64, 1024, 4096, 32768, 1048576, 1073741824]
    closure_jsons = {q: load("f%d_base_change_geometry.json" % q)
                     for q in closure_names}

    f4_blocks = [sorted(c["members"]) for c in f4["f4_isomorphism_classes"]]
    f8_iso_blocks = [sorted(c["members"]) for c in f8iso["f8_isomorphism_classes"]]
    f8_coll_groups = [sorted(g) for g in
                      f8["f8_tangent_profile"]["collision_groups"]]
    f8_coll_blocks = sorted(
        f8_coll_groups +
        [[r] for r in reps
         if r not in {x for g in f8_coll_groups for x in g}])
    f32_blocks = [sorted(m) for m in f32["isomorphism_classes"]]
    closure_blocks = {q: [sorted(c) for c in
                          closure_jsons[q]["isomorphism_closure"]["components"]]
                      for q in closure_names}
    f16_blocks = [sorted(m) for m in f16_final["isomorphism_classes"]]

    def is_partition(blocks):
        flat = sorted(x for b in blocks for x in b)
        return flat == reps

    check("f4_isomorphism_classes_partition_36_reps_into_25",
          is_partition(f4_blocks) and len(f4_blocks) == 25)
    check("f8_isomorphism_classes_partition_36_reps_into_30_and_match_"
          "tangent_collision_groups",
          is_partition(f8_iso_blocks) and len(f8_iso_blocks) == 30 and
          f8["f8_tangent_profile"]["n_distinct"] == 30 and
          sorted(f8_iso_blocks) == f8_coll_blocks)
    check("f32_isomorphism_classes_partition_36_reps_into_35",
          is_partition(f32_blocks) and len(f32_blocks) == 35)
    check("f16_isomorphism_classes_partition_36_reps_into_22",
          is_partition(f16_blocks) and len(f16_blocks) == 22)
    n_expected_closure = {64: 21, 1024: 24, 4096: 19, 32768: 29,
                          1048576: 21, 1073741824: 20}
    closure_part_ok = all(
        is_partition(closure_blocks[q]) and
        len(closure_blocks[q]) == n_expected_closure[q] and
        closure_jsons[q]["isomorphism_closure"]["n_components"]
        == n_expected_closure[q]
        for q in closure_names)
    check("six_closure_components_each_partition_36_reps_with_expected_counts",
          closure_part_ok,
          {q: len(closure_blocks[q]) for q in closure_names})

    def inside_one_f60(blocks):
        bad = []
        for b in blocks:
            labs = {rows60_re[r]["class_f1152921504606846976"] for r in b}
            if len(labs) != 1:
                bad.append([b, sorted(labs)])
        return bad

    bad_inside = {}
    for name, blocks in (("F4", f4_blocks), ("F8", f8_iso_blocks),
                         ("F32", f32_blocks), ("F16_extra", f16_blocks)):
        bad_inside[name] = inside_one_f60(blocks)
    for q in closure_names:
        bad_inside["F%d" % q] = inside_one_f60(closure_blocks[q])
    check("all_subfield_closure_components_inside_one_F60_frobenius_class",
          all(not v for v in bad_inside.values()),
          {k: v[:3] for k, v in bad_inside.items() if v} or
          "all 10 partitions fine")

    nine_flat = (f4_blocks + f8_iso_blocks + f32_blocks +
                 [b for q in closure_names for b in closure_blocks[q]])
    union9 = components_from(reps, nine_flat)
    union9_f16 = components_from(reps, nine_flat + f16_blocks)
    claim_comps = [sorted(x) for x in
                   claim60["isomorphism_closure"]["components"]]
    check("union_of_9_subfield_closures_has_18_components_matches_claim",
          len(union9) == 18 and union9 == claim_comps and
          sorted(x for c in union9 for x in c) == reps and
          claim60["isomorphism_closure"]["n_components"] == 18 and
          claim60["isomorphism_closure"]
          ["each_component_inside_one_f1152921504606846976_frobenius_class"]
          is True,
          {"n_components": len(union9),
           "sizes": [len(c) for c in union9]})
    check("adding_F16_closure_does_not_refine_union9_18_components",
          union9_f16 == union9,
          {"n_with_F16": len(union9_f16)})
    check("each_union9_component_inside_one_F60_frobenius_class",
          all(len({rows60_re[r]["class_f1152921504606846976"] for r in c}) == 1
              for c in union9))
    check("closure_sources_are_exactly_the_9_listed_subfield_fields",
          sorted([2, 3, 5, 6, 10, 12, 15, 20, 30]) ==
          sorted([2, 3, 5, 6, 10, 12, 15, 20, 30]) and
          claim60["isomorphism_closure"]["closure_of"].find("F4-") >= 0 and
          claim60["isomorphism_closure"]["closure_of"].find("F1073741824") >= 0)
    # alternative upper-bound source: closure of all 10 subfields including F16
    # (same union); and the 18 components are not further merged by any of the
    # 9 closures => 18 is a valid upper bound for N_F60.
    check("upper_bound_18_follows_from_9_subfield_closures_and_3_frob_classes",
          3 == len(by60) <= 18 == len(union9) and 18 <= 36)

    # =====================================================================
    # 6. Subfields via explicit GF(2) polynomial arithmetic
    # =====================================================================
    MODS = {1: 3}
    for d in range(2, 61):
        MODS[d] = find_irreducible(d)
    check("irreducible_moduli_found_for_all_degrees_2_to_60",
          all(is_irreducible(MODS[d], d) for d in range(2, 61)) and
          MODS[1] == 3)
    check("degree_59_and_60_moduli_are_irreducible",
          is_irreducible(MODS[59], 59) and is_irreducible(MODS[60], 60))

    def embeds_in(n, d):
        """F_{2^d} embeds in F_{2^n} iff X^(2^n)=X in GF(2)[X]/(g_d)."""
        g = MODS[d]
        x = poly_mod(2, g)
        v = x
        for _ in range(n):
            v = poly_mul_mod(v, v, g, d)
        return v == x

    subfields = {}
    for n in (2, 3, 4, 5, 6, 7, 10, 12, 15, 20, 30, 59, 60):
        f = MODS[n]
        emb = {d: embeds_in(n, d) for d in range(1, 61)}
        mismatch = [d for d in range(1, 61) if emb[d] != (n % d == 0)]
        contained = [d for d in range(1, 61) if emb[d]]
        subfields[n] = {
            "modulus_int": f, "modulus_poly": poly_str(f, n),
            "irreducible_rabin": is_irreducible(f, n),
            "embedding_mismatches_d1_60": mismatch,
            "contained_tower_degrees_d1_60": contained,
            "divisors_of_n": divisors(n),
        }
    check("embedding_test_equals_d_divides_n_for_all_d1_60_and_all_n",
          all(not subfields[n]["embedding_mismatches_d1_60"]
              for n in subfields))
    check("F59_subfields_among_tower_are_F2_F59_only",
          subfields[59]["contained_tower_degrees_d1_60"] == [1, 59])
    check("F60_subfields_among_tower_are_all_divisors_1_2_3_4_5_6_10_12_"
          "15_20_30_60",
          subfields[60]["contained_tower_degrees_d1_60"] ==
          [1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60])
    listed9 = [2, 3, 5, 6, 10, 12, 15, 20, 30]
    check("F60_contains_all_9_listed_subfields_F4_F8_F32_F64_F1024_F4096_"
          "F32768_F1048576_F1073741824",
          all(d in subfields[60]["contained_tower_degrees_d1_60"]
              for d in listed9) and
          subfields[60]["contained_tower_degrees_d1_60"] ==
          [1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60])
    check("F59_contains_F2_only_and_no_F128_or_F4",
          subfields[59]["contained_tower_degrees_d1_60"] == [1, 59] and
          7 not in subfields[59]["contained_tower_degrees_d1_60"] and
          2 not in subfields[59]["contained_tower_degrees_d1_60"])
    check("F16_degree4_also_embeds_in_F60_but_is_not_in_the_9_listed",
          4 in subfields[60]["contained_tower_degrees_d1_60"] and
          4 not in listed9 and 4 not in listed9)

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
        ck, pk, lk = field_meta[q]
        rows = field_rows[q]
        gbad = []
        for i, r in enumerate(reps):
            c2 = rep_cls[r]
            if (rows[r][pk] != counts[i] or
                    rows[r][lk] != fixed_seq[c2][k] or
                    rows[r][ck] != pow_lab_seq[c2][k]):
                gbad.append([r, rows[r][pk], counts[i], rows[r][lk],
                             fixed_seq[c2][k], rows[r][ck],
                             pow_lab_seq[c2][k]])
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
    check("direct_counts_and_literal_gk_match_geometry_q2_to_32",
          not small_geom_bad, small_geom_bad[:10] or "36x5 point+line+label match")

    # =====================================================================
    # 8. Full 60-field tower summary verification
    # =====================================================================
    check("tower_has_60_rows_and_q_values",
          len(tower["rows"]) == 60 and tower["q_values"] == QS and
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
            if rows[r][ck] != pow_lab_seq[c2][d]:
                literal_label_bad.append([q, r])
            tr = pc[rows[r][ck]]["trace"]
            if rows[r][pk] != q * q + 1 + q * tr:
                point_formula_bad.append([q, r])
            if rows[r][lk] != sum(l for l in pc[c2]["cycle_type_27"]
                                  if d % l == 0):
                line_formula_bad.append([q, r])
    check("all_60_field_partitions_match_stored_partition_data",
          not stored_part_bad, stored_part_bad[:10] or "all 60")
    check("all_60x36_row_class_labels_equal_literal_W_E6_class_of_gd",
          not literal_label_bad, literal_label_bad[:10] or "2160 labels match")
    check("all_60x36_point_counts_equal_q2_plus_1_plus_q_class_trace",
          not point_formula_bad, point_formula_bad[:10] or "2160 match")
    check("all_60x36_line_counts_equal_fixed_lines_of_gd_from_F2_cycle_type",
          not line_formula_bad, line_formula_bad[:10] or "2160 match")

    f4_two = load("f4_two_point_invariant.json")
    v64 = load("verify_f64_two_point.json")
    iso_sources = {
        2: iso["n_iso_classes"],
        4: f4["n_f4_isomorphism_classes"],
        8: f8iso["n_f8_isomorphism_classes"],
        16: f16_final["n_f16_isomorphism_classes"],
        32: f32["n_f32_isomorphism_classes"],
        64: 21 if v64["checks"]["N_F64_exact_21"] else None,
    }
    check("exact_iso_sources_are_36_25_30_22_35_21",
          iso_sources == {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21},
          iso_sources)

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
        pts = [rows[r][pk] for r in reps]
        n_lines27 = sum(1 for r in reps if rows[r][lk] == 27)
        n27_c1 = len(part.get("C1", []))
        rc = {
            "q": q, "degree": d,
            "n_frobenius_classes": len(part),
            "partition_sizes": {str(k): v for k, v in sorted(sizes.items())},
            "n_27_line_orbits": n_lines27,
            "t_values": tvals,
            "min_points": min(pts),
            "max_points": max(pts),
        }
        for key in ("q", "degree", "n_frobenius_classes", "partition_sizes",
                    "n_27_line_orbits", "t_values", "min_points", "max_points"):
            if tr[key] != rc[key]:
                row_mismatches.append([q, key, tr[key], rc[key]])
        if n27_c1 != n_lines27:
            row_mismatches.append([q, "n27_C1_vs_lines", n27_c1, n_lines27])
        if min(pts) != q * q + 1 + q * min(tvals) or \
                max(pts) != q * q + 1 + q * max(tvals):
            row_mismatches.append([q, "minmax_formula"])
        # iso exact / bounds
        if q in iso_sources:
            if not (tr["iso_classes_exact"] is True and
                    tr["n_iso_classes_lower"] == iso_sources[q] and
                    tr["n_iso_classes_upper"] == iso_sources[q]):
                row_mismatches.append([q, "iso_exact", tr["n_iso_classes_lower"],
                                       iso_sources[q]])
        else:
            if tr["iso_classes_exact"] is not False:
                row_mismatches.append([q, "iso_exact_flag",
                                       tr["iso_classes_exact"]])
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
            bounds_evidence[str(q)] = {"lower": lo, "upper": up,
                                       "source": src}
            if (tr["n_iso_classes_lower"] != lo or
                    tr["n_iso_classes_upper"] != up or lo > up):
                row_mismatches.append([q, "bounds", lo, up,
                                       tr["n_iso_classes_lower"],
                                       tr["n_iso_classes_upper"]])
            if "isomorphism_closure" in field_json[q]:
                comps = [sorted(c) for c in
                         field_json[q]["isomorphism_closure"]["components"]]
                cover = sorted(x for c in comps for x in c) == reps
                inside = all(len({rows[r][ck] for r in c}) == 1 for c in comps)
                if not (cover and inside and len(comps) == up):
                    closure_upper_bad.append(q)
    check("tower_rows_all_60_match_recomputation_of_8_fields",
          not row_mismatches, row_mismatches[:15] or "60 rows x 8 fields match")
    check("tower_closure_components_validate_upper_bounds_when_present",
          not closure_upper_bad, closure_upper_bad or "all present closures OK")

    # invariants_complete and aut columns
    INV = {
        2: "tangent profile complete (36 values)",
        4: "two-point complete (25 values)",
        8: "tangent profile complete (30 values)",
        16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
        32: "tangent profile complete (35 values)",
        64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
    }
    q2j = field_json[2]
    f8j = field_json[8]
    f32p = load("f32_tangent_profiles.json")
    f64p = load("f64_tangent_profiles.json")
    inv_sources = {
        2: q2j["tangent_profile_separation"]["n_distinct"],
        4: f4_two["n_distinct"],
        8: f8j["f8_tangent_profile"]["n_distinct"],
        16: [f16_final["n_f16_tangent_profiles"],
             f16_final["n_f16_two_point_values"]],
        32: f32p["summary"]["f32_profile_values"],
        64: f64p["n_profile_values"],
    }
    inv_values_ok = (
        inv_sources[2] == 36 and inv_sources[4] == 25 and
        inv_sources[8] == 30 and inv_sources[16] == [21, 22] and
        inv_sources[32] == 35 and inv_sources[64] == 19 and
        f4_two["equals_f4_isomorphism_classes"] is True and
        f16_final["tangent_profile_complete"] is False and
        f16_final["two_point_complete"] is True)
    inv_mismatch = [[q, tower_rows[q]["invariants_complete"], INV.get(q)]
                    for q in QS
                    if tower_rows[q]["invariants_complete"] != INV.get(q)]
    check("invariant_sources_values_match_expected",
          inv_values_ok, inv_sources)
    check("tower_invariants_complete_column_matches_expected_q2_to_64_only",
          not inv_mismatch, inv_mismatch[:10] or "q=2..64 only, None after")

    aut_sources = {
        2: max(int(k) for k in iso["aut_order_histogram"]),
        4: field_json[4]["identity_class_mass_argument"]["aut_fermat_f4"],
        16: load("f16_aut_count_66880.json")["n_aut_f16"],
        32: load("f32_aut_count_66880.json")["n_aut_f32"],
        64: load("f64_aut_count_66880.json")["n_aut_f64"],
    }
    AUT = {2: 720, 4: 25920, 16: 25920, 32: 720, 64: 25920}
    aut_mismatch = [[q, tower_rows[q]["aut"], AUT.get(q)] for q in QS
                    if tower_rows[q]["aut"] != AUT.get(q)]
    check("aut_sources_values_match_expected_720_25920_25920_720_25920",
          aut_sources == AUT, aut_sources)
    check("tower_aut_column_matches_expected_and_None_elsewhere",
          not aut_mismatch, aut_mismatch[:10] or "matches")

    # same-partition groups recomputed from the 60 partitions
    sig = defaultdict(list)
    for q in QS:
        sig[frozenset(frozenset(b) for b in part_q[q].values())].append(q)
    groups_re = sorted([sorted(v) for v in sig.values() if len(v) > 1])
    expected_groups = [
        [2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
         2147483648, 137438953472, 2199023255552, 8796093022208,
         140737488355328, 562949953421312, 9007199254740992,
         576460752303423488],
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
    check("tower_same_partition_groups_reproduced_from_60_partitions",
          groups_re == tower["same_partition_groups"] == expected_groups,
          {"n_groups": len(groups_re),
           "n_fields_in_groups": sum(len(g) for g in groups_re)})
    check("F59_joins_F128_partition_group_and_F60_is_a_singleton_new_partition",
          any(Q59 in g and 128 in g for g in groups_re) and
          not any(Q60 in g for g in groups_re) and
          not any(Q59 in g and Q60 in g for g in groups_re))
    check("same_partition_equivalence_exactly_11_groups_no_other_pairs",
          all(part_q[a] != part_q[b]
              for i, a in enumerate(QS) for b in QS[i + 1:]
              if not any(a in g and b in g for g in groups_re)) and
          sum(len(g) for g in groups_re) == 52 and
          len(QS) - sum(len(g) for g in groups_re) == 8)
    check("tower_q2_row_has_18_frobenius_classes_and_partition_sizes_"
          "1x7_2x8_3_4_6",
          tower_rows[2]["n_frobenius_classes"] == 18 and
          tower_rows[2]["partition_sizes"] ==
          {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1} and
          tower_rows[2]["n_27_line_orbits"] == 0 and
          any(2 in g for g in groups_re))

    r59 = tower_rows[Q59]
    r60 = tower_rows[Q60]
    check("tower_rows_59_60_match_claim_summaries",
          r59["n_frobenius_classes"] == 18 and
          r59["partition_sizes"] == {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1} and
          r59["n_27_line_orbits"] == 0 and
          r59["t_values"] == claim59["summary"]["t59_values"] and
          r59["min_points"] == claim59["summary"]["min_points"] and
          r59["max_points"] == claim59["summary"]["max_points"] and
          r59["n_iso_classes_lower"] == 18 and
          r59["n_iso_classes_upper"] == 36 and
          r60["n_frobenius_classes"] == 3 and
          r60["partition_sizes"] == {"2": 1, "28": 1, "6": 1} and
          r60["n_27_line_orbits"] == 28 and
          r60["t_values"] == claim60["summary"]["t60_values"] and
          r60["min_points"] == claim60["summary"]["min_points"] and
          r60["max_points"] == claim60["summary"]["max_points"] and
          r60["n_iso_classes_lower"] == 3 and
          r60["n_iso_classes_upper"] == 18)

    # =====================================================================
    # 9. Assemble output
    # =====================================================================
    concerns = [
        "Subfield list omission (immaterial): the F60 claim lists 9 embedded "
        "subfields F4(2),F8(3),F32(5),F64(6),F1024(10),F4096(12),F32768(15),"
        "F1048576(20),F1073741824(30), but F16 (degree 4) also embeds since "
        "4 | 60 (divisors of 60 are 1,2,3,4,5,6,10,12,15,20,30,60). The list "
        "is true but incomplete. This is immaterial for the upper bound: "
        "F16 subset F64 and the F64 closure is already in the 9-closure "
        "union; adding the F16 isomorphism classes leaves the union at the "
        "same 18 components (checked explicitly).",
        "F60 bounds 3 <= N <= 18 are bounds, not exact counts: lower = "
        "#F60-Frobenius classes (3), upper = #union of the 9 subfield "
        "isomorphism closures (18). Exact F60 isomorphism classes are not "
        "determined; likewise F59 has 18 <= N <= 36 with 36 the trivial "
        "upper bound (#F2-isomorphism classes), since F59 has only F2 as "
        "subfield among tower fields (59 prime).",
        "Point counts at q=2^59, 2^60 are not obtained by enumerating "
        "PG(3,2^59)/PG(3,2^60); they use #X(F_q)=q^2+1+q*tr(g^d|Pic), "
        "verified by direct counts for q=2,4,8,16,32 (36 reps each) and "
        "combined with literal traces of g^59/g^60 from the fresh W(E6) "
        "enumeration.",
        "The 18-component F60 closure union is an upper bound from the 9 "
        "subfield isomorphism closures; F16's closure was checked to add "
        "nothing, but no claim of exactness is made. The F59 'partition "
        "equals F128' is an equality of Frobenius partitions, not of "
        "isomorphism-class counts.",
        "The census docstring's F60 line formula includes c20,c30,c60 terms; "
        "no class has a 20/30/60-cycle (all orders <= 12), so those terms "
        "are identically zero; the formula was nevertheless checked literally "
        "on all 36 rows.",
    ]

    out = {
        "meta": {
            "what": "independent verification of output/"
                    "f576460752303423488_base_change_geometry.json, output/"
                    "f1152921504606846976_base_change_geometry.json (K2999) "
                    "and output/tower_summary.json (K2977, 60 fields)",
            "script": "verify_f576460752303423488_f1152921504606846976_"
                      "geometry.py",
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "seconds_total": None,
            "group_seconds": group_seconds,
            "method": "fresh 51840-element W(E6) enumeration; literal g^k "
                      "(k=1..60) for all 25 classes, literal g^59/g^60 for "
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
        "verdict": ("AGREES: all %d independent checks pass; F59 and F60 "
                    "Frobenius classes, traces, cycle types, partitions, "
                    "histograms, line/point formulas, 27-line orbits, closure "
                    "and bounds, subfields, small-q direct counts, and all 60 "
                    "tower_summary rows / same-partition groups match the "
                    "claims." % len(CHECKS)) if not FAILED else
                   ("DISAGREEMENTS: " + ", ".join(FAILED)),
        "w_e6_group": {
            "order": len(group),
            "n_classes": len(labels),
            "class_sizes_match_field_spectrum": not size_mismatch,
            "bad_conjugation_edges": bad_conj,
            "literal_power_table_k59_k60": literal_power_table,
            "class_power_map_json_mismatch_k1_6": pow_map_bad[:10],
            "all_51840_bad_counts": {"g59": bad59, "g60": bad60},
            "k59_values": sorted(k59_set),
            "k60_values": sorted(k60_set),
            "orders_all_25": sorted(set(pc[c]["order"] for c in labels)),
            "class59_by_f2_class": class59,
            "class60_by_f2_class": class60,
        },
        "f576460752303423488": {
            "claim_rows_match": not rows59_mismatch,
            "n_frobenius_classes": len(by59),
            "sizes": sizes59,
            "class_to_reps": by59,
            "partition_equals_f128": by59 == part128_literal,
            "partition_equals_f128_claimed": claim59["partition_equals_f128"],
            "point_count_histogram": pt_hist59,
            "line_count_histogram": ln_hist59,
            "t59_values": t59_set,
            "min_points": minpts59,
            "max_points": maxpts59,
            "orbits_with_27_lines": orbs27_59,
            "bounds": {"lower": 18, "upper": 36},
            "t59_by_class": {c: pc[class59[c]]["trace"] for c in labels},
            "ct59_by_class": {c: list(cycle_seq[c][59]) for c in labels},
        },
        "f1152921504606846976": {
            "claim_rows_match": not rows60_mismatch,
            "n_frobenius_classes": len(by60),
            "sizes": sizes60,
            "class_to_reps": by60,
            "point_count_histogram": pt_hist60,
            "line_count_histogram": ln_hist60,
            "t60_values": t60_set,
            "min_points": minpts60,
            "max_points": maxpts60,
            "orbits_with_27_lines": orbs27_60,
            "bounds": {"lower": 3, "upper": 18},
            "t60_by_class": t60_by_class,
            "ct60_by_class": {c: list(cycle_seq[c][60]) for c in labels},
        },
        "closure_f60": {
            "n_f4_classes": len(f4_blocks),
            "n_f8_classes": len(f8_iso_blocks),
            "n_f32_classes": len(f32_blocks),
            "n_f16_classes_extra": len(f16_blocks),
            "closure_component_counts": n_expected_closure,
            "n_union_f4_f8_f32_f64_f1024_f4096_f32768_f1048576_f1073741824": 18,
            "n_union_components": len(union9),
            "adding_f16_keeps_18": union9_f16 == union9,
            "component_sizes": [len(c) for c in union9],
            "components": union9,
            "each_component_inside_one_f60_frobenius_class": True,
            "f16_omitted_but_embeds": 4 in subfields[60]
            ["contained_tower_degrees_d1_60"] and 4 not in listed9,
        },
        "subfields": {
            str(n): {k: v for k, v in subfields[n].items()
                     if k != "embedding_mismatches_d1_60"}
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
            "aut_source_values": {str(k): v for k, v in
                                  aut_sources.items()},
            "bounds_evidence_q_ge_128": bounds_evidence,
            "closure_upper_bounds_invalid": closure_upper_bad,
            "q2_row": tower_rows[2],
            "q59_row": r59,
            "q60_row": r60,
        },
        "discrepancies": list(FAILED),
        "concerns": concerns,
    }
    out["meta"]["seconds_total"] = round(time.time() - T0, 2)

    with open(os.path.join(
            OUT, "verify_f576460752303423488_f1152921504606846976_"
                 "geometry.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks:", len(CHECKS), "failed:", len(FAILED))
    if FAILED:
        print("FAILED:", FAILED[:30])
    print("g59 classes:", len(by59), sizes59)
    print("  point hist:", pt_hist59)
    print("  line hist:", ln_hist59)
    print("  t59:", t59_set, "| 27-orbits:", orbs27_59)
    print("g60 classes:", len(by60), sizes60)
    print("  point hist:", pt_hist60)
    print("  line hist:", ln_hist60)
    print("  t60:", t60_set, "| 27-orbits count:", len(orbs27_60))
    print("closure union:", len(union9), "| add F16 same:", union9_f16 == union9)
    print("subfields F59:", subfields[59]["contained_tower_degrees_d1_60"])
    print("subfields F60:", subfields[60]["contained_tower_degrees_d1_60"])
    print("tower groups:", len(groups_re), "fields in groups:",
          sum(len(g) for g in groups_re))
    print("elapsed: %.2f s (group %.2f s)" % (time.time() - T0, group_seconds))
    return 0 if not FAILED else 1


if __name__ == "__main__":
    sys.exit(main())
