"""Independent verification of base_change_correlation.py / its JSON (K3073).

This script ONLY reads the repository.  It writes its own artifacts to
C:\\Users\\yuubi\\zeta_round7\\.  All group-theoretic and moment computations
below are written from scratch from the raw data sources; nothing is imported
from the experiment code.

Data sources read (all under ...\\w3q-sixer-stabilizer-20261218\\output):
  field_spectrum.json, we6_set_census.json, w_e6_character_table.json,
  f2_isomorphism_classes.json, base_change_correlation.json (claim target).
"""
import hashlib
import json
import math
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

EXP = Path(r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218")
OUT = EXP / "output"
SCRATCH = Path(r"C:\Users\yuubi\zeta_round7")
W = 51840
QS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37,
      41, 43, 49, 64, 128]
DS = list(range(2, 13))
LABELS = ["C%d" % i for i in range(1, 26)]
SCHEME_ORDER = ["lines27", "ds36", "tri45", "sixers72", "int135", "skew216",
                "pairs351", "flags135", "sixerline432", "dsline432"]


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# ---------------------------------------------------------------- load
fs = json.loads((OUT / "field_spectrum.json").read_text(encoding="utf-8"))
cen = json.loads((OUT / "we6_set_census.json").read_text(encoding="utf-8"))
ctbl = json.loads((OUT / "w_e6_character_table.json").read_text(encoding="utf-8"))
iso = json.loads((OUT / "f2_isomorphism_classes.json").read_text(encoding="utf-8"))
bc = json.loads((OUT / "base_change_correlation.json").read_text(encoding="utf-8"))

pc = {e["short_label"]: e for e in fs["per_class"]}
schemes = list(cen["schemes"])
ctypes = cen["cycle_types"]
chi = ctbl["character_values"]
chi_labels = ctbl["labels"]
degrees = ctbl["degrees"]
sizes = {c: int(pc[c]["size"]) for c in LABELS}
ct27 = {c: list(pc[c]["cycle_type_27"]) for c in LABELS}
orders_field = {c: int(pc[c]["order"]) for c in LABELS}

checks = {}
failures = []
notes = {}


def rec(name, ok, detail=None):
    checks[name] = {"ok": bool(ok), "detail": detail}
    if not ok:
        failures.append(name)
    return bool(ok)


def details_obj(name):
    return checks.get(name, {}).get("detail")


# ---------------------------------------------------------------- source integrity
rec("all_character_values_are_python_ints",
    all(type(x) is int for row in chi for x in row),
    {"n_values": sum(len(r) for r in chi)})
rec("character_table_labels_match_C1_to_C25",
    chi_labels == LABELS, {"labels": chi_labels})
rec("character_degrees_square_sum_W",
    sum(d * d for d in degrees) == W,
    {"sum_sq": sum(d * d for d in degrees), "W": W})
rec("class_sizes_sum_W",
    sum(sizes.values()) == W,
    {"sum": sum(sizes.values()), "W": W})

# Row orthogonality using class sizes from field_spectrum (independent check of
# character table and size alignment).
n = len(LABELS)
row_violations = []
for i in range(n):
    for j in range(n):
        s = sum(sizes[c] * chi[i][k] * chi[j][k] for k, c in enumerate(chi_labels))
        target = W if i == j else 0
        if s != target:
            row_violations.append([i, j, s, target])
rec("character_table_row_orthogonality_with_field_sizes",
    row_violations == [], {"violations": row_violations[:10],
                           "n_pairs_checked": n * n})

# Column orthogonality: sum_i |chi_i(C)|^2 = centralizer order = W/|C|.
col_violations = []
recovered_sizes = {}
for k, c in enumerate(chi_labels):
    z = sum(chi[i][k] ** 2 for i in range(n))
    if z <= 0 or W % z != 0:
        col_violations.append([c, "bad_centralizer", z])
        continue
    recovered_sizes[c] = W // z
    if recovered_sizes[c] != sizes[c]:
        col_violations.append([c, sizes[c], recovered_sizes[c]])
rec("class_sizes_independently_recovered_from_character_table",
    col_violations == [],
    {"violations": col_violations, "recovered_sizes": recovered_sizes})
rec("recovered_sizes_match_field_spectrum",
    all(recovered_sizes.get(c) == sizes[c] for c in LABELS), None)

# cycle types: lengths, order consistency, distinctness / faithfulness of the 27-rep
ct_len_ok = all(sum(ct27[c]) == 27 for c in LABELS)
ct_census_len_ok = all(sum(ctypes[name][c]) == int(cen["sizes"][name])
                       for name in schemes for c in LABELS)
ct_order_ok = all(
    math.lcm(*ct27[c]) == orders_field[c] for c in LABELS)
rec("ct27_lengths_27_and_census_lengths_equal_scheme_sizes",
    ct_len_ok and ct_census_len_ok, {"ct27": ct_len_ok, "census": ct_census_len_ok})
rec("class_orders_equal_lcm_of_cycle_type_27",
    ct_order_ok,
    {"from_field": sorted(set(orders_field.values())),
     "from_ct27": sorted(set(math.lcm(*ct27[c]) for c in LABELS))})
# NOTE: the 27-line permutation cycle type is NOT a complete class invariant.
# There are duplicate cycle types on distinct conjugacy classes; record this
# because the target script uses cycle_type_27 equality to count fixed classes.
grouped = {}
for c in LABELS:
    grouped.setdefault(tuple(ct27[c]), []).append(c)
duplicate_groups = [v for v in grouped.values() if len(v) > 1]
notes["cycle_type_27_duplicate_groups"] = duplicate_groups

orders = sorted(set(orders_field.values()))
exp_field = math.lcm(*orders)
exp_ct = math.lcm(*[math.lcm(*ct27[c]) for c in LABELS])
rec("class_orders_exactly_expected_set",
    orders == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12], {"orders": orders})
rec("exponent_is_360", exp_field == 360 and exp_ct == 360,
    {"from_field": exp_field, "from_ct27": exp_ct})

# pi_S from census cycle types, and consistency with field_spectrum cycle_type_27
pi = {name: {c: sum(1 for x in ctypes[name][c] if x == 1) for c in LABELS}
      for name in schemes}
pi_ct27 = {c: sum(1 for x in ct27[c] if x == 1) for c in LABELS}
rec("census_pi_of_lines27_equals_one_cycles_of_ct27",
    all(pi["lines27"][c] == pi_ct27[c] for c in LABELS), None)

# Character decomposition: pi_S(C) = sum_row mult * chi_row(C).
decomp_violations = []
for name in schemes:
    dec = cen["character_decompositions"][name]
    if sum(d["multiplicity"] * d["degree"] for d in dec) != int(cen["sizes"][name]):
        decomp_violations.append([name, "sum degree != size"])
    for d in dec:
        if degrees[d["row"]] != d["degree"]:
            decomp_violations.append([name, "degree/row mismatch", d])
    for k, c in enumerate(chi_labels):
        # The census "row" field is 0-based (row 1 is the trivial character).
        val = sum(d["multiplicity"] * chi[d["row"]][k] for d in dec)
        if val != pi[name][c]:
            decomp_violations.append([name, c, val, pi[name][c]])
rec("census_pi_matches_character_table_decompositions",
    decomp_violations == [], {"violations": decomp_violations[:10]})

# Haar mean of pi_S is the number of orbits of S.  It is 1 for 9 schemes and 2
# for pairs351, not 1 for all 10.  The target claims only assert M_1=1 for
# tri45/int135/flags135 (verified separately in d=5 section).
m1_haar = {name: Fraction(sum(sizes[c] * pi[name][c] for c in LABELS), W)
           for name in schemes}
rec("haar_mean_is_1_for_tri45_int135_flags135",
    all(m1_haar[n] == 1 for n in ("tri45", "int135", "flags135")),
    {n: str(m1_haar[n]) for n in schemes})
notes["haar_mean_of_pi_values"] = {k: str(v) for k, v in m1_haar.items()}

# P_C(q) coefficient sanity: sum_C |C| P_C(q) = W q^4 identically
sums_abcd = [sum(sizes[c] * pc[c]["abcd"][j] for c in LABELS) for j in range(4)]
rec("sum_over_classes_size_times_abcd_equals_0_0_0_0",
    sums_abcd == [0, 0, 0, 0],
    {"sum_size_times_a_b_c_d": sums_abcd})
P2_viol = []
for c in LABELS:
    a, b, cc, dd = pc[c]["abcd"]
    p = 2 ** 4 + a * 2 ** 3 + b * 2 ** 2 + cc * 2 + dd
    if p != int(pc[c]["P_at_2"]):
        P2_viol.append([c, p, pc[c]["P_at_2"]])
rec("field_spectrum_P_at_2_equals_abcd_evaluation",
    P2_viol == [], {"violations": P2_viol})

# q=2 orbit distribution: orbit-weighted class frequencies equal
# |C| P_C(2) / (W*2^4) for all 25 classes.
obs = {c: 0 for c in LABELS}
for o in iso["orbits"]:
    obs[o["class"]] += int(o["size"])
q2_dist_viol = []
for c in LABELS:
    lhs = Fraction(obs[c], iso["n_forms"])
    rhs = Fraction(sizes[c] * int(pc[c]["P_at_2"]), W * 16)
    if lhs != rhs:
        q2_dist_viol.append([c, str(lhs), str(rhs)])
rec("q2_orbit_class_distribution_equals_field_spectrum_weights",
    q2_dist_viol == [] and sum(obs.values()) == iso["n_forms"] and
    sum(sizes[c] * int(pc[c]["P_at_2"]) for c in LABELS) == W * 16,
    {"violations": q2_dist_viol, "sum_orbit_sizes": sum(obs.values()),
     "n_forms": iso["n_forms"]})


# ---------------------------------------------------------------- power map helpers (own code)
def power_cycle_type(ct, d):
    """Cycle type of g^d given cycle type of g."""
    out = []
    for L in ct:
        g = math.gcd(L, d)
        out.extend([L // g] * g)
    return sorted(out, reverse=True)


def fixed_points_of_power_from_cycle_type(ct, d):
    """#1-cycles after raising to d-th power (count directly, no divisor sum)."""
    return sum(1 for L in power_cycle_type(ct, d) if L == 1)


def fixed_points_divisor_formula(ct, d):
    return sum(L for L in ct if d % L == 0)


def P_eval(c, q):
    a, b, cc, dd = pc[c]["abcd"]
    return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + dd


# Power-map fixed classes for d=2..12, independently.
ct27_power_fixed = {}
nonfixed_classes = {}
power_agreement = {"direct_cycle_power": 0, "divisor_sum": 0, "total": 0}
pid = {name: {} for name in schemes}
for d in DS:
    nf = []
    for c in LABELS:
        same = power_cycle_type(ct27[c], d) == ct27[c]
        if not same:
            nf.append(c)
    ct27_power_fixed[d] = 25 - len(nf)
    nonfixed_classes[d] = nf
    for name in schemes:
        for c in LABELS:
            a = fixed_points_of_power_from_cycle_type(ctypes[name][c], d)
            b = fixed_points_divisor_formula(ctypes[name][c], d)
            power_agreement["total"] += 1
            power_agreement["direct_cycle_power"] += int(a == b)
            power_agreement["divisor_sum"] += int(a == b)
            pid[name].setdefault(c, {})[d] = a

rec("pi_S(C^d)_direct_cycle_power_equals_divisor_sum_formula",
    power_agreement["direct_cycle_power"] == power_agreement["total"],
    dict(power_agreement))

# Independent, class-level criterion for fixed classes:
# all character values are integers => every class is rational => g^d is
# conjugate to g whenever gcd(d, ord(g))=1.  If gcd(d,ord(g))>1 then
# ord(g^d) < ord(g), so g^d cannot be conjugate to g.  Hence C is fixed iff
# gcd(d, ord(C))=1.  This does not rely on the non-injective 27-cycle-type map.
fixed_by_order = {}
order_vs_ct_violations = []
for d in DS:
    fixed_by_order[d] = [c for c in LABELS
                         if math.gcd(orders_field[c], d) == 1]
    ct_fixed = [c for c in LABELS if c not in nonfixed_classes[d]]
    if fixed_by_order[d] != ct_fixed:
        order_vs_ct_violations.append([d, fixed_by_order[d], ct_fixed])
rec("power_map_fixed_set_equals_gcd_order_criterion",
    order_vs_ct_violations == [] and
    all(ct27_power_fixed[d] == len(fixed_by_order[d]) for d in DS),
    {"violations": order_vs_ct_violations,
     "fixed_sets": {str(d): fixed_by_order[d] for d in DS}})
rec("fixed_class_counts_from_gcd_order_criterion_match_claim",
    {d: len(fixed_by_order[d]) for d in DS} ==
    {2: 6, 3: 12, 4: 6, 5: 23, 6: 2, 7: 25, 8: 6, 9: 12, 10: 5,
     11: 25, 12: 2},
    {str(d): len(fixed_by_order[d]) for d in DS})

rec("power_map_fixed_class_counts",
    ct27_power_fixed == {2: 6, 3: 12, 4: 6, 5: 23, 6: 2, 7: 25, 8: 6,
                         9: 12, 10: 5, 11: 25, 12: 2},
    {"counts": ct27_power_fixed, "nonfixed": nonfixed_classes})
rec("gcd_d_30_1_iff_all_classes_fixed",
    all((ct27_power_fixed[d] == 25) == (math.gcd(d, 30) == 1) for d in DS),
    {str(d): {"fixed": ct27_power_fixed[d], "gcd_d_30": math.gcd(d, 30)}
     for d in DS})
rec("d5_nonfixed_classes_are_exactly_C15_C25",
    nonfixed_classes[5] == ["C15", "C25"] and
    orders_field["C15"] == 5 and orders_field["C25"] == 10,
    {"nonfixed_d5": nonfixed_classes[5],
     "order_C15": orders_field["C15"], "order_C25": orders_field["C25"]})


# ---------------------------------------------------------------- polynomial coefficients
def poly_coeffs_ascending_q(w):
    """Coefficients of sum_C |C| w(C) P_C(q) / W, in q^0,...,q^4 order."""
    co = [Fraction(0) for _ in range(5)]
    for c in LABELS:
        a, b, cc, dd = pc[c]["abcd"]
        k = sizes[c] * w[c]
        for j, val in enumerate((dd, cc, b, a, 1)):
            co[j] += Fraction(k * val, W)
    return co


def u_coeffs_descending(w):
    """[q^4 coeff, q^3 coeff, q^2 coeff, q coeff, q^0 coeff] = [u^0..u^4]."""
    return list(reversed(poly_coeffs_ascending_q(w)))


def eval_poly_frac(co_asc, q):
    return sum(co_asc[j] * q ** j for j in range(5)) / q ** 4


def weights_mean(name, d):
    return {c: pid[name][c][d] for c in LABELS}


def weights_cross(name, d):
    return {c: pi[name][c] * pid[name][c][d] for c in LABELS}


# d=1 reference coefficients
mean1 = {name: u_coeffs_descending({c: pi[name][c] for c in LABELS})
         for name in schemes}
second = {name: u_coeffs_descending({c: pi[name][c] ** 2 for c in LABELS})
          for name in schemes}

mean1_json_ok = all(
    [Fraction(x) for x in bc["mean_reference"][name]] == mean1[name]
    for name in schemes)
second_json_ok = all(
    [Fraction(x) for x in bc["second_moment_reference"][name]] == second[name]
    for name in schemes)
rec("mean_reference_matches", mean1_json_ok,
    {n: [str(x) for x in mean1[n]] for n in schemes})
rec("second_moment_reference_matches", second_json_ok,
    {n: [str(x) for x in second[n]] for n in schemes})

# Compute all d = 2..12 coefficient arrays and compare against the JSON.
coeff_mismatches = []
coeff_arrays = {}
for d in DS:
    coeff_arrays[d] = {}
    for name in schemes:
        mean_co = u_coeffs_descending(weights_mean(name, d))
        cross_co = u_coeffs_descending(weights_cross(name, d))
        coeff_arrays[d][name] = {"mean_d_coeffs": mean_co,
                                 "cross_coeffs": cross_co}
        j = bc["per_d"][str(d)]["schemes"][name]
        for key, ours in (("mean_d_coeffs", mean_co),
                          ("cross_coeffs", cross_co)):
            theirs = [Fraction(x) for x in j[key]]
            if ours != theirs:
                coeff_mismatches.append([d, name, key,
                                         [str(x) for x in ours],
                                         j[key]])
rec("all_220_coefficient_arrays_match_JSON_exactly",
    coeff_mismatches == [], {"n_arrays": 220,
                             "mismatches": coeff_mismatches[:10]})

# Claim 6: explicit d=2 mean arrays.
claim6_expected = {
    "lines27": ["3", "-1", "-1", "2", "-1"],
    "sixers72": ["5", "-4", "-3", "4", "-1"],
    "int135": ["6", "-5", "-5", "10", "-2"],
    "tri45": ["3", "-2", "-2", "2", "-1"],
}
claim6 = {n: [str(x) for x in coeff_arrays[2][n]["mean_d_coeffs"]]
          for n in claim6_expected}
rec("claim6_d2_mean_arrays_match",
    claim6 == claim6_expected and
    all(bc["per_d"]["2"]["schemes"][n]["mean_d_coeffs"] == claim6_expected[n]
        for n in claim6_expected),
    claim6)


# ---------------------------------------------------------------- direct evaluation at 24 q and q=2
direct_mismatches = []
den_mismatches = []
n_direct = 0
direct_mismatches_vs_json = []
for d in DS:
    for name in schemes:
        for q in QS:
            den = sum(sizes[c] * P_eval(c, q) for c in LABELS)
            if den != W * q ** 4:
                den_mismatches.append([d, name, q, den, W * q ** 4])
            for kind, w in (("mean_d", weights_mean(name, d)),
                            ("cross", weights_cross(name, d))):
                num = sum(sizes[c] * P_eval(c, q) * w[c] for c in LABELS)
                # direct weighted expectation with the true denominator
                direct = Fraction(num, den)
                ev = eval_poly_frac(poly_coeffs_ascending_q(w), q)
                n_direct += 1
                if direct != ev:
                    direct_mismatches.append([d, name, kind, q,
                                              str(direct), str(ev)])
                # also compare against the JSON coefficient array evaluated
                co = [Fraction(x) for x in
                      bc["per_d"][str(d)]["schemes"][name][kind + "_coeffs"]]
                ev_json = sum(co[k] / q ** k for k in range(5))
                if direct != ev_json:
                    direct_mismatches_vs_json.append([d, name, kind, q])

rec("denominator_sum_size_P_equals_W_q4_for_all_24q",
    den_mismatches == [], {"n_checks": 11 * 10 * len(QS),
                           "mismatches": den_mismatches[:5]})
rec("direct_evaluation_matches_coefficients_at_24q",
    direct_mismatches == [] and n_direct == 11 * 10 * 24 * 2,
    {"n_comparisons": n_direct, "mismatches": direct_mismatches[:10]})
rec("direct_evaluation_matches_JSON_coefficients_at_24q",
    direct_mismatches_vs_json == [],
    {"mismatches": direct_mismatches_vs_json[:10]})

q2_mismatches = []
q2_vs_json_mismatches = []
n_q2 = 0
for d in DS:
    for name in schemes:
        for kind, w in (("mean_d", weights_mean(name, d)),
                        ("cross", weights_cross(name, d))):
            v_orbit = Fraction(
                sum(int(o["size"]) * w[o["class"]] for o in iso["orbits"]),
                iso["n_forms"])
            den2 = sum(sizes[c] * P_eval(c, 2) for c in LABELS)
            v_direct = Fraction(
                sum(sizes[c] * P_eval(c, 2) * w[c] for c in LABELS), den2)
            v_poly = eval_poly_frac(poly_coeffs_ascending_q(w), 2)
            n_q2 += 1
            if v_orbit != v_direct or v_orbit != v_poly:
                q2_mismatches.append([d, name, kind, str(v_orbit),
                                      str(v_direct), str(v_poly)])
            co = [Fraction(x) for x in
                  bc["per_d"][str(d)]["schemes"][name][kind + "_coeffs"]]
            ev_json = sum(co[k] / 2 ** k for k in range(5))
            if v_orbit != ev_json:
                q2_vs_json_mismatches.append([d, name, kind])
rec("q2_orbit_weighted_matches_direct_and_coefficients",
    q2_mismatches == [] and n_q2 == 11 * 10 * 2,
    {"n_comparisons": n_q2, "mismatches": q2_mismatches[:10]})
rec("q2_orbit_weighted_matches_JSON_coefficients",
    q2_vs_json_mismatches == [], {"mismatches": q2_vs_json_mismatches[:10]})


# ---------------------------------------------------------------- Haar correlations
def corr_float(cov, v1, vd):
    """High-precision sqrt, then nearest float."""
    with localcontext() as ctx:
        ctx.prec = 80
        c = Decimal(cov.numerator) / Decimal(cov.denominator)
        a = Decimal(v1.numerator) / Decimal(v1.denominator)
        b = Decimal(vd.numerator) / Decimal(vd.denominator)
        return float(c / (a * b).sqrt())


haar = {}
json_mismatch = []
float_diffs = []
negative_ours = []
zero_ours = []
positive_ours = []
for d in DS:
    for name in schemes:
        m1 = Fraction(sum(sizes[c] * pi[name][c] for c in LABELS), W)
        md = Fraction(sum(sizes[c] * pid[name][c][d] for c in LABELS), W)
        A = Fraction(sum(sizes[c] * pi[name][c] * pid[name][c][d]
                          for c in LABELS), W)
        E2_1 = Fraction(sum(sizes[c] * pi[name][c] ** 2 for c in LABELS), W)
        E2_d = Fraction(sum(sizes[c] * pid[name][c][d] ** 2
                            for c in LABELS), W)
        v1 = E2_1 - m1 * m1
        vd = E2_d - md * md
        cov = A - m1 * md
        corr = corr_float(cov, v1, vd)
        cf = float(cov)
        corr_naive = cf / (float(v1) * float(vd)) ** 0.5
        c2 = cov * cov / (v1 * vd)
        h = {"m1": m1, "md": md, "A": A, "E2_1": E2_1,
             "E2_d": E2_d, "v1": v1, "vd": vd, "cov": cov,
             "corr": corr, "corr_naive": corr_naive,
             "corr_sq": c2, "var_positive": v1 > 0 and vd > 0}
        haar[(d, name)] = h
        j = bc["per_d"][str(d)]["schemes"][name]
        pairs = [("haar_mean_d", str(md), j["haar_mean_d"]),
                 ("haar_cross", str(A), j["haar_cross"]),
                 ("haar_cov", str(cov), j["haar_cov"])]
        for key, ours, theirs in pairs:
            if ours != theirs:
                json_mismatch.append([d, name, key, ours, theirs])
        if j["cov_negative"] != (cov < 0):
            json_mismatch.append([d, name, "cov_negative",
                                  str(cov < 0), str(j["cov_negative"])])
        if j["cross_equals_second_moment"] != (
                weights_cross(name, d) ==
                {c: pi[name][c] ** 2 for c in LABELS}):
            json_mismatch.append([d, name, "cross_equals_second_moment"])
        if j["haar_corr"] is None or abs(j["haar_corr"] - corr) > 2e-15:
            json_mismatch.append([d, name, "haar_corr", corr, j["haar_corr"]])
        else:
            float_diffs.append(abs(j["haar_corr"] - corr))
        if not (0 <= c2 <= 1):
            json_mismatch.append([d, name, "corr_sq_out_of_range", str(c2)])
        if cov < 0:
            negative_ours.append((d, name))
        elif cov == 0:
            zero_ours.append((d, name))
        else:
            positive_ours.append((d, name))

rec("haar_moments_variances_covariances_and_signs_match_JSON",
    json_mismatch == [],
    {"n_cases": 110, "mismatches": json_mismatch[:10],
     "max_abs_haar_corr_float_diff": max(float_diffs) if float_diffs else None,
     "n_float_corr_compared": len(float_diffs)})
rec("all_variances_positive", all(h["var_positive"] for h in haar.values()),
    {"min_v1": str(min(h["v1"] for h in haar.values())),
     "min_vd": str(min(h["vd"] for h in haar.values()))})
rec("sign_census_9_negative_2_zero_99_positive",
    len(negative_ours) == 9 and len(zero_ours) == 2 and
    len(positive_ours) == 99 and
    zero_ours == [(9, "ds36"), (9, "tri45")] and
    all((h["cov"] < 0) == ((d, name) in negative_ours) and
        (h["cov"] == 0) == ((d, name) in zero_ours) and
        (h["cov"] > 0) == ((d, name) in positive_ours)
        for (d, name), h in haar.items()),
    {"negative": [[d, n] for d, n in negative_ours],
     "zero": [[d, n] for d, n in zero_ours],
     "n_positive": len(positive_ours)})

# Specification claim 3 said "all other correlations positive".  This is
# refuted by exactly two cases (d=9 ds36, d=9 tri45) where Cov=0 exactly.
zero_detail = []
for d, name in zero_ours:
    h = haar[(d, name)]
    zero_detail.append({
        "d": d, "scheme": name, "corr": h["corr"],
        "cov": str(h["cov"]), "A": str(h["A"]),
        "m1": str(h["m1"]), "md": str(h["md"]),
        "var1": str(h["v1"]), "var_d": str(h["vd"]),
        "json_haar_corr": bc["per_d"][str(d)]["schemes"][name]["haar_corr"],
        "json_haar_cov": bc["per_d"][str(d)]["schemes"][name]["haar_cov"],
    })
notes["zero_covariance_cases"] = zero_detail
notes["claim3_correction"] = (
    "All other correlations are nonnegative, not all strictly positive: "
    "d=9 ds36 and d=9 tri45 have Cov=A-m1*md=0 exactly (A=md=8 and 9, "
    "m1=1), hence corr=0.0. Sign census: 99 positive, 2 zero, 9 negative. "
    "The JSON itself stores cov '0' / haar_corr 0.0 correctly.")

# m1 consistency: haar(pi) must equal the q^4 coefficient of mean_reference.
rec("haar_mean_matches_q4_coefficient_of_mean_reference",
    all(m1_haar[n] == mean1[n][0] for n in schemes),
    {"m1": {n: str(m1_haar[n]) for n in schemes}})

expected_negative = [(5, "tri45"), (5, "int135"), (5, "pairs351"),
                     (5, "flags135"), (9, "lines27"), (9, "int135"),
                     (9, "pairs351"), (9, "flags135"), (10, "tri45")]
rec("negative_pairs_exactly_as_claimed",
    sorted(negative_ours) == sorted(expected_negative),
    {"ours": [[d, n] for d, n in negative_ours]})
json_neg_names = sorted((x[0], x[1]) for x in bc["negative_correlations"])
json_neg_vals_ok = all(
    abs(next(x[2] for x in bc["negative_correlations"]
             if (x[0], x[1]) == (d, n)) - haar[(d, n)]["corr"]) <= 2e-15
    for d, n in expected_negative)
rec("JSON_negative_correlations_list_matches",
    json_neg_names == sorted(expected_negative) and json_neg_vals_ok,
    {"pairs": json_neg_names, "values_ok": json_neg_vals_ok})

# d=7 and d=11: exactly correlation 1 (exact rational identity, not just float)
d7_11_ok = True
d7_11_detail = {}
for d in (7, 11):
    for name in schemes:
        h = haar[(d, name)]
        # For pairs351 m1=md=2 (the set has two orbits); for the other nine
        # schemes m1=md=1.  In all cases A=E[pi^2], v1=vd, cov=v1.
        eq = (h["md"] == h["m1"] and h["A"] == h["E2_1"] and
              h["v1"] == h["vd"] and h["cov"] == h["v1"] and
              h["cov"] * h["cov"] == h["v1"] * h["vd"] and
              ct27_power_fixed[d] == 25 and
              coeff_arrays[d][name]["cross_coeffs"] == second[name])
        if not eq:
            d7_11_ok = False
        d7_11_detail["%d|%s" % (d, name)] = {
            "m1": str(h["m1"]), "md": str(h["md"]),
            "A": str(h["A"]), "v1": str(h["v1"]),
            "vd": str(h["vd"]), "cov": str(h["cov"]),
            "corr_float": h["corr"], "corr_sq": str(h["corr_sq"])}
rec("d7_d11_exact_corr_1_and_A_equals_second_moment",
    d7_11_ok, d7_11_detail)


# ---------------------------------------------------------------- d=5 structural claim
nonfixed5 = nonfixed_classes[5]
pi_15_25 = {n: {"C15": pi[n]["C15"], "C25": pi[n]["C25"]}
            for n in schemes}
zero_ok = all(pi[n]["C15"] == 0 and pi[n]["C25"] == 0
              for n in ("tri45", "int135", "flags135"))
d5_detail = {}
for n in ("tri45", "int135", "flags135"):
    h = haar[(5, n)]
    d5_detail[n] = {
        "pi_C15": pi[n]["C15"], "pi_C25": pi[n]["C25"],
        "cross_eq_second_coeffs":
            coeff_arrays[5][n]["cross_coeffs"] == second[n],
        "A_Haar": str(h["A"]), "second_Haar": str(h["E2_1"]),
        "m1": str(h["m1"]), "md": str(h["md"]),
        "cov": str(h["cov"]), "corr": h["corr"],
        "md_gt_1": h["md"] > 1, "md_gt_E2_1": h["md"] > h["E2_1"],
    }
rec("claim4_d5_nonfixed_C15_C25_and_pi_zero_for_three_schemes",
    nonfixed5 == ["C15", "C25"] and zero_ok, pi_15_25)
rec("claim4_d5_A5_equals_second_moment_for_tri45_int135_flags135",
    all(coeff_arrays[5][n]["cross_coeffs"] == second[n] and
        haar[(5, n)]["A"] == haar[(5, n)]["E2_1"]
        for n in ("tri45", "int135", "flags135")) and
    all(bc["per_d"]["5"]["schemes"][n]["cross_equals_second_moment"]
        for n in ("tri45", "int135", "flags135")),
    d5_detail)
rec("claim4_d5_cov_negative_because_md_gt_1_and_gt_second_moment",
    all(haar[(5, n)]["md"] > 1 and
        haar[(5, n)]["md"] > haar[(5, n)]["E2_1"] and
        haar[(5, n)]["cov"] < 0
        for n in ("tri45", "int135", "flags135")),
    d5_detail)

# also list all cross_equals_second_moment cases (d 2..12) for context
cesm = [[d, n] for d in DS for n in schemes
        if coeff_arrays[d][n]["cross_coeffs"] == second[n]]
rec("cross_equals_second_moment_only_expected_cases",
    cesm == [[5, "tri45"], [5, "int135"], [5, "flags135"],
             [7, "lines27"], [7, "ds36"], [7, "tri45"], [7, "sixers72"],
             [7, "int135"], [7, "skew216"], [7, "pairs351"], [7, "flags135"],
             [7, "sixerline432"], [7, "dsline432"], [11, "lines27"],
             [11, "ds36"], [11, "tri45"], [11, "sixers72"], [11, "int135"],
             [11, "skew216"], [11, "pairs351"], [11, "flags135"],
             [11, "sixerline432"], [11, "dsline432"]],
    {"cases": cesm})


# ---------------------------------------------------------------- q=2 sign of Haar-negative cases
q2_neg_ours = {}
for d, n in expected_negative:
    def q2m(w):
        return Fraction(sum(int(o["size"]) * w[o["class"]] for o in iso["orbits"]),
                        iso["n_forms"])
    m1 = q2m({c: pi[n][c] for c in LABELS})
    md = q2m({c: pid[n][c][d] for c in LABELS})
    A = q2m({c: pi[n][c] * pid[n][c][d] for c in LABELS})
    E21 = q2m({c: pi[n][c] ** 2 for c in LABELS})
    E2d = q2m({c: pid[n][c][d] ** 2 for c in LABELS})
    v1 = E21 - m1 * m1
    vd = E2d - md * md
    cov = A - m1 * md
    corr = float(cov) / float(v1 * vd) ** 0.5 if v1 > 0 and vd > 0 else None
    q2_neg_ours["%d|%s" % (d, n)] = {
        "q2_mean_1": str(m1), "q2_mean_d": str(md), "q2_cross": str(A),
        "q2_cov": str(cov), "q2_corr": corr,
        "q2_cov_negative": cov < 0}
q2_neg_json = bc.get("q2_negative_cases", {})
q2_neg_ok = set(q2_neg_ours) == set(q2_neg_json)
q2_neg_diffs = []
if q2_neg_ok:
    for key, ours in q2_neg_ours.items():
        j = q2_neg_json[key]
        for fld in ("q2_mean_1", "q2_mean_d", "q2_cross", "q2_cov"):
            if ours[fld] != j[fld]:
                q2_neg_diffs.append([key, fld, ours[fld], j[fld]])
        if abs(ours["q2_corr"] - j["q2_corr"]) > 2e-15:
            q2_neg_diffs.append([key, "q2_corr", ours["q2_corr"],
                                 j["q2_corr"]])
        if ours["q2_cov_negative"] != j["q2_cov_negative"]:
            q2_neg_diffs.append([key, "q2_cov_negative"])
else:
    q2_neg_diffs.append(["key_set", sorted(q2_neg_ours),
                         sorted(q2_neg_json)])
rec("q2_negative_cases_match_and_all_negative",
    q2_neg_ok and q2_neg_diffs == [] and
    all(v["q2_cov_negative"] for v in q2_neg_ours.values()),
    {"cases": q2_neg_ours, "diffs": q2_neg_diffs})


# ---------------------------------------------------------------- compare structural JSON fields
top_ok = (
    bc["schemes"] == schemes and
    bc["d_values"] == DS and
    bc["class_orders"] == orders and
    bc["exponent"] == 360 and
    bc["character_values_all_integers"] is True and
    bc["q_values_checked"] == QS and
    bc["mismatches"] == [] and
    bc["q2_mismatches"] == [] and
    all(isinstance(v, bool) and v for v in bc["checks"].values())
)
rec("top_level_structural_JSON_fields_match_and_all_checks_true",
    top_ok,
    {"schemes_ok": bc["schemes"] == schemes,
     "d_values_ok": bc["d_values"] == DS,
     "class_orders": bc["class_orders"],
     "exponent": bc["exponent"],
     "q_values_checked": bc["q_values_checked"],
     "mismatches": bc["mismatches"],
     "q2_mismatches": bc["q2_mismatches"],
     "checks_keys": sorted(bc["checks"]),
     "checks_values": bc["checks"]})

# per-d fixed fields and scheme record key sets
per_d_mismatch = []
for d in DS:
    jd = bc["per_d"][str(d)]
    if jd["power_map_fixed_classes"] != ct27_power_fixed[d]:
        per_d_mismatch.append([d, "power_map_fixed_classes"])
    if jd["all_classes_fixed"] != (ct27_power_fixed[d] == 25):
        per_d_mismatch.append([d, "all_classes_fixed"])
    if jd["gcd_d_30"] != math.gcd(d, 30):
        per_d_mismatch.append([d, "gcd_d_30"])
    for n in schemes:
        j = jd["schemes"][n]
        h = haar[(d, n)]
        exp_keys = {"mean_d_coeffs", "cross_coeffs", "haar_mean_d",
                    "haar_cross", "haar_cov", "haar_corr", "cov_negative",
                    "cross_equals_second_moment"}
        if set(j) != exp_keys:
            per_d_mismatch.append([d, n, "key_set", sorted(j)])
        for fld in ("haar_mean_d", "haar_cross", "haar_cov"):
            pass  # already compared above
        # string fractions already compared; flags compared above
rec("per_d_fixed_data_and_scheme_key_sets_match",
    per_d_mismatch == [], {"mismatches": per_d_mismatch[:10]})

# All JSON "checks" are actually true per our independent recomputation.
independent_checks = {
    "all_character_values_integers":
        checks["all_character_values_are_python_ints"]["ok"],
    "exponent_is_360": checks["exponent_is_360"]["ok"],
    "gcd_d_30_1_iff_all_classes_fixed":
        checks["gcd_d_30_1_iff_all_classes_fixed"]["ok"],
    "d7_d11_all_fixed_corr_1":
        checks["d7_d11_exact_corr_1_and_A_equals_second_moment"]["ok"],
    "negative_covariance_cases":
        checks["negative_pairs_exactly_as_claimed"]["ok"],
    "A5_equals_second_tri_int_flags":
        checks["claim4_d5_A5_equals_second_moment_for_tri45_int135_flags135"]["ok"],
    "d5_nonfixed_classes_are_C15_C25":
        checks["d5_nonfixed_classes_are_exactly_C15_C25"]["ok"],
    "all_coeff_formula_direct_24q":
        checks["direct_evaluation_matches_coefficients_at_24q"]["ok"],
    "q2_orbit_weighted_matches":
        checks["q2_orbit_weighted_matches_direct_and_coefficients"]["ok"],
    "q2_covariance_negative_for_all_Haar_negative_cases":
        checks["q2_negative_cases_match_and_all_negative"]["ok"],
}
json_check_keys = set(bc["checks"])
rec("each_JSON_check_semantically_true_independently",
    json_check_keys == set(independent_checks) and
    all(independent_checks.values()),
    {"JSON_keys": sorted(json_check_keys),
     "independent_truth": independent_checks})

# full correlation table (all 110)
corr_table = {str(d): {n: haar[(d, n)]["corr"] for n in schemes}
              for d in DS}
# compact negative detail
negative_detail = []
for d, n in sorted(negative_ours):
    h = haar[(d, n)]
    negative_detail.append({
        "d": d, "scheme": n, "corr": h["corr"],
        "cov": str(h["cov"]), "A": str(h["A"]),
        "m1": str(h["m1"]), "md": str(h["md"]),
        "var1": str(h["v1"]), "var_d": str(h["vd"]),
        "q2_cov": q2_neg_ours["%d|%s" % (d, n)]["q2_cov"],
        "q2_corr": q2_neg_ours["%d|%s" % (d, n)]["q2_corr"],
    })

# hashes at end of verification
hashes_end = {
    "base_change_correlation.py": sha256(EXP / "base_change_correlation.py"),
    "output/base_change_correlation.json": sha256(OUT / "base_change_correlation.json"),
    "output/field_spectrum.json": sha256(OUT / "field_spectrum.json"),
    "output/we6_set_census.json": sha256(OUT / "we6_set_census.json"),
    "output/w_e6_character_table.json": sha256(OUT / "w_e6_character_table.json"),
    "output/f2_isomorphism_classes.json": sha256(OUT / "f2_isomorphism_classes.json"),
}

details = {
    "target_hashes_at_end": hashes_end,
    "checks": checks,
    "failures": failures,
    "all_ok": failures == [],
    "notes": notes,
    "power_map_fixed_counts": {str(d): ct27_power_fixed[d] for d in DS},
    "nonfixed_classes": {str(d): nonfixed_classes[d] for d in DS},
    "class_orders": orders,
    "exponent": exp_field,
    "character_integers": True,
    "haar_correlation_table": corr_table,
    "negative_cases_detail": negative_detail,
    "zero_correlation_cases_detail": zero_detail,
    "negative_cases_json": bc["negative_correlations"],
    "d5_detail": d5_detail,
    "pi_at_C15_C25": pi_15_25,
    "claim6_d2_mean_arrays": claim6,
    "cross_equals_second_moment_cases": cesm,
    "q2_negative_cases": q2_neg_ours,
    "q_values": QS,
    "counts": {
        "coefficient_arrays_compared": 220,
        "direct_comparisons": n_direct,
        "q2_comparisons": n_q2,
        "haar_cases": len(haar),
        "negative_cases": len(negative_ours),
        "zero_cases": len(zero_ours),
        "positive_cases": len(positive_ours),
    },
}

(SCRATCH / "bc_verify_details.json").write_text(
    json.dumps(details, indent=2, sort_keys=True) + "\n", encoding="utf-8")
# Snapshot the verified JSON (bytes) for reproducibility.
(SCRATCH / "verified_base_change_correlation.json").write_bytes(
    (OUT / "base_change_correlation.json").read_bytes())

print("ALL OK:", failures == [])
print("failures:", failures)
for name, v in checks.items():
    print(("PASS " if v["ok"] else "FAIL ") + name)
print("\nfixed classes:", ct27_power_fixed)
print("nonfixed d=5:", nonfixed_classes[5])
print("\nnegative detail:")
for x in negative_detail:
    print("  d=%d %-10s corr=%.12f cov=%s A=%s m1=%s md=%s"
          % (x["d"], x["scheme"], x["corr"], x["cov"], x["A"],
             x["m1"], x["md"]))
print("\nzero-covariance detail (claim 3 wording discrepancy):")
for x in zero_detail:
    print("  d=%d %-10s corr=%.12f cov=%s A=%s m1=%s md=%s json_corr=%s"
          % (x["d"], x["scheme"], x["corr"], x["cov"], x["A"],
             x["m1"], x["md"], x["json_haar_corr"]))
print("\nd=5 structural:")
for n, v in d5_detail.items():
    print(" ", n, v)
print("\nd=2 means:", claim6)
print("\nhaar correlation table:")
for d in DS:
    print("d=%2d " % d + " ".join("%s=%+.4f" % (n, haar[(d, n)]["corr"])
                                     for n in schemes))
print("\ncounts:", details["counts"])
print("hashes at end:")
for k, v in hashes_end.items():
    print(" ", v, k)
