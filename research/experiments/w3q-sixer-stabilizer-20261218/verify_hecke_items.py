"""Independent verification of K3112, K3113, K3116 data.

Inputs: repo output JSONs (read-only) + independent W(E6) class data built by
build_w_e6.py from the E6 root-lattice reflection representation.
"""
import json
import math
import os
from fractions import Fraction

SCRATCH = r"C:\Users\yuubi\zeta_round38"
OUT = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218\output"
W = 51840

ct = json.load(open(os.path.join(OUT, "w_e6_character_table.json"), encoding="utf-8"))
cv = ct["character_values"]
deg = ct["degrees"]
LABELS = ct["labels"]
col = {c: j for j, c in enumerate(LABELS)}
fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
pc = {e["short_label"]: e for e in fs["per_class"]}
cen = json.load(open(os.path.join(OUT, "we6_set_census.json"), encoding="utf-8"))
zeta = json.load(open(os.path.join(OUT, "zeta_weil_polynomials.json"), encoding="utf-8"))
lam_j = json.load(open(os.path.join(OUT, "reflection_lambda_ring.json"), encoding="utf-8"))
cid_j = json.load(open(os.path.join(OUT, "central_idempotents_hecke.json"), encoding="utf-8"))
ker_j = json.load(open(os.path.join(OUT, "center_kernel.json"), encoding="utf-8"))
grp = json.load(open(os.path.join(SCRATCH, "w_e6_group_classes.json"), encoding="utf-8"))

# group classes, ordered by label C1..C25 for convenience
g_by_label = {cd["label"]: cd for cd in grp["classes"]}
ORDER = LABELS  # C1..C25 equals group-class label order
assert set(g_by_label) == set(ORDER)
ci_of = {c: g_by_label[c]["ci"] for c in ORDER}
ci_to_label = {cd["ci"]: cd["label"] for cd in grp["classes"]}
gcls = [g_by_label[c] for c in ORDER]
SIZE = [gcls[i]["size"] for i in range(25)]
assert SIZE == [pc[c]["size"] for c in ORDER]
assert all(gcls[i]["order"] == pc[ORDER[i]]["order"] for i in range(25))
assert all(1 + gcls[i]["trace"] == pc[ORDER[i]]["trace"] for i in range(25))


def chi(row, c):
    return cv[row][col[c]]


def power_label(i, d):
    """label of class of (rep of class i)^d, from independent group power map."""
    order = gcls[i]["order"]
    rem = d % order
    if rem == 0:
        return "C1"
    ci2 = gcls[i]["power_class"][str(rem)]
    return ci_to_label[ci2]


def decomp(v):
    out = {}
    for r in range(25):
        num = sum(SIZE[i] * v[i] * chi(r, ORDER[i]) for i in range(25))
        assert num % W == 0, (r, num / W)
        m = num // W
        if m:
            out[str(r)] = m
    return out


def dict_add(*ds):
    out = {}
    for d in ds:
        for k, v in d.items():
            out[str(k)] = out.get(str(k), 0) + v
    return {k: v for k, v in out.items() if v}


def dim_of(d):
    return sum(deg[int(k)] * v for k, v in d.items())


report = {"checks": {}, "details": {}}
res = {}

# ---------------------------------------------------------------- 0. class data / power map
# verify script classpow (zeta trace_word + census cycle type power formula) vs group power map
def pow_ct(ctd, d):
    out = []
    for L in ctd:
        g = math.gcd(L, d)
        out += [L // g] * g
    return tuple(sorted(out, reverse=True))


def key_of_class(c):
    e = pc[c]
    return (e["order"], e["trace"], tuple(e["cycle_type_27"]))


key_to_label = {key_of_class(c): c for c in ORDER}
assert len(key_to_label) == 25


def classpow_script(c, d):
    e = pc[c]
    tr = zeta["class_results"][c]["trace_word"]
    td = tr[(d - 1) % len(tr)]
    order = e["order"] // math.gcd(e["order"], d)
    return key_to_label[(order, td, pow_ct(e["cycle_type_27"], d))]


pow_ok = True
pow_mismatch = []
for i, c in enumerate(ORDER):
    for d in range(1, 13):
        got = power_label(i, d)
        want = classpow_script(c, d)
        if got != want:
            pow_ok = False
            pow_mismatch.append((c, d, got, want))
        # cycle-type power formula check against census of target class
        if pow_ct(pc[c]["cycle_type_27"], d) != tuple(pc[got]["cycle_type_27"]):
            pow_ok = False
            pow_mismatch.append(("cycle", c, d, got))
report["checks"]["script_classpow_matches_group_power_map_d1_12"] = pow_ok
# verify zeta trace_word values = 1 + trace(g^d) = t_d for all d over period
traceword_ok = True
for i, c in enumerate(ORDER):
    tr = zeta["class_results"][c]["trace_word"]
    period = len(tr)
    for d in range(1, 25):
        td = tr[(d - 1) % period]
        if 1 + gcls[i]["trace"] == pc[c]["trace"] and d == 1:
            pass
        # compare against 1 + matrix trace of g^d, where matrix trace == chi_row3
        td_group = 1 + chi(3, power_label(i, d))
        if td != td_group:
            traceword_ok = False
            print("traceword mismatch", c, d, td, td_group)
report["checks"]["zeta_trace_word_equals_1_plus_chi6_gd"] = traceword_ok
res["power_map_mismatches"] = pow_mismatch

# all classes real from actual group inverses
real_ok = all(gcls[i]["inverse_class"] == gcls[i]["ci"] for i in range(25))
report["checks"]["all_25_classes_real_group_inverse"] = real_ok
# rep of invertible power 359 for all classes
report["details"]["class_sizes"] = {ORDER[i]: SIZE[i] for i in range(25)}
report["details"]["orders"] = {ORDER[i]: gcls[i]["order"] for i in range(25)}

# support of both 6-dim reps: reflection row3 = trace of root-lattice matrices; row2 = sign*row3
row3_ok = all(chi(3, c) == gcls[i]["trace"] for i, c in enumerate(ORDER))
row2_ok = all(chi(2, c) == gcls[i]["det"] * gcls[i]["trace"] for i, c in enumerate(ORDER))
row0_ok = all(chi(0, c) == gcls[i]["det"] for i, c in enumerate(ORDER))
report["checks"]["row3_is_trace_of_root_lattice_reflection_rep"] = row3_ok
report["checks"]["row2_equals_sign_times_row3"] = row2_ok
report["checks"]["row0_is_determinant_sign"] = row0_ok

# ---------------------------------------------------------------- 1. K3112
# 1a. Reflect charpoly: e_k (exterior) and h_k (symmetric) from actual matrix charpoly.
# charpoly_coeffs = [1,c1,...,c6] descending.
def e_from_charpoly(coeffs, k):
    return ((-1) ** k) * coeffs[k]


def h_from_e(e, K):
    h = [None] * (K + 1)
    h[0] = 1
    for k in range(1, K + 1):
        s = 0
        for j in range(1, k + 1):
            s += ((-1) ** (j - 1)) * e[j] * h[k - j]
        h[k] = s
    return h


lam_char_matrix = {}  # key (row,k) -> list over 25 classes
sym_char_matrix = {}
for row in (2, 3):
    # row3: actual reflection rep, from charpoly; row2: sign^k * row3
    lam_by_k = {}
    sym_by_k = {}
    for k in range(1, 7):
        lam_row3 = []
        sym_row3 = []
        for i, c in enumerate(ORDER):
            coeffs = gcls[i]["charpoly_coeffs"]
            e = [None] + [e_from_charpoly(coeffs, kk) for kk in range(1, 7)]
            h = h_from_e(e, 6)
            lam_row3.append(e[k])
            sym_row3.append(h[k])
        sgn = [1 if row == 3 else (gcls[i]["det"] ** k) for i in range(25)]
        lam_by_k[k] = [lam_row3[i] * sgn[i] for i in range(25)]
        sym_by_k[k] = [sym_row3[i] * sgn[i] for i in range(25)]
    lam_char_matrix[row] = lam_by_k
    sym_char_matrix[row] = sym_by_k


def newton_char(row, k):
    """p_d(g)=chi_row(g^d); Newton identities for e_k (exterior) and h_k (symmetric)."""
    evec, hvec = [], []
    for i, c in enumerate(ORDER):
        p = [Fraction(chi(row, power_label(i, d))) for d in range(1, k + 1)]
        ee = [Fraction(0)] * (k + 1)
        hh = [Fraction(0)] * (k + 1)
        ee[0] = hh[0] = Fraction(1)
        for m in range(1, k + 1):
            se = sum(((-1) ** (d - 1)) * ee[m - d] * p[d - 1] for d in range(1, m + 1))
            sh = sum(hh[m - d] * p[d - 1] for d in range(1, m + 1))
            ee[m] = se / m
            hh[m] = sh / m
        assert all(x.denominator == 1 for x in ee + hh)
        evec.append(int(ee[k]))
        hvec.append(int(hh[k]))
    return evec, hvec


lam_dec = {2: {}, 3: {}}
sym_dec = {2: {}, 3: {}}
adams_ok = {2: True, 3: True}
for row in (2, 3):
    for k in range(1, 7):
        ev, hv = newton_char(row, k)
        if ev != lam_char_matrix[row][k] or hv != sym_char_matrix[row][k]:
            adams_ok[row] = False
            print("Adams vs charpoly mismatch row", row, "k", k)
        lam_dec[row][k] = decomp(ev)
        sym_dec[row][k] = decomp(hv)
report["checks"]["adams_newton_matches_charpoly_row2"] = adams_ok[2]
report["checks"]["adams_newton_matches_charpoly_row3"] = adams_ok[3]

# compare with JSON (row 2 = JSON row)
json_lam = {int(k): {str(a): b for a, b in v.items()} for k, v in lam_j["lambda_powers"].items()}
json_sym = {int(k): {str(a): b for a, b in v.items()} for k, v in lam_j["symmetric_powers"].items()}
lam_row2_matches = all(lam_dec[2][k] == json_lam[k] for k in range(1, 7))
sym_row2_matches = all(sym_dec[2][k] == json_sym[k] for k in range(1, 7))
report["checks"]["K3112_lambda_decompositions_row2_match_json"] = lam_row2_matches
report["checks"]["K3112_sym_decompositions_row2_match_json"] = sym_row2_matches

lam_dims2 = [dim_of(lam_dec[2][k]) for k in range(1, 7)]
sym_dims2 = [dim_of(sym_dec[2][k]) for k in range(1, 7)]
lam_dims3 = [dim_of(lam_dec[3][k]) for k in range(1, 7)]
sym_dims3 = [dim_of(sym_dec[3][k]) for k in range(1, 7)]
expected_lam_dims = [math.comb(6, k) for k in range(1, 7)]
expected_sym_dims = [math.comb(6 + k - 1, k) for k in range(1, 7)]
report["details"]["K3112"] = {
    "lambda_decomp_row2": {str(k): lam_dec[2][k] for k in range(1, 7)},
    "sym_decomp_row2": {str(k): sym_dec[2][k] for k in range(1, 7)},
    "lambda_decomp_row3": {str(k): lam_dec[3][k] for k in range(1, 7)},
    "sym_decomp_row3": {str(k): sym_dec[3][k] for k in range(1, 7)},
    "lambda_dims_row2": lam_dims2,
    "sym_dims_row2": sym_dims2,
    "lambda_dims_row3": lam_dims3,
    "sym_dims_row3": sym_dims3,
    "expected_lambda_dims": expected_lam_dims,
    "expected_sym_dims": expected_sym_dims,
    "lambda_rows_row2": [int(next(iter(lam_dec[2][k]))) if len(lam_dec[2][k]) == 1 else None for k in range(1, 7)],
    "lambda_rows_row3": [int(next(iter(lam_dec[3][k]))) if len(lam_dec[3][k]) == 1 else None for k in range(1, 7)],
    "lambda_all_irreducible_row2": all(len(lam_dec[2][k]) == 1 for k in range(1, 7)),
    "lambda_all_irreducible_row3": all(len(lam_dec[3][k]) == 1 for k in range(1, 7)),
}
report["checks"]["K3112_dims_row2"] = (lam_dims2 == expected_lam_dims and sym_dims2 == expected_sym_dims)
report["checks"]["K3112_dims_row3"] = (lam_dims3 == expected_lam_dims and sym_dims3 == expected_sym_dims)

# 1b. 27 lines from census: fixed points = # 1-cycles, decompose
pi_lines = [cen["cycle_types"]["lines27"][c].count(1) for c in ORDER]
lines_dec = decomp(pi_lines)
pi_formula_ok = all(pi_lines[i] == 1 + chi(3, ORDER[i]) + chi(11, ORDER[i]) for i in range(25))
report["checks"]["pi_lines27_equals_1_plus_row3_plus_row11"] = pi_formula_ok
report["details"]["K3112"]["pi_lines27_decomp"] = lines_dec
report["details"]["K3112"]["pi_lines27_dims"] = dim_of(lines_dec)

# identity checks: literal vs corrected
one = {"1": 1}
sum_plus = dict_add(one, lam_dec[2][5], sym_dec[2][2])  # literal "1 + Lambda^5 + Sym^2" for row2 (the JSON's V)
sum_noplus = dict_add(lam_dec[2][5], sym_dec[2][2])
sum_plus_row3 = dict_add(one, lam_dec[3][5], sym_dec[3][2])
sum_noplus_row3 = dict_add(lam_dec[3][5], sym_dec[3][2])
report["details"]["K3112"]["literal_1_plus_L5_plus_Sym2_row2"] = sum_plus
report["details"]["K3112"]["literal_1_plus_L5_plus_Sym2_row2_dim"] = dim_of(sum_plus)
report["details"]["K3112"]["Lambda5_plus_Sym2_row2"] = sum_noplus
report["details"]["K3112"]["Lambda5_plus_Sym2_row2_dim"] = dim_of(sum_noplus)
report["details"]["K3112"]["literal_1_plus_L5_plus_Sym2_row3"] = sum_plus_row3
report["details"]["K3112"]["literal_1_plus_L5_plus_Sym2_row3_dim"] = dim_of(sum_plus_row3)
report["details"]["K3112"]["Lambda5_plus_Sym2_row3"] = sum_noplus_row3
report["details"]["K3112"]["Lambda5_plus_Sym2_row3_dim"] = dim_of(sum_noplus_row3)
report["details"]["K3112"]["V_plus_Sym2_row3"] = dict_add(lam_dec[3][1], sym_dec[3][2])
report["checks"]["K3112_pi_lines_equals_L5_plus_Sym2_row2"] = (sum_noplus == lines_dec)
report["checks"]["K3112_literal_1_plus_L5_plus_Sym2_row2_equals_pi_lines"] = (sum_plus == lines_dec)
report["checks"]["K3112_pi_lines_equals_L5_plus_Sym2_row3"] = (sum_noplus_row3 == lines_dec)
report["checks"]["K3112_pi_lines_equals_V_plus_Sym2_row3"] = (dict_add(lam_dec[3][1], sym_dec[3][2]) == lines_dec)

# ---------------------------------------------------------------- 2. K3113
schemes = list(cen["cycle_types"].keys())
assert len(schemes) == 10 and sum(cen["sizes"][s] for s in schemes) == 1881
pi_V = [sum(cen["cycle_types"][s][c].count(1) for s in schemes) for c in ORDER]
assert pi_V[0] == 1881
M = {}
for r in range(25):
    num = sum(SIZE[i] * pi_V[i] * chi(r, ORDER[i]) for i in range(25))
    assert num % W == 0
    m = num // W
    if m:
        M[str(r)] = m
present = [int(k) for k in M]
present.sort()
expected_rows = [1, 3, 6, 8, 11, 13, 15, 17, 20, 23]
expected_M = [11, 11, 2, 6, 20, 4, 7, 4, 9, 2]
report["checks"]["K3113_K3116_present_rows_recomputed"] = present == expected_rows
report["checks"]["K3113_K3116_multiplicities_recomputed"] = [M[str(r)] for r in expected_rows] == expected_M
report["details"]["V_support"] = {"present_rows": present, "M": M, "dim": sum(M[str(r)] * deg[r] for r in present)}
Vd_ok = sum(M[str(r)] * deg[r] for r in present) == 1881
report["checks"]["dim_V_1881"] = Vd_ok

# orthogonality restricted to 10 rows
orth10 = True
for a, i in enumerate(present):
    for b, j in enumerate(present):
        val = sum(SIZE[ci] * chi(i, ORDER[ci]) * chi(j, ORDER[ci]) for ci in range(25))
        if val != (W if a == b else 0):
            orth10 = False
report["checks"]["K3113_character_orthogonality_10x10"] = orth10

c_rows = cid_j["rows"]
assert c_rows == expected_rows
cid_coeff = cid_j["coefficients_class_sum_basis"]
coeff_formula_ok = True
for r in present:
    for c in ORDER:
        got = Fraction(cid_coeff[str(r)][c])
        want = Fraction(deg[r] * SIZE[col[c]] * chi(r, c), W)
        if got != want:
            coeff_formula_ok = False
            print("K3113 coeff mismatch", r, c, got, want)
report["checks"]["K3113_all_250_coefficients_match_di_absC_chi_over_W"] = coeff_formula_ok

# C1 checks
c1_ok = all(Fraction(cid_coeff[str(r)]["C1"]) == Fraction(deg[r] ** 2, W) for r in present)
report["checks"]["K3113_C1_coeffs_di2_over_W"] = c1_ok
report["details"]["K3113"] = {
    "C1_coeffs": {str(r): cid_coeff[str(r)]["C1"] for r in present},
    "row1_C1": cid_coeff["1"]["C1"],
    "row1_C2_stored": cid_coeff["1"]["C2"],
    "row1_C2_expected_mass": str(Fraction(deg[1] * SIZE[col["C2"]] * chi(1, "C2"), W)),
    "row1_C2_standard_class_sum_coefficient": str(Fraction(deg[1] * chi(1, "C2"), W)),
}

# mass sum per idempotent: stored coeff(C) is the total mass on class C:
# sum_C coeff(C) = d_i * (1/W) sum_C |C| chi_i(C) = delta_{i,triv}
mass_sum_ok = True
for r in present:
    s = sum(Fraction(cid_coeff[str(r)][c]) for c in ORDER)
    want = Fraction(1) if r == 1 else Fraction(0)
    if s != want:
        mass_sum_ok = False
        print("mass sum", r, s)
report["checks"]["K3113_mass_sum_equals_delta_i_triv"] = mass_sum_ok

# trace on V of each e_i (from stored mass coefficients):
trace_ok = True
ranks = []
for r in present:
    tr_e = sum(Fraction(cid_coeff[str(r)][c]) * pi_V[col[c]] for c in ORDER)
    want = M[str(r)] * deg[r]
    ranks.append(int(tr_e))
    if tr_e != want:
        trace_ok = False
        print("trace e_i on V", r, tr_e, want)
report["checks"]["K3113_trace_on_V_equals_Mi_di"] = trace_ok
report["details"]["K3113"]["ranks_from_trace_on_V"] = ranks
report["details"]["K3113"]["claimed_ranks"] = [11, 66, 30, 90, 400, 96, 210, 240, 576, 162]
report["checks"]["K3113_ranks_claim_matches"] = ranks == [11, 66, 30, 90, 400, 96, 210, 240, 576, 162]

# scalar by which e_i acts on each irrep j: (1/W) sum_C |C| d_i chi_i(C) chi_j(C) / d_j = delta_ij
action_ok = True
for r in present:
    for j in range(25):
        val = sum(Fraction(SIZE[ci] * deg[r] * chi(r, ORDER[ci]) * chi(j, ORDER[ci]), W * deg[j])
                  for ci in range(25))
        # This is (1/(W d_j)) sum_C |C| d_i chi_i chi_j. Sum_C |C| chi_i chi_j = W delta_ij
        want = Fraction(1) if r == j else Fraction(0)
        if val != want:
            action_ok = False
            print("action", r, j, val)
report["checks"]["K3113_e_i_acts_as_delta_ij_on_irreps"] = action_ok

# standard class-sum basis coefficients (without |C|) vs stored:
std_ok = all(Fraction(cid_coeff[str(r)][c]) == SIZE[col[c]] * Fraction(deg[r] * chi(r, c), W) for r in present for c in ORDER)
report["checks"]["K3113_stored_equals_absC_times_standard_class_sum_coeff"] = std_ok

# support projector from sum of stored masses
support_from_json = {c: sum(Fraction(cid_coeff[str(r)][c]) for r in present) for c in ORDER}
support_formula = {c: Fraction(SIZE[col[c]], W) * sum(deg[r] * chi(r, c) for r in present) for c in ORDER}
report["checks"]["K3113_sum_10_idempotents_equals_support_projector"] = support_from_json == support_formula
report["details"]["K3113"]["support_projector_C1"] = str(support_formula["C1"])
report["details"]["K3113"]["support_projector_C2"] = str(support_formula["C2"])

# ---------------------------------------------------------------- 3. K3116
absent = [r for r in range(25) if r not in set(present)]
absent_deg = [deg[r] for r in absent]
report["details"]["K3116"] = {"absent_rows": absent, "absent_degrees": absent_deg}
report["checks"]["K3116_absent_rows_match_claim"] = absent == [0, 2, 4, 5, 7, 9, 10, 12, 14, 16, 18, 19, 21, 22, 24]
report["checks"]["K3116_absent_degrees_match_claim"] = absent_deg == [1, 6, 10, 15, 15, 20, 20, 24, 30, 60, 60, 64, 80, 81, 90]

# center dim = #classes =25; image dim = #present =10; kernel dim=15
center_dim = len(ORDER)
img_dim = len(present)
ker_dim = len(absent)
report["checks"]["K3116_center_dim25"] = center_dim == 25 and grp["num_classes"] == 25
report["checks"]["K3116_image_dim10_kernel_dim15"] = (img_dim, ker_dim) == (10, 15)

# central character matrix rank (present rows) and full matrix rank
import sympy as sp
omega = [[Fraction(SIZE[col[c]] * chi(r, c), deg[r]) for c in ORDER] for r in range(25)]
rank_full = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in row] for row in omega]).rank()
rank_present = sp.Matrix([[sp.Rational(omega[r][j].numerator, omega[r][j].denominator) for j in range(25)]
                          for r in present]).rank()
report["checks"]["K3116_central_character_matrix_rank_full25"] = rank_full == 25
report["checks"]["K3116_central_character_matrix_rank_present10"] = rank_present == 10

# kernel projector coefficients from formula and JSON
ker_coeff = ker_j["kernel_projector_coefficients"]
ker_formula_ok = True
for c in ORDER:
    want = Fraction(SIZE[col[c]], W) * sum(deg[r] * chi(r, c) for r in absent)
    got = Fraction(ker_coeff[c])
    if got != want:
        ker_formula_ok = False
        print("ker coeff mismatch", c, got, want)
report["checks"]["K3116_all_25_kernel_projector_coefficients_match"] = ker_formula_ok
report["checks"]["K3116_C1_equals_587_over_864"] = Fraction(ker_coeff["C1"]) == Fraction(587, 864)
# e_ker = 1 - e_support masses
ker_is_1_minus_support = all(Fraction(ker_coeff[c]) == (Fraction(1) if c == "C1" else Fraction(0)) - support_formula[c]
                             for c in ORDER)
report["checks"]["K3116_kernel_projector_equals_1_minus_support"] = ker_is_1_minus_support
# kernel projector trace on V = 0, support
trace_ker = sum(Fraction(ker_coeff[c]) * pi_V[col[c]] for c in ORDER)
trace_sup = sum(support_formula[c] * pi_V[col[c]] for c in ORDER)
report["checks"]["K3116_trace_kernel_projector_on_V_zero"] = trace_ker == 0
report["checks"]["K3116_trace_support_projector_on_V_1881"] = trace_sup == 1881
report["details"]["K3116"]["trace_ker_on_V"] = str(trace_ker)
report["details"]["K3116"]["trace_support_on_V"] = str(trace_sup)
report["details"]["K3116"]["kernel_projector_C1"] = ker_coeff["C1"]
report["details"]["K3116"]["kernel_projector_C2"] = ker_coeff["C2"]
report["details"]["K3116"]["standard_class_sum_coeff_C2"] = str(Fraction(SIZE[col["C2"]], W) * sum(deg[r] * chi(r, "C2") for r in absent) / SIZE[col["C2"]])
# kernel = sum absent e_j; verify absent central characters independent and act 0 on V
abs_action_zero = True
for r in absent:
    tr_e = sum(Fraction(SIZE[ci] * deg[r] * chi(r, ORDER[ci]) * pi_V[ci], W) for ci in range(25))
    # e_r trace on V = d_r <chi_r, chi_V> = d_r M_r = 0
    if tr_e != 0 or M.get(str(r), 0) != 0:
        abs_action_zero = False
report["checks"]["K3116_absent_e_j_act_zero_on_V"] = abs_action_zero
# absent omega matrix rank 15
rank_absent = sp.Matrix([[sp.Rational(omega[r][j].numerator, omega[r][j].denominator) for j in range(25)]
                         for r in absent]).rank()
report["checks"]["K3116_absent_central_characters_rank15"] = rank_absent == 15

# ranks_on_V JSON vs M_i d_i
ranks_json = ker_j["ranks_on_V"]
ranks_want = [0] * 25
for r in present:
    ranks_want[r] = M[str(r)] * deg[r]
report["checks"]["K3116_ranks_on_V_match"] = ranks_json == ranks_want and sum(ranks_json) == 1881
report["details"]["K3116"]["ranks_on_V"] = ranks_json

# ---------------------------------------------------------------- summary
report["all_checks_pass"] = all(report["checks"].values())
report["failed_checks"] = [k for k, v in report["checks"].items() if not v]
with open(os.path.join(SCRATCH, "verify_results.json"), "w", encoding="utf-8") as fh:
    json.dump(report, fh, indent=1, sort_keys=True, ensure_ascii=False)

print("=== FAILED CHECKS ===")
for k, v in report["checks"].items():
    if not v:
        print("FAIL:", k)
print("=== KEY DETAILS ===")
for k in ["K3112", "K3113", "K3116"]:
    d = report["details"][k]
    if k == "K3112":
        print("lambda row2:", d["lambda_decomp_row2"])
        print("lambda row3:", d["lambda_decomp_row3"])
        print("sym row2:", d["sym_decomp_row2"])
        print("sym row3:", d["sym_decomp_row3"])
        print("lambda dims row2/3:", d["lambda_dims_row2"], d["lambda_dims_row3"])
        print("sym dims row2/3:", d["sym_dims_row2"], d["sym_dims_row3"])
        print("pi_lines:", d["pi_lines27_decomp"])
        print("1+L5+Sym2 row2:", d["literal_1_plus_L5_plus_Sym2_row2"], "dim", d["literal_1_plus_L5_plus_Sym2_row2_dim"])
        print("L5+Sym2 row2:", d["Lambda5_plus_Sym2_row2"], "dim", d["Lambda5_plus_Sym2_row2_dim"])
        print("1+L5+Sym2 row3:", d["literal_1_plus_L5_plus_Sym2_row3"], "dim", d["literal_1_plus_L5_plus_Sym2_row3_dim"])
        print("L5+Sym2 row3:", d["Lambda5_plus_Sym2_row3"], "dim", d["Lambda5_plus_Sym2_row3_dim"])
        print("V+Sym2 row3:", d["V_plus_Sym2_row3"])
    elif k == "K3113":
        print("ranks from trace:", d["ranks_from_trace_on_V"])
        print("C1 coeffs:", d["C1_coeffs"])
        print("row1 C1/C2:", d["row1_C1"], d["row1_C2_stored"], "mass C2:", d["row1_C2_expected_mass"], "class-sum coeff C2:", d["row1_C2_standard_class_sum_coefficient"])
        print("support C1/C2:", d["support_projector_C1"], d["support_projector_C2"])
    elif k == "K3116":
        print("absent rows:", d["absent_rows"], "absent degrees:", d["absent_degrees"])
        print("kernel C1/C2:", d["kernel_projector_C1"], d["kernel_projector_C2"], "class-sum C2:", d["standard_class_sum_coeff_C2"])
        print("trace ker/support:", d["trace_ker_on_V"], d["trace_support_on_V"])
print("all checks pass:", report["all_checks_pass"], "n checks:", len(report["checks"]))
print("saved verify_results.json")
