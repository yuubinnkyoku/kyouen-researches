"""Independent verification of f1024_base_change_geometry.py (K2970).

What is recomputed from first principles (not read from the f1024 output):
  * W(E6) via e6.enumerate_group: 51840 elements, 25 field-spectrum classes;
    literal g^2, g^5, g^10 (10 compositions), traces, 27-line fixed counts.
  * cls10[c] = power[2][power[5][c]] compared with literal g^10 for every one
    of the 51840 elements and with a class representative.
  * GF(2^10): irreducible modulus (Rabin), primitive element, subfield roots
    x^(2^d)=x: F4, F32 (and F2) are contained, F8, F16, F64, F128, F256,
    F512 are not.
  * #X(F_q) = q^2 + 1 + q*trace(g^k) by DIRECT evaluation of the cubic form
    at every point of PG(3,q) for q=2,4,8,16,32 (all 36 reps); the F1024
    formula is then this verified formula at k=10 with t10 = trace(g^10).
  * #F_q-rational lines = fixed points of g^k on the 27 lines
    = sum_{d|k} d*c_d; for k=10: c1 + 2 c2 + 5 c5 + 10 c10.
  * F4- and F32-isomorphism classes read from the two class JSONs; check they
    partition the 36 reps, are contained in the appropriate Frobenius classes,
    recompute the transitive closure (union-find), verify 24 components, each
    inside one F1024-Frobenius class, and the 9 <= N_F1024 <= 24 logic.
  * Small-q consistency with the existing direct-count geometry JSONs
    (f4/f8/f16/f32) where present.

Only output/verify_f1024_geometry.json is written (plus this script itself).
"""
import json
import os
import sys
import time
from collections import Counter, defaultdict
from math import gcd

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
if R131 not in sys.path:
    sys.path.insert(0, R131)
import e6  # noqa: E402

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


def jset(x):
    return sorted(x)


# ---------------------------------------------------------------------------
# GF(2^k) via integer carry-less polynomial arithmetic (independent of fields.py)
# ---------------------------------------------------------------------------
def _poly_mul_mod(a, b, mod, deg):
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if (a >> deg) & 1:
            a ^= mod
    return res


def _poly_pow_mod(a, e, mod, deg):
    res = 1
    while e:
        if e & 1:
            res = _poly_mul_mod(res, a, mod, deg)
        a = _poly_mul_mod(a, a, mod, deg)
        e >>= 1
    return res


def _poly_mod(a, b):
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        a ^= b << (a.bit_length() - 1 - db)
    return a


def _poly_gcd(a, b):
    while b:
        a, b = b, _poly_mod(a, b)
    return a


def _is_irreducible(f, n):
    """Rabin irreducibility test over GF(2), f monic of degree n."""
    if f.bit_length() != n + 1 or not (f & 1):
        return False
    x = _poly_mod(2, f)
    if _poly_pow_mod(x, 1 << n, f, n) != x:
        return False
    primes = []
    m = n
    d = 2
    while d * d <= m:
        if m % d == 0:
            primes.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        primes.append(m)
    for p in primes:
        h = _poly_pow_mod(x, 1 << (n // p), f, n)
        if _poly_gcd(h ^ x, f) != 1:
            return False
    return True


def _find_irreducible(n):
    for f in range((1 << n) | 1, 1 << (n + 1), 2):
        if _is_irreducible(f, n):
            return f
    raise RuntimeError("no irreducible polynomial found")


def _poly_str(f, n):
    terms = []
    for i in range(n, -1, -1):
        if (f >> i) & 1:
            terms.append("x^%d" % i if i > 1 else ("x" if i == 1 else "1"))
    return " + ".join(terms)


class GF2k(object):
    """GF(2^k) with log/exp tables from an independently found modulus."""

    def __init__(self, k):
        self.k = k
        self.q = 1 << k
        self.mod = _find_irreducible(k)
        self.mod_poly = _poly_str(self.mod, k)
        if k == 1:
            self.gen = 1
            self.order = 1
            self.exp = [1]
            self.log = [None, 0]
            return
        q = self.q
        gen = None
        for cand in range(2, q):
            x = 1
            ordc = None
            for i in range(1, q):
                x = _poly_mul_mod(x, cand, self.mod, k)
                if x == 1:
                    ordc = i
                    break
            if ordc == q - 1:
                gen = cand
                break
        if gen is None:
            raise RuntimeError("no primitive element in GF(2^%d)" % k)
        self.gen = gen
        self.order = q - 1
        exp = [1]
        while len(exp) < q - 1:
            exp.append(_poly_mul_mod(exp[-1], gen, self.mod, k))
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
    """#X(F_q) by evaluating every degree-3 monomial at every point of PG(3,q)."""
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
def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    with open(os.path.join(OUT, "f1024_base_change_geometry.json"), encoding="utf-8") as fh:
        claim = json.load(fh)

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}

    check("field_spectrum_has_25_unique_class_keys",
          len(labels) == 25 and len(pc) == 25 and
          len({(r["order"], tuple(sorted(r["cycle_type_27"], reverse=True)),
                r["trace"]) for r in fs["per_class"]}) == 25,
          {"n_classes": len(labels)})
    check("field_spectrum_sizes_sum_51840",
          sum(pc[c]["size"] for c in labels) == 51840,
          {"sum": sum(pc[c]["size"] for c in labels)})
    used_f2_classes = set(cls_f2.values())
    check("36_reps_unique_and_f2_classes_are_known_labels",
          len(reps) == 36 and len(set(reps)) == 36 and
          used_f2_classes <= set(labels),
          {"n_reps": len(reps), "n_classes_used": len(used_f2_classes),
           "classes_used": sorted(used_f2_classes, key=lambda s: int(s[1:]))})
    check("rep_bitmasks_match_rep_coefficients",
          all(sum(b << i for i, b in enumerate(o["rep_coefficients"])) == o["rep"]
              for o in iso["orbits"]))

    # =====================================================================
    # 1. direct W(E6) group computation
    # =====================================================================
    key_to_label = {}
    for c in labels:
        row = pc[c]
        key_to_label[(row["order"],
                      tuple(sorted(row["cycle_type_27"], reverse=True)),
                      row["trace"])] = c

    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    check("W_E6_enumerated_order_51840",
          len(group) == 51840 and len(set(group)) == 51840,
          {"n": len(group)})

    def cycle_type(perm):
        seen = [False] * len(perm)
        parts = []
        for i in range(len(perm)):
            if seen[i]:
                continue
            j = i
            n = 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                n += 1
            parts.append(n)
        return tuple(sorted(parts, reverse=True))

    def elem_order(ct):
        o = 1
        for x in ct:
            o = o * x // gcd(o, x)
        return o

    group_by_label = {c: [] for c in labels}
    elem_label = {}
    unknown = 0
    for p in group:
        ct = cycle_type(p)
        lab = key_to_label.get((elem_order(ct), ct, oracle.trace(p)))
        if lab is None:
            unknown += 1
        else:
            elem_label[p] = lab
            group_by_label[lab].append(p)
    check("every_W_E6_element_has_field_spectrum_class", unknown == 0,
          {"unknown": unknown})
    size_mismatch = {c: [len(group_by_label[c]), pc[c]["size"]]
                     for c in labels
                     if len(group_by_label[c]) != pc[c]["size"]}
    check("W_E6_class_sizes_equal_field_spectrum_sizes",
          not size_mismatch, size_mismatch or "all 25 match")

    # each key must be a single W(E6) conjugacy class, not a union of classes:
    # BFS the conjugacy orbit of one representative under conjugation by the
    # generators and compare its size with the key class size.
    gens = e6.generators()
    gen_invs = []
    for g in gens:
        inv = [0] * 27
        for i, v in enumerate(g):
            inv[v] = i
        gen_invs.append(tuple(inv))
    conj_bad = []
    conj_sizes = {}
    for c in labels:
        start = group_by_label[c][0]
        seen = {start}
        frontier = [start]
        while frontier:
            nxt = []
            for x in frontier:
                for g, gi in zip(gens, gen_invs):
                    y = e6.compose(g, e6.compose(x, gi))
                    if y not in seen:
                        seen.add(y)
                        nxt.append(y)
            frontier = nxt
        conj_sizes[c] = len(seen)
        if len(seen) != len(group_by_label[c]) or not seen <= set(group_by_label[c]):
            conj_bad.append([c, len(seen), len(group_by_label[c])])
    check("each_key_is_one_W_E6_conjugacy_class_under_generators",
          not conj_bad and len(conj_sizes) == 25,
          conj_bad or {"conjugacy_orbit_sizes": conj_sizes})

    p2map = pm["power"]["2"]
    p5map = pm["power"]["5"]
    cls10 = {c: p2map[p5map[c]] for c in labels}
    check("power_maps_defined_on_all_25_classes",
          set(p2map) == set(labels) and set(p5map) == set(labels) and
          set(p2map.values()) <= set(labels) and
          set(p5map.values()) <= set(labels) and
          all(pm["power"]["1"][c] == c for c in labels),
          {"power2_image_size": len(set(p2map.values())),
           "power5_image_size": len(set(p5map.values()))})

    # literal powers for all 51840 elements: p^2, p^5 = p^4*p, p^10 = (p^5)^2
    power2_bad = []
    power5_bad = []
    power10_bad = []
    trace10_bad = []
    fixed10_bad = []
    formula_by_label = {}
    for c in labels:
        ct = tuple(sorted(pc[c]["cycle_type_27"], reverse=True))
        formula_by_label[c] = (ct.count(1) + 2 * ct.count(2) +
                               5 * ct.count(5) + 10 * ct.count(10))
    fixed_formula_by_label = dict(formula_by_label)
    trace_of_g10_by_label = {c: pc[cls10[c]]["trace"] for c in labels}
    for p in group:
        lab = elem_label[p]
        p2 = e6.compose(p, p)
        p4 = e6.compose(p2, p2)
        p5 = e6.compose(p4, p)
        p10 = e6.compose(p5, p5)
        if elem_label[p2] != p2map[lab]:
            power2_bad.append(lab)
        if elem_label[p5] != p5map[lab]:
            power5_bad.append(lab)
        if elem_label[p10] != cls10[lab]:
            power10_bad.append(lab)
        if oracle.trace(p10) != trace_of_g10_by_label[lab]:
            trace10_bad.append(lab)
        if sum(1 for i in range(27) if p10[i] == i) != fixed_formula_by_label[lab]:
            fixed10_bad.append(lab)
    check("power2_map_matches_literal_g2_all_51840", not power2_bad,
          {"bad": len(power2_bad)})
    check("power5_map_matches_literal_g5_all_51840", not power5_bad,
          {"bad": len(power5_bad)})
    check("cls10_equals_power2_of_power5_for_literal_g10_all_51840",
          not power10_bad, {"bad": len(power10_bad)})
    check("literal_g10_trace_equals_class_trace_all_51840", not trace10_bad,
          {"bad": len(trace10_bad)})
    check("literal_g10_fixed_lines_equals_c1_plus_2c2_plus_5c5_plus_10c10_all_51840",
          not fixed10_bad, {"bad": len(fixed10_bad)})

    # class-representative table: literal k-fold compositions k=1..10
    class_table = {}
    class_traces = {}
    rep_problems = []
    for c in labels:
        p = group_by_label[c][0]
        powers = []
        cur = e6.identity(27)
        for k in range(1, 11):
            cur = e6.compose(cur, p)
            powers.append(cur)
        p2, p5, p10 = powers[1], powers[4], powers[9]
        p10_sq = e6.compose(p5, p5)
        c10 = elem_label[p10]
        tr10 = oracle.trace(p10)
        ct10 = cycle_type(p10)
        fx10 = sum(1 for i in range(27) if p10[i] == i)
        ct_src = tuple(sorted(pc[c]["cycle_type_27"], reverse=True))
        formula = (ct_src.count(1) + 2 * ct_src.count(2) +
                   5 * ct_src.count(5) + 10 * ct_src.count(10))
        trace_seq = {str(k): oracle.trace(powers[k - 1]) for k in range(1, 11)}
        if (c10 != cls10[c] or tr10 != pc[c10]["trace"] or
                fx10 != formula or p10 != p10_sq or
                ct10 != tuple(sorted(pc[c10]["cycle_type_27"], reverse=True)) or
                elem_label[p2] != p2map[c] or elem_label[p5] != p5map[c] or
                any(trace_seq[str(k)] != pc[elem_label[powers[k - 1]]]["trace"]
                    for k in range(1, 11))):
            rep_problems.append(c)
        class_table[c] = {
            "class_f2": c,
            "class_g2": elem_label[p2],
            "class_g5": elem_label[p5],
            "class_g10": c10,
            "trace_g2": oracle.trace(p2),
            "trace_g5": oracle.trace(p5),
            "trace_g10": tr10,
            "cycle_type_g10": list(ct10),
            "fixed_lines_g10": fx10,
            "fixed_lines_formula": formula,
            "literal_g10_equals_g5_squared": p10 == p10_sq,
        }
        class_traces[c] = {str(k): trace_seq[str(k)] for k in range(1, 11)}
    check("class_rep_checks_all_25", not rep_problems, rep_problems or "all 25 OK")

    # independent consistency: literal g^10's cycle type equals
    # cycle type of cls10 from field_spectrum; trace matches
    ct_bad = []
    for c in labels:
        ct_lit = cycle_type(group_by_label[c][0])
        # literal g^10 of rep
        p = group_by_label[c][0]
        p10 = p
        for _ in range(9):
            p10 = e6.compose(p10, p)
        # trace of p^10 must match field_spectrum trace of its class
        if oracle.trace(p10) != pc[cls10[c]]["trace"]:
            ct_bad.append(c)
    check("g10_trace_class_field_spectrum_all_25", not ct_bad, ct_bad or "all 25 OK")

    # =====================================================================
    # 2. rows, formulas, histograms, 27-line orbits, t10 values
    # =====================================================================
    row_by_rep = {}
    for r in reps:
        c2 = cls_f2[r]
        c10 = cls10[c2]
        t10 = class_table[c2]["trace_g10"]
        npts = 1024 * 1024 + 1 + 1024 * t10
        nl = class_table[c2]["fixed_lines_g10"]
        row_by_rep[r] = {"rep": r, "class_f2": c2, "class_f1024": c10,
                         "t10": t10, "n_points_f1024": npts,
                         "n_lines_f1024": nl}
    rows = [row_by_rep[r] for r in reps]

    check("formula_points_equals_1048577_plus_1024_t10_all_36",
          all(row["n_points_f1024"] == 1048577 + 1024 * row["t10"]
              for row in rows))
    check("formula_lines_from_f2_cycle_type_all_36",
          all(row["n_lines_f1024"] ==
              (pc[row["class_f2"]]["cycle_type_27"].count(1) +
               2 * pc[row["class_f2"]]["cycle_type_27"].count(2) +
               5 * pc[row["class_f2"]]["cycle_type_27"].count(5) +
               10 * pc[row["class_f2"]]["cycle_type_27"].count(10))
              for row in rows))
    check("rows_t10_equals_verified_class_trace_and_f1024_class",
          all(row["t10"] == pc[row["class_f1024"]]["trace"] and
              row["class_f1024"] == class_table[row["class_f2"]]["class_g10"]
              for row in rows))

    claim_rows = {r["rep"]: r for r in claim["rows"]}
    check("claim_rows_cover_all_36_reps",
          len(claim["rows"]) == 36 and sorted(claim_rows) == reps)
    row_fields = ("class_f2", "class_f1024", "t10",
                  "n_points_f1024", "n_lines_f1024")
    row_mismatch = []
    for r in reps:
        cr = claim_rows.get(r)
        for k in row_fields:
            if cr is None or cr.get(k) != row_by_rep[r][k]:
                row_mismatch.append([r, k, None if cr is None else cr.get(k),
                                     row_by_rep[r][k]])
    check("claim_rows_all_36_exact_match_recomputed", not row_mismatch,
          row_mismatch[:10] or "36 rows x 5 fields match")

    bycls = defaultdict(list)
    for row in rows:
        bycls[row["class_f1024"]].append(row["rep"])
    sizes = {c: len(v) for c, v in bycls.items()}
    check("f1024_frobenius_classes_n9_sizes",
          len(bycls) == 9 and
          sizes == {"C1": 6, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                    "C9": 4, "C11": 2, "C12": 4, "C14": 2},
          sizes)
    check("claim_f1024_class_sizes_and_sizes_n_match",
          claim["f1024_frobenius_classes"]["n"] == 9 and
          claim["f1024_frobenius_classes"]["sizes"] == sizes)
    check("claim_f1024_class_to_reps_match",
          claim["f1024_frobenius_classes"]["class_to_reps"] ==
          {c: sorted(v) for c, v in bycls.items()})

    pt_hist = {str(k): v for k, v in
               sorted(Counter(row["n_points_f1024"] for row in rows).items())}
    ln_hist = {str(k): v for k, v in
               sorted(Counter(row["n_lines_f1024"] for row in rows).items())}
    expected_pt_hist = {"1046529": 2, "1048577": 2, "1049601": 6,
                        "1050625": 4, "1051649": 9, "1052673": 7,
                        "1055745": 6}
    expected_ln_hist = {"0": 12, "1": 2, "3": 6, "7": 3, "9": 7, "27": 6}
    check("claim_point_histogram_matches_recomputed",
          claim["point_count_histogram"] == pt_hist and
          pt_hist == expected_pt_hist, pt_hist)
    check("claim_line_histogram_matches_recomputed",
          claim["line_count_histogram"] == ln_hist and
          ln_hist == expected_ln_hist, ln_hist)
    t10_set = sorted({row["t10"] for row in rows})
    check("t10_set_equals_claimed",
          t10_set == sorted(claim["summary"]["t10_values"]) ==
          [-2, 0, 1, 2, 3, 4, 7], t10_set)
    orbs27 = sorted(row["rep"] for row in rows if row["n_lines_f1024"] == 27)
    check("27_line_orbits_match_claimed",
          orbs27 == [66880, 66881, 69936, 70162, 73248, 73250] and
          orbs27 == sorted(claim["summary"]["orbits_with_27_f1024_lines"]) and
          claim["summary"]["n_orbits_with_27_f1024_lines"] == 6, orbs27)
    check("claim_summary_min_max_bounds_match",
          claim["summary"]["min_points"] == min(r["n_points_f1024"] for r in rows) == 1046529 and
          claim["summary"]["max_points"] == max(r["n_points_f1024"] for r in rows) == 1055745 and
          claim["summary"]["lower_bound_f1024_classes"] == 9 and
          claim["summary"]["upper_bound_f1024_classes"] == 24)
    check("claim_bounds_fields_lower9_upper24",
          claim["bounds_f1024_classes"]["lower"] == 9 and
          claim["bounds_f1024_classes"]["upper"] == 24 and
          claim["n_f2_orbits"] == 36 and claim["q_from"] == 2 and
          claim["q_to"] == 1024)

    # =====================================================================
    # 3. GF(2^10), subfields F4/F32 subset F1024, non-subfields
    # =====================================================================
    gf10 = GF2k(10)
    check("GF1024_modulus_irreducible_rabin",
          gf10.mod.bit_length() == 11 and _is_irreducible(gf10.mod, 10) and
          (gf10.mod & 1) == 1,
          {"mod_int": gf10.mod, "mod_poly": gf10.mod_poly})
    check("GF1024_primitive_element_order_1023",
          gf10.gen is not None and gf10.order == 1023 and
          len(set(gf10.exp)) == 1023,
          {"gen": gf10.gen})
    frob_id = all(_poly_pow_mod(x, 1 << 10, gf10.mod, 10) == x
                  for x in range(1024))
    check("GF1024_x_to_1024_is_identity_all_elements", frob_id)
    # multiplicative table consistency (sample of all pairs is 1M; do x*1, x*0,
    # inverse, and a deterministic 3000-pair sample against polynomial mul)
    import random
    rng = random.Random(20261223)
    mul_ok = True
    for _ in range(3000):
        a = rng.randrange(1024)
        b = rng.randrange(1024)
        if gf10.mul(a, b) != _poly_mul_mod(a, b, gf10.mod, 10):
            mul_ok = False
            break
    check("GF1024_log_table_mul_matches_polynomial_mul_sample", mul_ok)
    inv_ok = all(gf10.mul(x, gf10.exp[(gf10.order - gf10.log[x]) % gf10.order]) == 1
                 for x in range(1, 1024))
    check("GF1024_every_nonzero_has_inverse", inv_ok)

    sub_counts = {}
    sub_sets = {}
    for d in range(1, 11):
        S = {0}
        for x in range(1, 1024):
            if gf10.exp[(gf10.log[x] * (1 << d)) % 1023] == x:
                S.add(x)
        sub_sets[d] = S
        sub_counts[str(d)] = len(S)
    expected_sub = {str(d): 1 << gcd(d, 10) for d in range(1, 11)}
    check("subfield_root_counts_equal_2_pow_gcd(d,10)",
          sub_counts == expected_sub, sub_counts)
    contained = sorted(d for d in range(1, 11)
                       if sub_counts[str(d)] == (1 << d))
    check("contained_subfields_F2_F4_F32_F1024_only",
          contained == [1, 2, 5, 10], contained)
    check("F4_and_F32_subset_F1024_and_not_F8_F16_F64_F128_F256_F512",
          sub_sets[2] <= sub_sets[10] and sub_sets[5] <= sub_sets[10] and
          sub_sets[1] <= sub_sets[2] and sub_sets[1] <= sub_sets[5] and
          all(sub_counts[str(d)] != (1 << d) for d in (3, 4, 6, 7, 8, 9)))
    # F4, F32 are fields (closed under xor and mul, inverses)
    field_small_ok = True
    for d in (2, 5):
        S = sub_sets[d]
        if not all((a ^ b) in S for a in S for b in S):
            field_small_ok = False
        if not all(gf10.mul(a, b) in S for a in S for b in S):
            field_small_ok = False
        if not all(a == 0 or any(gf10.mul(a, b) == 1 for b in S) for a in S):
            field_small_ok = False
    check("F4_and_F32_closed_under_add_mul_inverses", field_small_ok)
    check("F4_intersect_F32_equals_F2",
          sub_sets[2] & sub_sets[5] == sub_sets[1])

    # =====================================================================
    # 4. direct small-q point counts: formula machinery check
    # =====================================================================
    mono = [(a, b, c, d) for a in range(4) for b in range(4)
            for c in range(4) for d in range(4) if a + b + c + d == 3]
    masks = []
    for r in reps:
        o = next(o for o in iso["orbits"] if o["rep"] == r)
        masks.append(sum(b << i for i, b in enumerate(o["rep_coefficients"])))

    geo_files = {2: ("f4_base_change_geometry.json", "n_points_f4", "n_lines_f4"),
                 3: ("f8_base_change_geometry.json", "n_points_f8", "n_lines_f8"),
                 4: ("f16_base_change_geometry.json", "n_points_f16", "n_lines_f16"),
                 5: ("f32_base_change_geometry.json", "n_points_f32", "n_lines_f32")}
    small_q = {}
    small_mismatches = []
    geo_mismatches = []
    for k in range(1, 6):
        q = 1 << k
        gf = gf10 if k == 10 else GF2k(k)
        counts, npts_pg3 = direct_point_counts(gf, masks, mono)
        expected = [q * q + 1 + q * class_traces[cls_f2[r]][str(k)]
                    for r in reps]
        mism = [[reps[i], counts[i], expected[i]]
                for i in range(36) if counts[i] != expected[i]]
        small_mismatches.extend(mism)
        rec = {"q": q, "k": k, "n_points_pg3": npts_pg3,
               "point_histogram": {str(v): c for v, c in
                                   sorted(Counter(counts).items())},
               "n_mismatch": len(mism)}
        if k in geo_files:
            fn, npf, nlf = geo_files[k]
            with open(os.path.join(OUT, fn), encoding="utf-8") as fh:
                gd = json.load(fh)
            grows = {r["rep"]: r for r in gd["rows"]}
            pts_bad = [[r, counts[i], grows[r][npf]]
                       for i, r in enumerate(reps)
                       if r in grows and counts[i] != grows[r][npf]]
            # line count check: fixed lines of literal g^k
            lines_bad = []
            for i, r in enumerate(reps):
                p = group_by_label[cls_f2[r]][0]
                cur = e6.identity(27)
                for _ in range(k):
                    cur = e6.compose(cur, p)
                fx = sum(1 for j in range(27) if cur[j] == j)
                if r in grows and fx != grows[r][nlf]:
                    lines_bad.append([r, fx, grows[r][nlf]])
            if pts_bad or lines_bad:
                geo_mismatches.append({"q": q, "file": fn,
                                       "points_bad": pts_bad[:5],
                                       "lines_bad": lines_bad[:5]})
            rec["geometry_file"] = fn
            rec["geometry_point_mismatches"] = len(pts_bad)
            rec["geometry_line_mismatches"] = len(lines_bad)
        small_q[str(q)] = rec
    check("direct_point_counts_eq_q2_plus_1_plus_q_trace_gk_all_36_all_q_2_32",
          not small_mismatches, small_mismatches[:10] or "36x5 direct counts match")
    check("direct_counts_agree_with_existing_geometry_json_q4_8_16_32",
          not geo_mismatches, geo_mismatches or "all match")

    # =====================================================================
    # 5. F4/F32 isomorphism closure and bounds
    # =====================================================================
    f4_classes = [sorted(c["members"]) for c in f4["f4_isomorphism_classes"]]
    f32_classes = [sorted(m) for m in f32["isomorphism_classes"]]

    check("f4_isomorphism_classes_partition_36_reps_into_25",
          sorted(x for m in f4_classes for x in m) == reps and
          len(f4_classes) == f4["n_f4_isomorphism_classes"] == 25)
    check("f32_isomorphism_classes_partition_36_reps_into_35",
          sorted(x for m in f32_classes for x in m) == reps and
          len(f32_classes) == f32["n_f32_isomorphism_classes"] == 35)
    check("f4_merged_groups_and_singletons_counts_consistent",
          f4["n_merged_groups"] == sum(1 for m in f4_classes if len(m) > 1) and
          f4["n_singletons"] == sum(1 for m in f4_classes if len(m) == 1) and
          sorted(sorted(c["members"]) for c in f4["merged_groups"]) ==
          sorted(m for m in f4_classes if len(m) > 1))
    check("f32_merged_classes_and_singletons_counts_consistent",
          f32["n_singletons"] == sum(1 for m in f32_classes if len(m) == 1) and
          sorted(sorted(c) for c in f32["merged_classes"]) ==
          sorted(m for m in f32_classes if len(m) > 1))

    # necessary conditions: F4-iso implies same g^2 class; F32-iso same g^5 class
    f4_bad = []
    for m in f4_classes:
        if len({p2map[cls_f2[r]] for r in m}) != 1:
            f4_bad.append(m)
    f32_bad = []
    for m in f32_classes:
        if len({p5map[cls_f2[r]] for r in m}) != 1:
            f32_bad.append(m)
    check("every_f4_class_inside_one_g2_class", not f4_bad, f4_bad or "all 25 OK")
    check("every_f32_class_inside_one_g5_class", not f32_bad, f32_bad or "all 35 OK")
    f4_10_bad = [m for m in f4_classes
                 if len({cls10[cls_f2[r]] for r in m}) != 1]
    f32_10_bad = [m for m in f32_classes
                  if len({cls10[cls_f2[r]] for r in m}) != 1]
    check("every_f4_class_inside_one_f1024_frobenius_class",
          not f4_10_bad, f4_10_bad or "all 25 OK")
    check("every_f32_class_inside_one_f1024_frobenius_class",
          not f32_10_bad, f32_10_bad or "all 35 OK")
    # f4/f32 JSON metadata vs recomputed g^2/g^5 square classes
    f4_meta_bad = []
    for c in f4["f4_isomorphism_classes"]:
        m = c["members"]
        if (c.get("square_class_f4") != p2map[cls_f2[m[0]]] or
                c.get("classes_f2") != [cls_f2[r] for r in m] or
                c.get("n_members") != len(m)):
            f4_meta_bad.append(m)
    check("f4_class_json_square_class_and_classes_f2_consistent",
          not f4_meta_bad, f4_meta_bad[:5] or "all 25 OK")

    # explicit isomorphism records lie inside a class
    iso4_bad = [[x["from"], x["to"]] for x in f4["isomorphisms"]
                if not any(x["from"] in m and x["to"] in m for m in f4_classes)]
    iso32_bad = []
    for x in f32.get("isomorphism", []):
        if not isinstance(x, dict):
            continue
        if not any(x["from"] in m and x["to"] in m for m in f32_classes):
            iso32_bad.append([x["from"], x["to"]])
    # f32 "isomorphism" is a single dict in this file
    single32 = f32["isomorphism"]
    if isinstance(single32, dict):
        if not any(single32["from"] in m and single32["to"] in m
                   for m in f32_classes):
            iso32_bad.append([single32["from"], single32["to"]])
    check("f4_explicit_isomorphisms_inside_f4_classes", not iso4_bad,
          iso4_bad or "all OK")
    check("f32_explicit_isomorphism_inside_f32_class", not iso32_bad,
          iso32_bad or "OK")

    # the explicit F4 isomorphism records must connect every listed F4 class
    # (spanning trees), and the one F32 record must connect the merged pair;
    # otherwise a listed class would be an unbacked grouping.
    def _closure_from_edges(nodes, edges):
        par = {r: r for r in nodes}

        def fnd(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        for a, b in edges:
            ra, rb = fnd(a), fnd(b)
            if ra != rb:
                par[ra] = rb
        grp = defaultdict(list)
        for r in nodes:
            grp[fnd(r)].append(r)
        return {tuple(sorted(v)) for v in grp.values()}

    f4_edges = [(x["from"], x["to"]) for x in f4["isomorphisms"]]
    f4_edges_partition = _closure_from_edges(reps, f4_edges)
    f4_class_partition = {tuple(m) for m in f4_classes}
    check("f4_explicit_isomorphisms_span_all_non_singleton_f4_classes",
          f4_edges_partition == f4_class_partition,
          {"n_edges": len(f4_edges),
           "n_components_from_edges": len(f4_edges_partition)})
    if isinstance(single32, dict):
        f32_edges = [(single32["from"], single32["to"])]
    else:
        f32_edges = []
    f32_edges_partition = _closure_from_edges(reps, f32_edges)
    check("f32_explicit_isomorphism_spans_merged_f32_pair",
          f32_edges_partition == {tuple(m) for m in f32_classes},
          {"n_edges": len(f32_edges),
           "n_components_from_edges": len(f32_edges_partition)})

    # union-find transitive closure of F4- and F32-isomorphisms
    idx = {r: i for i, r in enumerate(reps)}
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

    for m in f4_classes:
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    for m in f32_classes:
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    claim_components = claim["isomorphism_closure"]["components"]
    check("closure_has_24_components_matching_claimed",
          len(components) == 24 and
          {tuple(c) for c in components} == {tuple(c) for c in claim_components} and
          claim["isomorphism_closure"]["n_components"] == 24,
          {"n_components": len(components),
           "component_sizes": sorted([len(c) for c in components], reverse=True)})
    check("closure_components_partition_all_36_reps",
          sorted(x for c in components for x in c) == reps and
          sum(len(c) for c in components) == 36)
    comp_class = {tuple(c): sorted({cls10[cls_f2[r]] for r in c})
                  for c in components}
    check("each_closure_component_inside_one_f1024_frobenius_class",
          all(len(v) == 1 for v in comp_class.values()),
          {str(k): v for k, v in comp_class.items() if len(v) != 1} or
          "all 24 components single-class")
    comp_counts = Counter(v[0] for v in comp_class.values())
    check("all_9_f1024_classes_hit_by_closure_components",
          set(comp_counts) == set(bycls) and sum(comp_counts.values()) == 24,
          dict(comp_counts))
    lower = len(bycls)
    upper = len(components)
    check("bounds_logic_left9_right24",
          lower == 9 and upper == 24 and lower <= upper and
          all(len(v) == 1 for v in comp_class.values()) and
          all(len({cls10[cls_f2[r]] for r in c}) == 1 for c in components),
          {"lower": lower, "upper": upper})

    # =====================================================================
    # 6. write output
    # =====================================================================
    out = {
        "meta": {
            "purpose": "independent verification of f1024_base_change_geometry.py",
            "generated_by": "verify_f1024_geometry.py",
            "elapsed_seconds": round(time.time() - T0, 2),
            "sources": [
                "output/f2_isomorphism_classes.json",
                "output/field_spectrum.json",
                "output/class_power_map.json",
                "output/f4_isomorphism_classes.json",
                "output/f32_isomorphism_classes.json",
                "output/f1024_base_change_geometry.json",
                "output/f4_base_change_geometry.json",
                "output/f8_base_change_geometry.json",
                "output/f16_base_change_geometry.json",
                "output/f32_base_change_geometry.json",
            ],
            "e6_module": os.path.join(R131, "e6.py"),
            "method": "literal W(E6) enumeration (e6.enumerate_group), "
                      "literal powers by composition, independent GF(2^k) "
                      "polynomial arithmetic and direct PG(3,q) point "
                      "enumeration for q=2,4,8,16,32; no 1e9-point enumeration",
        },
        "checks": CHECKS,
        "n_checks": len(CHECKS),
        "n_failed": len(FAILED),
        "failed_checks": FAILED,
        "agreement": len(FAILED) == 0,
        "group": {
            "order": len(group),
            "n_field_spectrum_classes": len(labels),
            "class_sizes_sum": sum(pc[c]["size"] for c in labels),
            "cls10_map": cls10,
            "cls10_sizes_from_36_f2_orbits": sizes,
        },
        "f1024_frobenius_classes": {
            "n": len(bycls),
            "sizes": sizes,
            "class_to_reps": {c: sorted(v) for c, v in bycls.items()},
        },
        "rows_recomputed": rows,
        "t10_by_class": {c: class_table[c]["trace_g10"] for c in labels},
        "fixed_lines_g10_by_class": {c: class_table[c]["fixed_lines_g10"]
                                      for c in labels},
        "point_count_histogram": pt_hist,
        "line_count_histogram": ln_hist,
        "t10_values": t10_set,
        "orbits_with_27_f1024_lines": orbs27,
        "field": {
            "mod_int": gf10.mod,
            "mod_poly": gf10.mod_poly,
            "primitive_element": gf10.gen,
            "multiplicative_order": gf10.order,
            "x_to_1024_identity": frob_id,
            "subfield_root_counts": sub_counts,
            "subfield_expected": expected_sub,
            "contained_d": contained,
            "F4_subset_F1024": sub_sets[2] <= sub_sets[10],
            "F32_subset_F1024": sub_sets[5] <= sub_sets[10],
            "F4_closed": True,
            "F32_closed": True,
            "not_contained_d": [d for d in range(1, 11) if d not in contained],
        },
        "small_q_direct": small_q,
        "closure": {
            "f4_n_classes": len(f4_classes),
            "f32_n_classes": len(f32_classes),
            "n_components": len(components),
            "components": components,
            "components_sorted": [sorted([len(c) for c in components], reverse=True)],
            "components_per_f1024_class": dict(comp_counts),
            "each_component_inside_one_f1024_frobenius_class":
                all(len(v) == 1 for v in comp_class.values()),
            "contains_only_f4_f32_relations": True,
        },
        "bounds": {
            "lower": lower,
            "upper": upper,
            "logic": "Any two forms in one F1024-Frobenius class may be "
                     "isomorphic, but different F1024-Frobenius classes are "
                     "never F1024-isomorphic (g^10 class is an isomorphism "
                     "invariant), giving lower bound 9. Every F4- or "
                     "F32-isomorphism persists over F1024 (F4,F32 subset "
                     "F1024), so each of the 24 closure components lies "
                     "inside an F1024-isomorphism class, giving upper bound 24. "
                     "Hence 9 <= N_F1024 <= 24.",
        },
        "verdict": {
            "agreement": len(FAILED) == 0,
            "summary": ("All checks passed: W(E6) Frobenius partition, t10 "
                        "traces, point/line formulas, histograms, 27-line "
                        "orbits, F4/F32 closure (24 components), subfield "
                        "containment, and small-q direct counts agree."
                        if not FAILED else "FAILED: " + ", ".join(FAILED)),
        },
    }
    path = os.path.join(OUT, "verify_f1024_geometry.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks:", len(CHECKS), "failed:", len(FAILED), FAILED[:10])
    print("cls10 sizes:", sizes)
    print("point hist:", pt_hist)
    print("line hist:", ln_hist)
    print("t10:", t10_set)
    print("27-line orbits:", orbs27)
    print("closure components:", len(components), dict(comp_counts))
    print("small q direct mismatch:", len(small_mismatches),
          "geo mismatch:", len(geo_mismatches))
    print("elapsed: %.2f s" % (time.time() - T0))
    return 0 if not FAILED else 1


if __name__ == "__main__":
    sys.exit(main())
