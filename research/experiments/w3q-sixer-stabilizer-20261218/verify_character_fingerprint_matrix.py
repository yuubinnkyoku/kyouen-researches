"""Independent verification of K3089 character_fingerprint_matrix.py / .json.

Reads the repo inputs read-only, rebuilds the 25x10 fingerprint matrix and the
multiplicity matrix from scratch, and computes rank / Smith normal form /
nullspace / modular ranks with (i) sympy, (ii) a separately written pure-Python
exact SNF and Fraction rank/mod-p rank implementation, and (iii) a cross-check
of the multiplicity data against the W(E6) character table in the same output
directory.  Writes only fingerprint_verify_result.json next to this script.
"""
import hashlib
import itertools
import json
import os
from fractions import Fraction
from math import gcd

import sympy
from sympy import Matrix, ZZ, eye
from sympy.matrices.normalforms import (
    invariant_factors, smith_normal_decomp,
)

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
EXP = os.path.join(REPO, "research", "experiments", "w3q-sixer-stabilizer-20261218")
OUT = os.path.join(EXP, "output")

EXPECTED_SCHEMES = ["lines27", "ds36", "tri45", "sixers72", "int135",
                    "skew216", "pairs351", "flags135", "sixerline432",
                    "dsline432"]
EXPECTED_LABELS = ["C%d" % i for i in range(1, 26)]
EXPECTED_BASIS = ["lines27", "ds36", "tri45", "sixers72", "int135",
                  "skew216", "sixerline432"]
EXPECTED_ROWS = [1, 3, 6, 8, 11, 13, 15, 17, 20, 23]
EXPECTED_SNF = [1, 1, 1, 1, 1, 2, 2]
PRIMES = [2, 3, 5, 7, 11, 13]
EXTRA_PRIMES = [17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
                73, 79, 83, 89, 97]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# Pure-Python exact linear algebra (independent of sympy)
# ---------------------------------------------------------------------------

def snf_mine(Ain):
    """Nonzero invariant factors of an integer matrix via textbook SNF."""
    a = [list(row) for row in Ain]
    m, n = len(a), len(a[0])
    out = []
    t = 0
    while t < min(m, n):
        pos = None
        for i in range(t, m):
            for j in range(t, n):
                v = abs(a[i][j])
                if v and (pos is None or v < pos[0]):
                    pos = (v, i, j)
        if pos is None:
            break
        _, i, j = pos
        a[t], a[i] = a[i], a[t]
        for row in a:
            row[t], row[j] = row[j], row[t]
        for _step in range(20000):
            changed = False
            for i in range(t + 1, m):
                if a[i][t]:
                    q = a[i][t] // a[t][t]
                    for k in range(t, n):
                        a[i][k] -= q * a[t][k]
                    if a[i][t]:
                        a[t], a[i] = a[i], a[t]
                        changed = True
                        break
            if changed:
                continue
            for j in range(t + 1, n):
                if a[t][j]:
                    q = a[t][j] // a[t][t]
                    for k in range(t, m):
                        a[k][j] -= q * a[k][t]
                    if a[t][j]:
                        for k in range(m):
                            a[k][t], a[k][j] = a[k][j], a[k][t]
                        changed = True
                        break
            if changed:
                continue
            bad = None
            for i in range(t + 1, m):
                for j in range(t + 1, n):
                    if a[i][j] % a[t][t]:
                        bad = i
                        break
                if bad is not None:
                    break
            if bad is not None:
                for k in range(t, n):
                    a[t][k] += a[bad][k]
                continue
            break
        else:
            raise RuntimeError("own SNF did not converge at pivot %d" % t)
        out.append(abs(a[t][t]))
        t += 1
    return out


def rank_q_mine(rows):
    """Rank over Q via Fraction elimination."""
    a = [[Fraction(x) for x in row] for row in rows]
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if a[i][c]:
                piv = i
                break
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        pv = a[r][c]
        a[r] = [x / pv for x in a[r]]
        for i in range(r + 1, m):
            f = a[i][c]
            if f:
                a[i] = [a[i][j] - f * a[r][j] for j in range(n)]
        r += 1
    return r


def rank_mod(rows, p):
    """Rank over F_p by Gaussian elimination."""
    a = [[x % p for x in row] for row in rows]
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if a[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        inv = pow(a[r][c], p - 2, p)
        a[r] = [(x * inv) % p for x in a[r]]
        for i in range(r + 1, m):
            f = a[i][c]
            if f:
                a[i] = [(a[i][j] - f * a[r][j]) % p for j in range(n)]
        r += 1
    return r


def det3(rows, cols):
    a = [[rows[i][j] for j in cols] for i in range(3)]
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))


def main():
    files = ["we6_set_census.json", "character_fingerprint_matrix.json",
             "character_fingerprint_matrix.py", "w_e6_character_table.json",
             "field_spectrum.json"]
    file_info = {}
    for f in files:
        p = os.path.join(EXP, f) if f.endswith(".py") else os.path.join(OUT, f)
        file_info[f] = {"sha256": sha256(p), "size": os.path.getsize(p)}
    cen = load("we6_set_census.json")
    out = load("character_fingerprint_matrix.json")

    # ---- rebuild M from census cycle_types ---------------------------------
    schemes = cen["schemes"]
    ctypes = cen["cycle_types"]
    labels = sorted(ctypes["lines27"], key=lambda c: int(c[1:]))
    expected_checks = {}
    expected_checks["schemes_match_expected"] = schemes == EXPECTED_SCHEMES
    expected_checks["classes_match_expected"] = labels == EXPECTED_LABELS
    expected_checks["all_schemes_have_25_classes"] = all(
        sorted(ctypes[S], key=lambda c: int(c[1:])) == EXPECTED_LABELS
        for S in schemes)
    expected_checks["all_cycle_types_sum_to_size"] = all(
        isinstance(x, int) and x > 0 for S in schemes for c in labels
        for x in ctypes[S][c]) and all(
        sum(ctypes[S][c]) == cen["sizes"][S] for S in schemes for c in labels)
    M = [[sum(1 for x in ctypes[S][c] if x == 1) for S in schemes]
         for c in labels]
    expected_checks["matrix_shape_25x10"] = (
        len(M) == 25 and all(len(row) == 10 for row in M))
    expected_checks["matrix_matches_json"] = M == out["matrix"]
    expected_checks["schemes_match_json"] = schemes == out["schemes"]
    expected_checks["classes_match_json"] = labels == out["classes"]
    expected_checks["C1_row_equals_sizes"] = (
        M[0] == [cen["sizes"][S] for S in schemes])
    # distinct column count (supports 'exactly 3 relations')
    cols = [tuple(M[r][j] for r in range(25)) for j in range(10)]
    groups = {}
    for j, col in enumerate(cols):
        groups.setdefault(col, []).append(schemes[j])
    dup_groups = sorted([sorted(v) for v in groups.values() if len(v) > 1])
    distinct_cols = len(groups)

    # ---- claim 1: rank / SNF / modular ranks ------------------------------
    A = Matrix(M)
    rank_sympy = int(A.rank())
    rank_frac = rank_q_mine(M)
    inv_raw = [int(x) for x in invariant_factors(A)]
    snf_sympy = [x for x in inv_raw if x]
    snf_own = snf_mine(M)
    rank_from_snf = len(snf_own)

    # sympy returns (diagonal normal form, left transform, right transform):
    #     diag_form == left_transform * A * right_transform
    diag_form, Uleft, Vright = smith_normal_decomp(A, domain=ZZ)
    decomp_s_ok = bool(diag_form == Uleft * A * Vright)
    detU = int(Uleft.det())
    detV = int(Vright.det())
    diagS = [int(diag_form[i, i]) for i in range(min(diag_form.shape))]
    diagS_nonzero = [x for x in diagS if x]

    # a nonzero 7x7 minor of the 7-column basis, for a self-contained rank>=7
    bcols = [schemes.index(s) for s in EXPECTED_BASIS]
    B = [[row[j] for j in bcols] for row in M]
    Bm = Matrix(B)
    rank_B_sympy = int(Bm.rank())
    rank_B_frac = rank_q_mine(B)
    snf_B_sympy = [int(x) for x in invariant_factors(Bm) if x]
    snf_B_own = snf_mine(B)
    # pivot rows of B^T = independent rows of B
    _, piv_rows = Bm.T.rref()
    piv_rows = list(piv_rows)
    minor = Bm[piv_rows, :]
    minor_det = int(minor.det())
    rank_witness = {"rows": [int(i) for i in piv_rows], "det": minor_det}

    ranks_mod = {p: rank_mod(M, p) for p in PRIMES + EXTRA_PRIMES}
    ranks_mod_expected = {2: 5, 3: 7, 5: 7, 7: 7, 11: 7, 13: 7}
    ranks_mod_out = {int(k): int(v) for k, v in out["ranks_mod_p"].items()}
    n_even = sum(1 for d in snf_sympy if d % 2 == 0)
    mod_consistency = all(
        rank_sympy - ranks_mod[p] == sum(1 for d in snf_sympy if d % p == 0)
        for p in PRIMES + EXTRA_PRIMES)
    extra_primes_rank7 = all(ranks_mod[p] == 7 for p in EXTRA_PRIMES)
    torsion_order = 1
    for d in snf_sympy:
        torsion_order *= d

    # ---- claim 2: relations / nullspace -----------------------------------
    sidx = {s: i for i, s in enumerate(schemes)}
    rel_expected = []
    for terms in ((("pairs351", 1), ("int135", -1), ("skew216", -1)),
                  (("flags135", 1), ("int135", -1)),
                  (("dsline432", 1), ("sixerline432", -1))):
        v = [0] * 10
        for s, c in terms:
            v[sidx[s]] += c
        rel_expected.append(v)
    R = Matrix(rel_expected)
    rel_product_ok = all(
        sum(M[r][j] * v[j] for j in range(10)) == 0
        for r in range(25) for v in rel_expected)
    rel_rank_sympy = int(R.rank())
    rel_rank_frac = rank_q_mine(rel_expected)
    rel_matches_json = rel_expected == out["relations"]
    # explicit natural-language equalities
    col = [tuple(M[r][j] for r in range(25)) for j in range(10)]
    eq_pairs = all(col[sidx["pairs351"]][r] ==
                   col[sidx["int135"]][r] + col[sidx["skew216"]][r]
                   for r in range(25))
    eq_flags = col[sidx["flags135"]] == col[sidx["int135"]]
    eq_dsline = col[sidx["dsline432"]] == col[sidx["sixerline432"]]

    ns = A.nullspace()                       # 10-dim column vectors
    ns_rows = [[int(x) if x.is_Integer else x for x in list(v)] for v in ns]
    dim_null = len(ns)
    stack = Matrix(rel_expected + ns_rows)
    stack_rank = int(stack.rank())
    span_ok = dim_null == 3 and rel_rank_sympy == 3 and stack_rank == 3
    # R spans the full INTEGER kernel iff its 3x3 minors have gcd 1
    g = 0
    for cols3 in itertools.combinations(range(10), 3):
        g = gcd(g, abs(det3(rel_expected, cols3)))
    rel_saturated = (g == 1)

    # ---- claim 3: 7-column basis ------------------------------------------
    basis_cols_json = out["basis_columns"]
    basis_ok = (basis_cols_json == EXPECTED_BASIS and
                snf_B_sympy == EXPECTED_SNF and
                snf_B_own == EXPECTED_SNF and
                rank_B_sympy == 7 and rank_B_frac == 7)
    # every non-basis column is an explicit integer combination of basis cols
    basis_combos = {
        "pairs351": (["int135", "skew216"], [1, 1]),
        "flags135": (["int135"], [1]),
        "dsline432": (["sixerline432"], [1]),
    }
    combo_ok = True
    for s, (names, coefs) in basis_combos.items():
        for r in range(25):
            if M[r][sidx[s]] != sum(
                    c * M[r][sidx[n]] for n, c in zip(names, coefs)):
                combo_ok = False

    # ---- claim 4: multiplicity matrix ------------------------------------
    dec = cen["character_decompositions"]
    rows_set = sorted({it["row"] for S in schemes for it in dec[S]})
    no_dupes = all(len({it["row"] for it in dec[S]}) == len(dec[S])
                   for S in schemes)
    decomp_consistent = True
    for S in schemes:
        tot = sum(it["degree"] * it["multiplicity"] for it in dec[S])
        if tot != cen["sizes"][S]:
            decomp_consistent = False
        if any(it["multiplicity"] <= 0 for it in dec[S]):
            decomp_consistent = False
    mult = [[next((it["multiplicity"] for it in dec[S]
                   if it["row"] == r), 0) for S in schemes] for r in rows_set]
    mult_matches_json = (rows_set == out["multiplicity_rows"] and
                         mult == out["multiplicity_matrix"])
    Mm = Matrix(mult)
    rank_mult_sympy = int(Mm.rank())
    rank_mult_frac = rank_q_mine(mult)
    snf_mult_sympy = [int(x) for x in invariant_factors(Mm) if x]
    snf_mult_own = snf_mine(mult)

    # ---- independent character-table cross-check -------------------------
    chars = load("w_e6_character_table.json")
    fs = load("field_spectrum.json")
    ct_labels = chars["labels"]
    cv = chars["character_values"]
    deg = chars["degrees"]
    pc = {e["short_label"]: e for e in fs["per_class"]}
    csizes = [pc[l]["size"] for l in labels]
    W = 51840
    xcheck = {}
    xcheck["labels_align"] = (ct_labels == labels and
                              [e["short_label"] for e in fs["per_class"]] == labels)
    xcheck["class_sizes_sum_W"] = sum(csizes) == W
    # orthogonality: rows of cv are irreps, classes k with weights |C_k|
    X = Matrix([[cv[i][k] for i in range(25)] for k in range(25)])  # classes x irreps
    G = X.T * Matrix.diag(*csizes) * X
    xcheck["character_table_orthonormal"] = (G == W * eye(25))
    xcheck["degrees_match_identity_values"] = all(
        cv[i][0] == deg[i] for i in range(25))
    xcheck["irreps_independent_rank_25"] = int(X.rank()) == 25
    # recompute all 25 x 10 multiplicities via inner product, from M and cv
    mult_full = []
    integral = True
    for i in range(25):
        row = []
        for j in range(10):
            s = sum(csizes[k] * M[k][j] * cv[i][k] for k in range(25))
            if s % W:
                integral = False
            row.append(s // W)
        mult_full.append(row)
    xcheck["inner_product_integral"] = integral
    nonzero_rows = [i for i in range(25) if any(mult_full[i])]
    xcheck["union_rows_match"] = (nonzero_rows == rows_set == EXPECTED_ROWS)
    xcheck["mult_matrix_recomputed_from_chars"] = (
        [mult_full[i] for i in rows_set] == mult)
    xcheck["census_decomps_match_char_recompute"] = all(
        sorted(dec[S], key=lambda it: it["row"]) ==
        [{"row": i, "degree": deg[i], "multiplicity": mult_full[i][j]}
         for i in range(25) if mult_full[i][j]]
        for j, S in enumerate(schemes))
    xcheck["M_reconstructed_from_mult"] = (X * Matrix(mult_full) == A)
    xcheck["full_mult_rank_7"] = int(Matrix(mult_full).rank()) == 7
    xcheck["full_mult_snf_ones"] = (
        [int(x) for x in invariant_factors(Matrix(mult_full)) if x] == [1] * 7)
    xcheck["full_mult_same_nullspace_as_M"] = (
        len(Matrix(mult_full).nullspace()) == 3 and
        all(sum(mult_full[i][j] * v[j] for j in range(10)) == 0
            for i in range(25) for v in rel_expected) and
        int(Matrix(rel_expected + [[int(x) for x in list(w)]
               for w in Matrix(mult_full).nullspace()]).rank()) == 3)
    xcheck["field_spectrum_lines27_cycle_types_match"] = all(
        list(pc[l]["cycle_type_27"]) == ctypes["lines27"][l] for l in labels)
    sixi = sidx["sixers72"]
    xcheck["field_spectrum_sixers_fixed_matches"] = all(
        pc[l]["sixers_fixed"] == M[k][sixi] for k, l in enumerate(labels))
    xcheck["census_boolean_checks_all_true"] = all(
        v for k, v in cen["checks"].items() if isinstance(v, bool))

    # ---- checks dict in the JSON ------------------------------------------
    recomputed_checks = {
        "rank_7": rank_sympy == 7,
        "snf_1_5_2_2": snf_sympy == EXPECTED_SNF,
        "three_relations_hold": rel_product_ok,
        "relation_space_dim_3": (rel_rank_sympy == 3 and 10 - rank_sympy == 3),
        "basis_submatrix_snf_same": snf_B_sympy == EXPECTED_SNF,
        "multiplicity_matrix_rank_7_snf_all_1": (
            rank_mult_sympy == 7 and snf_mult_sympy == [1] * 7),
        "union_irreps_10": rows_set == EXPECTED_ROWS,
        "rank_mod_p_matches_snf": (
            all(ranks_mod[p] == ranks_mod_expected[p] for p in PRIMES) and
            rank_sympy - ranks_mod[2] == n_even),
    }
    checks_json = out["checks"]
    checks_match = recomputed_checks == checks_json
    checks_all_true = (all(v is True for v in checks_json.values()) and
                       all(isinstance(v, bool) for v in checks_json.values()))

    # ---- assemble ----------------------------------------------------------
    res = {
        "files": file_info,
        "sympy_version": sympy.__version__,
        "matrix_sha256_canonical": hashlib.sha256(
            json.dumps(M, separators=(",", ":")).encode()).hexdigest(),
        "data_checks": expected_checks,
        "distinct_columns": distinct_cols,
        "duplicate_column_groups": dup_groups,
        "claim1": {
            "rank_Q_sympy": rank_sympy,
            "rank_Q_fraction": rank_frac,
            "rank_from_own_snf": rank_from_snf,
            "rank_B_sympy": rank_B_sympy,
            "rank_B_fraction": rank_B_frac,
            "rank_witness_7x7_minor": rank_witness,
            "snf_nonzero_sympy": snf_sympy,
            "snf_plain_sympy": inv_raw,
            "snf_own": snf_own,
            "snf_expected": EXPECTED_SNF,
            "smith_decomp_U_S_V_equals_M": decomp_s_ok,
            "smith_decomp_detU": detU,
            "smith_decomp_detV": detV,
            "smith_decomp_diag": diagS,
            "smith_decomp_nonzero_diag": diagS_nonzero,
            "torsion_order": torsion_order,
            "torsion_factors": [d for d in snf_sympy if d > 1],
            "coker_free_rank_for_Z10_to_Z25": 25 - rank_sympy,
            "saturation_index": torsion_order,
            "ranks_mod_p": {str(p): ranks_mod[p]
                            for p in PRIMES + EXTRA_PRIMES},
            "ranks_mod_p_target": {str(p): ranks_mod_expected[p]
                                   for p in PRIMES},
            "ranks_mod_p_matches_json": (
                {str(p): ranks_mod[p] for p in PRIMES} == out["ranks_mod_p"]),
            "rank_drop_equals_p_divisible_all_primes": mod_consistency,
            "extra_primes_all_rank_7": extra_primes_rank7,
        },
        "claim2": {
            "relations": rel_expected,
            "relations_match_json": rel_matches_json,
            "all_relations_hold": rel_product_ok,
            "pairs_eq_int_plus_skew": eq_pairs,
            "flags_eq_int": eq_flags,
            "dsline_eq_sixerline": eq_dsline,
            "relation_matrix_rank": rel_rank_sympy,
            "relation_matrix_rank_fraction": rel_rank_frac,
            "nullspace_dim_sympy": dim_null,
            "nullspace_dim_expected": 10 - rank_sympy,
            "relation_span_nullspace": span_ok,
            "stacked_relation_nullspace_rank": stack_rank,
            "integer_kernel_saturated_gcd_3x3_minors": g,
            "relations_generate_full_integer_kernel": rel_saturated,
        },
        "claim3": {
            "basis_columns": basis_cols_json,
            "basis_columns_match": basis_cols_json == EXPECTED_BASIS,
            "basis_column_indices": bcols,
            "basis_rank_sympy": rank_B_sympy,
            "basis_rank_fraction": rank_B_frac,
            "basis_snf_sympy": snf_B_sympy,
            "basis_snf_own": snf_B_own,
            "basis_snf_expected": EXPECTED_SNF,
            "nonbasis_columns_are_integer_combos": combo_ok,
        },
        "claim4": {
            "union_rows": rows_set,
            "union_rows_expected": EXPECTED_ROWS,
            "no_duplicate_rows_in_decomposition": no_dupes,
            "decomposition_totals_match_sizes": decomp_consistent,
            "multiplicity_matrix": mult,
            "multiplicity_matches_json": mult_matches_json,
            "rank_sympy": rank_mult_sympy,
            "rank_fraction": rank_mult_frac,
            "snf_sympy": snf_mult_sympy,
            "snf_own": snf_mult_own,
        },
        "claim5": {
            "checks_in_json": checks_json,
            "checks_all_true": checks_all_true,
            "checks_recomputed": recomputed_checks,
            "checks_match_recomputed": checks_match,
            "n_checks": len(checks_json),
        },
        "character_table_crosscheck": xcheck,
        "other_json_fields_match": {
            "rank_Q": out.get("rank_Q") == rank_sympy,
            "snf_nonzero": out.get("snf_nonzero") == snf_sympy,
            "relation_space_dim": out.get("relation_space_dim") == rel_rank_sympy,
            "basis_snf": out.get("basis_snf") == snf_B_sympy,
            "multiplicity_snf": out.get("multiplicity_snf") == snf_mult_sympy,
            "multiplicity_rows": out.get("multiplicity_rows") == rows_set,
            "multiplicity_matrix": out.get("multiplicity_matrix") == mult,
            "relations": out.get("relations") == rel_expected,
            "torsion_string": out.get("torsion") == "(Z/2)^2",
        },
        "verdict": "CONFIRM" if all([
            all(expected_checks.values()),
            rank_sympy == 7, rank_frac == 7,
            snf_sympy == EXPECTED_SNF, snf_own == EXPECTED_SNF,
            decomp_s_ok, abs(detU) == 1, abs(detV) == 1,
            {2: ranks_mod[2], **{p: ranks_mod[p] for p in PRIMES[1:]}}
            == ranks_mod_expected,
            mod_consistency,
            rel_product_ok, rel_matches_json, rel_rank_sympy == 3,
            span_ok, rel_saturated, eq_pairs, eq_flags, eq_dsline,
            basis_ok, combo_ok,
            rows_set == EXPECTED_ROWS, mult_matches_json,
            rank_mult_sympy == 7, snf_mult_sympy == [1] * 7,
            checks_match, checks_all_true,
            all(xcheck.values()),
        ]) else "REFUTE",
    }
    with open(os.path.join(HERE, "fingerprint_verify_result.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("VERDICT:", res["verdict"])
    print("data checks:", all(expected_checks.values()),
          [k for k, v in expected_checks.items() if not v])
    print("rank Q:", rank_sympy, rank_frac, rank_from_snf,
          "minor det", minor_det, "rows", rank_witness["rows"])
    print("SNF sympy:", snf_sympy, "own:", snf_own, "plain:", inv_raw)
    print("smith shapes diag/left/right:", diag_form.shape, Uleft.shape,
          Vright.shape, "left*A*right==diag:", decomp_s_ok,
          "detU", detU, "detV", detV)
    print("mod ranks:", {p: ranks_mod[p] for p in PRIMES + EXTRA_PRIMES})
    print("relations ok:", rel_product_ok, "rank", rel_rank_sympy,
          "nullity", dim_null, "span", span_ok, "saturated gcd", g)
    print("basis snf:", snf_B_sympy, snf_B_own, "rank", rank_B_sympy)
    print("mult rows:", rows_set, "rank", rank_mult_sympy,
          "snf", snf_mult_sympy, "own", snf_mult_own)
    print("checks match:", checks_match, "all true:", checks_all_true)
    print("xcheck:", {k: v for k, v in xcheck.items()})
    print("other fields:", res["other_json_fields_match"])
    return res


if __name__ == "__main__":
    main()
