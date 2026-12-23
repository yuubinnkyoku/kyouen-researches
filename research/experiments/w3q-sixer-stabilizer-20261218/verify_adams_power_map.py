#!/usr/bin/env python3
"""Independent verification of K3075's Adams/power-map computation.

Reads only the existing experiment outputs in the repository (never imports repo
code and never writes there) and recomputes every claimed quantity from the raw
class table, character table, cycle types, class sizes and zeta trace words.
Writes adams_verify_results.json next to this script.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parent
REPO = Path(r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches")
EXP = REPO / "research" / "experiments" / "w3q-sixer-stabilizer-20261218"
OUT = EXP / "output"
W = 51840
DS = list(range(2, 13))
INPUT_NAMES = [
    "field_spectrum.json",
    "w_e6_character_table.json",
    "we6_set_census.json",
    "zeta_weil_polynomials.json",
    "base_change_correlation.json",
    "base_change_cross_correlation.json",
    "adams_power_map.json",
    "class_power_map.json",
    "verify_f2048_geometry.json",
]


def load(name):
    with open(OUT / name, encoding="utf-8") as fh:
        return json.load(fh)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fstr(x):
    return str(x)


def pow_cycle_type(cycle_type, d):
    """Cycle type of g^d for a permutation with cycle lengths `cycle_type`."""
    out = []
    for length in cycle_type:
        multiplicity = math.gcd(length, d)
        out.extend([length // multiplicity] * multiplicity)
    return tuple(sorted(out, reverse=True))


def rank_exact(matrix):
    """Exact rank over Q by Fraction Gaussian elimination."""
    rows = [[Fraction(x) for x in row] for row in matrix]
    n, m = len(rows), len(rows[0])
    r = 0
    for col in range(m):
        pivot = next((i for i in range(r, n) if rows[i][col] != 0), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        pv = rows[r][col]
        for i in range(r + 1, n):
            if rows[i][col] == 0:
                continue
            factor = rows[i][col] / pv
            for j in range(col, m):
                rows[i][j] -= factor * rows[r][j]
        r += 1
    return r


def rank_mod(matrix, prime):
    """Rank over F_prime (a second, independent exact check)."""
    rows = [[x % prime for x in row] for row in matrix]
    n, m = len(rows), len(rows[0])
    r = 0
    for col in range(m):
        pivot = next((i for i in range(r, n) if rows[i][col] != 0), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        inv = pow(rows[r][col], prime - 2, prime)
        for i in range(r + 1, n):
            if rows[i][col] == 0:
                continue
            factor = rows[i][col] * inv % prime
            for j in range(col, m):
                rows[i][j] = (rows[i][j] - factor * rows[r][j]) % prime
        r += 1
    return r


def inverse_fraction(matrix):
    """Exact inverse of a square integer matrix, using Gauss-Jordan over Q."""
    n = len(matrix)
    aug = [[Fraction(matrix[i][j]) for j in range(n)]
           + [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if aug[i][col] != 0), None)
        if pivot is None:
            raise ValueError("singular matrix")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for i in range(n):
            if i == col or aug[i][col] == 0:
                continue
            factor = aug[i][col]
            aug[i] = [aug[i][j] - factor * aug[col][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def matmul(a, b):
    n, k, m = len(a), len(b), len(b[0])
    return [[sum(a[i][t] * b[t][j] for t in range(k)) for j in range(m)]
            for i in range(n)]


def interp_terms(m1_row, n_row, degrees):
    return [
        {"row": j, "degree": degrees[j], "m1_S": m1_row[j],
         "n_d_T": n_row[j], "product": m1_row[j] * n_row[j]}
        for j in range(len(degrees)) if m1_row[j] * n_row[j] != 0
    ]


def main():
    raw = {name: load(name) for name in INPUT_NAMES}
    fs = raw["field_spectrum.json"]
    ctbl = raw["w_e6_character_table.json"]
    cen = raw["we6_set_census.json"]
    zeta = raw["zeta_weil_polynomials.json"]
    k3073 = raw["base_change_correlation.json"]
    k3074 = raw["base_change_cross_correlation.json"]
    adams = raw["adams_power_map.json"]
    old = raw["class_power_map.json"]
    prior_group = raw["verify_f2048_geometry.json"]

    classes = [f"C{i}" for i in range(1, 26)]
    labels = sorted([e["short_label"] for e in fs["per_class"]],
                    key=lambda c: int(c[1:]))
    rec = {e["short_label"]: e for e in fs["per_class"]}
    labels_ct = ctbl["labels"]
    schemes = cen["schemes"]
    cv = ctbl["character_values"]
    degrees = ctbl["degrees"]
    sizes = {c: rec[c]["size"] for c in classes}
    index = {c: i for i, c in enumerate(classes)}
    assert labels == classes
    assert labels_ct == classes
    assert all(c in rec for c in classes)
    assert set(schemes) == set(cen["sizes"])

    failures = []
    def check(name, ok, detail=None):
        if not ok:
            failures.append({"check": name, "detail": detail})
        return bool(ok)

    input_checks = {}
    input_checks["labels_exact_C1_to_C25"] = check(
        "labels", labels == classes and labels_ct == classes)
    input_checks["sum_class_sizes_51840"] = check(
        "sum_sizes", sum(sizes.values()) == W, sum(sizes.values()))
    input_checks["class_orders_divide_360"] = check(
        "orders_divide_360", all(360 % rec[c]["order"] == 0 for c in classes))

    # Character table: degrees, rows at identity, row 0 = sign, row 1 = trivial,
    # and orthogonality using the raw class sizes.
    ct_errors = []
    for i in range(25):
        for j in range(25):
            dot = sum(sizes[c] * cv[i][index[c]] * cv[j][index[c]]
                      for c in classes)
            want = W if i == j else 0
            if dot != want:
                ct_errors.append((i, j, dot, want))
    deg_at_identity = [cv[i][index["C1"]] for i in range(25)]
    row0_ok = all(abs(x) == 1 for x in cv[0]) and cv[0][index["C1"]] == 1
    row1_ok = all(x == 1 for x in cv[1])
    input_checks["character_orthonormal"] = check("char_orth", not ct_errors,
                                                   ct_errors[:5])
    input_checks["degrees_at_identity"] = check(
        "deg_identity", degrees == deg_at_identity,
        (degrees, deg_at_identity))
    input_checks["sum_degree_squares_51840"] = check(
        "deg_sq", sum(d * d for d in degrees) == W, sum(d * d for d in degrees))
    input_checks["row0_sign_row1_trivial"] = check(
        "row0_row1", row0_ok and row1_ok, (cv[0], cv[1]))

    # Cycle types of all census sets.
    ct_sum_ok = True
    ct_sizes_ok = True
    for S in schemes:
        for c in classes:
            if sum(cen["cycle_types"][S][c]) != cen["sizes"][S]:
                ct_sum_ok = False
            if c == "C1" and len(cen["cycle_types"][S][c]) != cen["sizes"][S]:
                ct_sizes_ok = False
    input_checks["cycle_types_sum_to_set_sizes"] = check(
        "ct_sum", ct_sum_ok and ct_sizes_ok)

    # Trace-word consistency with field_spectrum and zeta outputs.
    tw_lengths = {c: len(zeta["class_results"][c]["trace_word"])
                  for c in classes}
    input_checks["trace_word_length_equals_order"] = check(
        "tw_len", all(tw_lengths[c] == rec[c]["order"] for c in classes),
        tw_lengths)
    input_checks["trace_word_starts_at_trace_and_ends_at_7"] = check(
        "tw_ends", all(
            zeta["class_results"][c]["trace_word"][0] == rec[c]["trace"]
            and zeta["class_results"][c]["trace_word"][-1] == 7
            for c in classes))
    input_checks["zeta_sizes_orders_match_field_spectrum"] = check(
        "zeta_match", all(
            zeta["class_results"][c]["size"] == rec[c]["size"]
            and zeta["class_results"][c]["order"] == rec[c]["order"]
            for c in classes))

    # ------------------------------------------------------------------
    # 1. Power map from the three invariants, independently of the script.
    # ------------------------------------------------------------------
    base_key = {
        c: (rec[c]["order"], rec[c]["trace"],
            tuple(sorted(rec[c]["cycle_type_27"], reverse=True)))
        for c in classes
    }
    input_checks["base_invariant_tuple_unique"] = check(
        "base_key_unique", len(set(base_key.values())) == 25,
        len(set(base_key.values())))
    inverse_key = {v: c for c, v in base_key.items()}
    cp = {1: {c: c for c in classes}}
    key_detail = {}
    for d in DS:
        mapping = {}
        target_keys = {}
        for c in classes:
            tw = zeta["class_results"][c]["trace_word"]
            new_order = rec[c]["order"] // math.gcd(rec[c]["order"], d)
            # trace_word[j] = trace(g^(j+1)); periodic with period order.
            new_trace = tw[(d - 1) % len(tw)]
            new_cycle = pow_cycle_type(rec[c]["cycle_type_27"], d)
            key = (new_order, new_trace, new_cycle)
            target_keys.setdefault(key, []).append(c)
            mapping[c] = inverse_key.get(key)
        cp[d] = mapping
        key_detail[d] = {
            "distinct_target_tuples": len(target_keys),
            "all_target_keys_found": all(mapping[c] is not None for c in classes),
            "unmatched_sources": [c for c in classes if mapping[c] is None],
        }
        check(f"power_map_d{d}_all_defined", all(mapping[c] is not None
                                                 for c in classes))
        check(f"power_map_d{d}_target_keys_unique", len(target_keys) ==
              len(set(mapping.values())))
    input_checks["every_power_target_key_matches_a_unique_class"] = check(
        "power_target_match",
        all(all(cp[d][c] is not None for c in classes) for d in DS))

    image_sizes = {d: len(set(cp[d].values())) for d in DS}
    fixed_classes = {d: sum(cp[d][c] == c for c in classes) for d in DS}

    old_map = {int(k): v for k, v in old["power"].items() if k.isdigit()}
    old_mismatches = {
        d: [(c, cp[d][c], old_map[d][c]) for c in classes
            if cp[d][c] != old_map[d][c]]
        for d in range(2, 7)
    }
    check("power_map_d2_to_d6_matches_group_enumeration_old_map",
          all(not v for v in old_mismatches.values()))

    # High powers obtained by composition from the old, group-enumerated maps;
    # 7 and 11 are the identity power maps (gcd(d,30)=1).
    composed_from_old = {7: {c: c for c in classes},
                         8: {}, 9: {}, 10: {},
                         11: {c: c for c in classes}, 12: {}}
    for c in classes:
        composed_from_old[8][c] = old_map[2][old_map[4][c]]   # (g^4)^2
        composed_from_old[9][c] = old_map[3][old_map[3][c]]   # (g^3)^3
        composed_from_old[10][c] = old_map[2][old_map[5][c]]  # (g^5)^2
        composed_from_old[12][c] = old_map[2][old_map[6][c]]  # (g^6)^2
    composed_mismatches = {
        d: [(c, cp[d][c], composed_from_old[d][c]) for c in classes
            if cp[d][c] != composed_from_old[d][c]]
        for d in (7, 8, 9, 10, 11, 12)
    }
    check("power_map_d7_d12_matches_old_composition_or_identity",
          all(not v for v in composed_mismatches.values()))
    # d=7 and d=11 are individually sustained by the existing independent
    # full 51840-element group enumeration recorded in verify_f2048_geometry.json.
    prior_group_m7 = prior_group["power11"]["map7"]
    prior_group_m11 = prior_group["power11"]["map11"]
    prior_group_mismatches = {
        7: [(c, cp[7][c], prior_group_m7[c]) for c in classes
            if cp[7][c] != prior_group_m7[c]],
        11: [(c, cp[11][c], prior_group_m11[c]) for c in classes
             if cp[11][c] != prior_group_m11[c]],
    }
    check("power_map_d7_d11_matches_prior_full_group_verification",
          all(not v for v in prior_group_mismatches.values()),
          prior_group_mismatches)
    # Composition laws of the reconstructed map itself.
    cp_composition_bad = []
    for a in range(1, 13):
        for b in range(1, 13):
            if a * b <= 12:
                for c in classes:
                    lhs = cp[a * b][c]
                    rhs = cp[a][cp[b][c]]
                    if lhs != rhs:
                        cp_composition_bad.append((a, b, c, lhs, rhs))
    check("reconstructed_power_map_composition_all_ab_le_12",
          not cp_composition_bad)

    # Trace word = 1 + reflection character at the reconstructed power class.
    refl_rows = [
        i for i in range(25) if degrees[i] == 6 and all(
            cv[i][index[c]] == rec[c]["trace"] - 1 for c in classes)
    ]
    refl = refl_rows[0] if len(refl_rows) == 1 else None
    tw_character_mismatches = []
    if refl is None:
        tw_character_mismatches.append(("reflection_row_not_unique", refl_rows))
    else:
        for d in range(1, 13):
            for c in classes:
                tw = zeta["class_results"][c]["trace_word"]
                lhs = tw[(d - 1) % len(tw)]
                rhs = 1 + cv[refl][index[cp[d][c]]]
                if lhs != rhs:
                    tw_character_mismatches.append((d, c, lhs, rhs))
    check("trace_word_equals_1_plus_reflection_at_power_class",
          not tw_character_mismatches, tw_character_mismatches[:5])

    expected_image = {2: 11, 3: 13, 4: 7, 5: 23, 6: 6, 7: 25,
                      8: 6, 9: 12, 10: 10, 11: 25, 12: 4}
    expected_fixed = {2: 6, 3: 12, 4: 6, 5: 23, 6: 2, 7: 25,
                      8: 6, 9: 12, 10: 5, 11: 25, 12: 2}
    claim1_image = image_sizes == expected_image
    claim1_fixed = fixed_classes == expected_fixed
    check("claim1_image_sizes", claim1_image, image_sizes)
    check("claim1_fixed_classes", claim1_fixed, fixed_classes)

    # ------------------------------------------------------------------
    # 2. m1 and n_d decompositions from the character inner product.
    # ------------------------------------------------------------------
    def pi_value(S, c):
        return sum(1 for x in cen["cycle_types"][S][c] if x == 1)

    def fixed_direct(S, c, d):
        return sum(x for x in cen["cycle_types"][S][c] if d % x == 0)

    def decomp(values_by_c):
        out = []
        for i in range(25):
            num = sum(sizes[c] * values_by_c[c] * cv[i][index[c]]
                      for c in classes)
            if num % W != 0:
                raise ArithmeticError(("nonintegral decomposition", i, num))
            out.append(num // W)
        return out

    pi_vals = {S: {c: pi_value(S, c) for c in classes} for S in schemes}
    m1 = {S: decomp(pi_vals[S]) for S in schemes}

    # m1 must be exactly the stored K3069 decomposition (and its row/degree data).
    stored_m1 = {}
    for S in schemes:
        v = [0] * 25
        for item in cen["character_decompositions"][S]:
            v[item["row"]] = item["multiplicity"]
        stored_m1[S] = v
    m1_mismatches = [S for S in schemes if m1[S] != stored_m1[S]]
    m1_rowsum_bad = []
    for S in schemes:
        if sum(m1[S][i] * degrees[i] for i in range(25)) != cen["sizes"][S]:
            m1_rowsum_bad.append(S)
    check("m1_from_first_power_equals_K3069_census_decomposition",
          not m1_mismatches and not m1_rowsum_bad,
          {"mismatches": m1_mismatches, "rowsum_bad": m1_rowsum_bad})
    check("adams_stored_m1_equals_recomputed",
          all(adams["m1_decompositions"][S] == m1[S] for S in schemes))

    # Direct fixed points of g^d from cycles of g (independent of any class map).
    fix_direct = {
        d: {S: {c: fixed_direct(S, c, d) for c in classes} for S in schemes}
        for d in DS
    }
    # Same quantity computed through the reconstructed class power map.
    fix_map = {
        d: {S: {c: pi_value(S, cp[d][c]) for c in classes} for S in schemes}
        for d in DS
    }
    fix_mismatch = []
    for d in DS:
        for S in schemes:
            for c in classes:
                if fix_direct[d][S][c] != fix_map[d][S][c]:
                    fix_mismatch.append((d, S, c))
    check("fixed_point_counts_direct_equal_through_power_map",
          not fix_mismatch, fix_mismatch[:5])

    n = {d: {S: decomp(fix_direct[d][S]) for S in schemes} for d in DS}

    # Three decompositions must agree: direct inner product, m1 @ A_d and stored.
    n_via_A = {}
    for d in DS:
        n_via_A[d] = {}
        for S in schemes:
            n_via_A[d][S] = [sum(m1[S][i] * adams["A_d"][str(d)][i][j]
                                 for i in range(25)) for j in range(25)]

    # ------------------------------------------------------------------
    # 3. A_d independently via character inner products, plus a matrix-inverse
    #    computation from X_d = A_d X (a different algorithm).
    # ------------------------------------------------------------------
    X = [[Fraction(cv[i][index[c]]) for c in classes] for i in range(25)]
    Xinv = inverse_fraction([[cv[i][index[c]] for c in classes] for i in range(25)])
    A = {}
    A_inv_method = {}
    A_mismatch_inner = {}
    A_mismatch_inverse = {}
    A_noninteger = []
    A_rowdeg_bad = []
    for d in DS:
        mat = []
        for i in range(25):
            row = []
            for j in range(25):
                num = sum(
                    sizes[c]
                    * cv[i][index[cp[d][c]]]
                    * cv[j][index[c]]
                    for c in classes
                )
                if num % W != 0:
                    A_noninteger.append((d, i, j, num))
                row.append(num // W)
            mat.append(row)
        A[d] = mat
        A_mismatch_inner[d] = [i for i in range(25)
                               if mat[i] != adams["A_d"][str(d)][i]]
        Xd = [[Fraction(cv[i][index[cp[d][c]]]) for c in classes]
              for i in range(25)]
        Alt = matmul(Xd, Xinv)
        A_inv_method[d] = Alt
        bad = []
        for i in range(25):
            for j in range(25):
                if Alt[i][j] != Fraction(mat[i][j]):
                    bad.append((i, j, str(Alt[i][j]), mat[i][j]))
        A_mismatch_inverse[d] = bad
        for i in range(25):
            if sum(mat[i][j] * degrees[j] for j in range(25)) != degrees[i]:
                A_rowdeg_bad.append((d, i))
    check("A_d_all_integer", not A_noninteger, A_noninteger[:5])
    check("A_d_matches_stored_output", all(not v for v in A_mismatch_inner.values()),
          {str(d): v for d, v in A_mismatch_inner.items() if v})
    check("A_d_matches_X_d_Xinverse_independent_method",
          all(not v for v in A_mismatch_inverse.values()),
          {str(d): v[:3] for d, v in A_mismatch_inverse.items() if v})
    check("A_d_row_degree_weighted_sum_equals_degree",
          not A_rowdeg_bad, A_rowdeg_bad[:5])

    ranks = {d: rank_exact(A[d]) for d in DS}
    ranks_mod = {d: {"1000000007": rank_mod(A[d], 1000000007),
                     "1000000009": rank_mod(A[d], 1000000009)} for d in DS}
    neg_entries_A = {d: sum(x < 0 for row in A[d] for x in row) for d in DS}
    expected_neg_A = {2: 123, 3: 89, 4: 209, 5: 88, 6: 181, 7: 0,
                      8: 215, 9: 136, 10: 162, 11: 0, 12: 162}
    check("claim2_rank_equals_image_size", ranks == image_sizes,
          {"rank": ranks, "image": image_sizes})
    check("rank_modular_agrees_with_exact",
          all(r == ranks[d] for d in DS for r in ranks_mod[d].values()))
    check("claim3_negative_entries_in_A_d", neg_entries_A == expected_neg_A,
          neg_entries_A)

    composition_pairs = [(d, e) for d in DS for e in DS if d * e <= 12]
    comp_bad_d_e = []
    comp_bad_e_d = []
    for d, e in composition_pairs:
        prod_de = matmul(A[d], A[e])
        prod_ed = matmul(A[e], A[d])
        if prod_de != A[d * e]:
            comp_bad_d_e.append((d, e))
        if prod_ed != A[d * e]:
            comp_bad_e_d.append((e, d))
    # Check both known composition conventions explicitly.
    check("claim2_A_d_A_e_equals_A_de_all_pairs",
          not comp_bad_d_e, comp_bad_d_e)
    check("claim2_A_e_A_d_equals_A_de_all_pairs",
          not comp_bad_e_d, comp_bad_e_d)
    check("claim2_number_of_composition_pairs_is_12",
          len(composition_pairs) == 12, len(composition_pairs))

    ident = [[1 if i == j else 0 for j in range(25)] for i in range(25)]
    d7_d11_identity = all(A[d] == ident for d in (7, 11))
    d7_d11_n_equal_m1 = all(n[d][S] == m1[S] for d in (7, 11)
                             for S in schemes)
    d7_d11_neg0 = all(neg_entries_A[d] == 0 for d in (7, 11))
    claim2_identity = d7_d11_identity and d7_d11_neg0 and d7_d11_n_equal_m1
    check("claim2_d7_d11_A_identity", d7_d11_identity)
    check("claim2_d7_d11_neg0", d7_d11_neg0)
    check("claim2_d7_d11_n_equals_m1", d7_d11_n_equal_m1)

    # n_d comparisons and counts
    n_stored_mismatch = {}
    for d in DS:
        bad = []
        for S in schemes:
            if n[d][S] != adams["n_d_decompositions"][str(d)][S]:
                bad.append(S)
            if n[d][S] != n_via_A[d][S]:
                bad.append(S + ":m1A")
        if bad:
            n_stored_mismatch[d] = bad
    check("n_d_matches_stored_output", not n_stored_mismatch)
    check("n_d_direct_equals_m1_times_A_d",
          all(n[d][S] == n_via_A[d][S] for d in DS for S in schemes))

    neg_counts = {
        d: {S: sum(x < 0 for x in n[d][S]) for S in schemes} for d in DS
    }
    neg_totals = {d: sum(neg_counts[d].values()) for d in DS}
    expected_neg_totals = {2: 74, 3: 43, 4: 109, 5: 40, 6: 93, 7: 0,
                           8: 108, 9: 67, 10: 90, 11: 0, 12: 71}
    check("claim3_negative_coefficient_totals_n_d",
          neg_totals == expected_neg_totals, neg_totals)
    check("claim3_negative_counts_n_d_per_scheme_present",
          all(len(neg_counts[d]) == 10 for d in DS))

    # carriers
    carriers = {}
    for d in DS:
        cc = []
        for j in range(25):
            vals = [n[d][S][j] for S in schemes]
            if any(x < 0 for x in vals):
                cc.append({
                    "row": j, "degree": degrees[j],
                    "min": min(vals), "max": max(vals),
                    "n_negative": sum(x < 0 for x in vals),
                    "values": {S: n[d][S][j] for S in schemes},
                })
        carriers[d] = cc
    expected_d5_rows = [12, 13, 19, 20]
    d5_ok = (
        all(neg_counts[5][S] == 4 for S in schemes)
        and [x["row"] for x in carriers[5]] == expected_d5_rows
        and [x["degree"] for x in carriers[5]] == [24, 24, 64, 64]
        and [x["min"] for x in carriers[5]] == [-31, -55, -55, -29]
        and all(x["n_negative"] == 10 for x in carriers[5])
    )
    check("claim4_d5_all_schemes_exactly_4_negatives", 
          all(neg_counts[5][S] == 4 for S in schemes), neg_counts[5])
    check("claim4_d5_carriers_rows_degrees_minima", d5_ok,
          [(x["row"], x["degree"], x["min"], x["n_negative"]) for x in carriers[5]])
    expected_d9_rows = [9, 10, 11, 16, 17, 18, 21]
    expected_d10_rows = [6, 9, 10, 12, 13, 15, 16, 19, 21, 23, 24]
    check("claim4_d9_carriers_rows",
          [x["row"] for x in carriers[9]] == expected_d9_rows,
          [x["row"] for x in carriers[9]])
    check("claim4_d10_carriers_rows",
          [x["row"] for x in carriers[10]] == expected_d10_rows,
          [x["row"] for x in carriers[10]])

    # Compare all negative-carrier metadata to stored output.
    carriers_stored_mismatch = {}
    for d in DS:
        ours = [{k: x[k] for k in ("row", "degree", "min", "max", "n_negative")}
                for x in carriers[d]]
        if ours != adams["negative_carriers"][str(d)]:
            carriers_stored_mismatch[d] = ours
    check("negative_carriers_match_stored_output", not carriers_stored_mismatch)

    # ------------------------------------------------------------------
    # 4. Covariance formula, direct from raw class data and exact Fractions.
    # ------------------------------------------------------------------
    def haar(values):
        return Fraction(sum(sizes[c] * values[c] for c in classes), W)

    mean1 = {S: haar(pi_vals[S]) for S in schemes}
    mean_d = {d: {S: haar(fix_direct[d][S]) for S in schemes} for d in DS}
    var1 = {
        S: haar({c: pi_vals[S][c] ** 2 for c in classes}) - mean1[S] ** 2
        for S in schemes
    }
    var_d = {
        d: {S: haar({c: fix_direct[d][S][c] ** 2 for c in classes})
               - mean_d[d][S] ** 2 for S in schemes}
        for d in DS
    }
    cross = {
        d: {S: {T: haar({c: pi_vals[S][c] * fix_direct[d][T][c]
                            for c in classes})
                for T in schemes}
            for S in schemes}
        for d in DS
    }
    cov = {
        d: {S: {T: cross[d][S][T] - mean1[S] * mean_d[d][T]
                for T in schemes}
            for S in schemes}
        for d in DS
    }
    dot = {
        d: {S: {T: sum(m1[S][j] * n[d][T][j] for j in range(25))
                for T in schemes}
            for S in schemes}
        for d in DS
    }
    dot_non_triv = {
        d: {S: {T: sum(m1[S][j] * n[d][T][j] for j in range(25) if j != 1)
                for T in schemes}
            for S in schemes}
        for d in DS
    }
    corr = {
        d: {S: {T: (float(cov[d][S][T])
                   / math.sqrt(float(var1[S] * var_d[d][T]))
                   if var1[S] > 0 and var_d[d][T] > 0 else None)
                for T in schemes}
            for S in schemes}
        for d in DS
    }

    k3073_mean_mismatch = []
    for d in DS:
        for S in schemes:
            target = Fraction(k3073["per_d"][str(d)]["schemes"][S]["haar_mean_d"])
            if n[d][S][1] != target:
                k3073_mean_mismatch.append((d, S, "n_triv", n[d][S][1], str(target)))
            if mean_d[d][S] != target:
                k3073_mean_mismatch.append((d, S, "direct_mean", str(mean_d[d][S]), str(target)))
    check("claim5_trivial_multiplicity_equals_K3073_haar_mean_all_110",
          len(k3073_mean_mismatch) == 0, k3073_mean_mismatch[:5])

    k3074_cov_mismatch = []
    full_dot_cross_mismatch = []
    dot_simple_mismatch = []
    corr_mismatch = []
    for d in DS:
        for S in schemes:
            for T in schemes:
                key = f"{S}|{T}"
                target = Fraction(k3074["per_d"][str(d)]["haar_covariance"][key])
                if cov[d][S][T] != target:
                    k3074_cov_mismatch.append(
                        (d, S, T, fstr(cov[d][S][T]), str(target)))
                # The full sum over all rows is E[pi_S(C) pi_T(C^d)] = cross,
                # before subtracting the trivial row product.
                if dot[d][S][T] != cross[d][S][T]:
                    full_dot_cross_mismatch.append(
                        (d, S, T, str(dot[d][S][T]), str(cross[d][S][T])))
                if dot_non_triv[d][S][T] != cov[d][S][T]:
                    dot_simple_mismatch.append(
                        (d, S, T, str(dot_non_triv[d][S][T]),
                         str(cov[d][S][T])))
                stored_corr = k3074["per_d"][str(d)]["correlation"][key]
                if stored_corr is None:
                    if corr[d][S][T] is not None:
                        corr_mismatch.append((d, S, T, "stored None", corr[d][S][T]))
                elif abs(stored_corr - corr[d][S][T]) > 1e-12:
                    corr_mismatch.append((d, S, T, stored_corr, corr[d][S][T]))
    n_pairs = sum(len(schemes) ** 2 for _ in DS)
    check("claim5_exactly_1100_covariance_pairs", n_pairs == 1100, n_pairs)
    check("claim5_covariance_direct_equals_K3074_all_1100",
          not k3074_cov_mismatch and n_pairs == 1100, k3074_cov_mismatch[:5])
    check("full_dot_product_equals_raw_cross_all_1100",
          not full_dot_cross_mismatch, full_dot_cross_mismatch[:5])
    check("claim5_cov_equals_nontrivial_dot_all_1100",
          not dot_simple_mismatch, dot_simple_mismatch[:5])
    check("recomputed_correlations_match_K3074_all_1100",
          not corr_mismatch, corr_mismatch[:5])

    neg_cov_counts = {d: sum(cov[d][S][T] < 0 for S in schemes for T in schemes)
                      for d in DS}
    check("K3074_negative_covariance_counts_by_d",
          {str(d): c for d, c in neg_cov_counts.items() if c}
          == k3074["negative_counts_by_d"],
          {str(d): c for d, c in neg_cov_counts.items() if c})

    cov_min = min((cov[d][S][T], d, S, T)
                  for d in DS for S in schemes for T in schemes)
    cov_max = max((cov[d][S][T], d, S, T)
                  for d in DS for S in schemes for T in schemes)
    corr_min = min((corr[d][S][T], d, S, T)
                   for d in DS for S in schemes for T in schemes)
    corr_max = max((corr[d][S][T], d, S, T)
                   for d in DS for S in schemes for T in schemes)

    # Claim 7: d=2 has 74 negative n_d coefficients but all correlations positive.
    d2_corrs = [corr[2][S][T] for S in schemes for T in schemes]
    d2_covs = [cov[2][S][T] for S in schemes for T in schemes]
    claim7 = (neg_totals[2] == 74 and all(x > 0 for x in d2_corrs)
              and len(d2_corrs) == 100)
    check("claim7_d2_74_negative_coeffs_all_100_correlations_positive",
          claim7, {"neg": neg_totals[2], "min_corr": min(d2_corrs),
                   "min_cov": str(min(d2_covs))})

    # ------------------------------------------------------------------
    # 5. Detailed contribution cases (claims 6 and stored top cases).
    # ------------------------------------------------------------------
    specified = [(5, "tri45", "sixers72"), (5, "tri45", "skew216"),
                 (5, "int135", "sixers72")]
    case_details = {}
    for d, S, T in specified:
        terms = interp_terms(m1[S], n[d][T], degrees)
        details = {
            "d": d, "S": S, "T": T,
            "cov": fstr(cov[d][S][T]),
            "terms": terms,
            "nontrivial_sum": str(sum(t["product"] for t in terms
                                       if t["row"] != 1)),
            "all_terms_sum": str(sum(t["product"] for t in terms)),
        }
        case_details[f"{d}:{S}->{T}"] = details
        check(f"claim6_{d}_{S}_{T}_cov", details["cov"] == fstr(cov[d][S][T]))

    c0 = case_details["5:tri45->sixers72"]
    c1 = case_details["5:tri45->skew216"]
    c2 = case_details["5:int135->sixers72"]
    claim6_ok = (
        c0["cov"] == "-9" and c0["terms"] == [
            {"row": 1, "degree": 1, "m1_S": 1, "n_d_T": 11, "product": 11},
            {"row": 11, "degree": 20, "m1_S": 1, "n_d_T": 1, "product": 1},
            {"row": 13, "degree": 24, "m1_S": 1, "n_d_T": -10, "product": -10},
        ] and c0["nontrivial_sum"] == "-9"
        and c1["cov"] == "-26" and [(t["row"], t["product"]) for t in c1["terms"]]
            == [(1, 29), (11, 2), (13, -28)]
        and c2["cov"] == "-7" and [(t["row"], t["product"]) for t in c2["terms"]]
            == [(1, 11), (3, 5), (11, 2), (13, -10), (20, -4)]
    )
    check("claim6_three_cases_terms_and_covariances", claim6_ok,
          {k: v["terms"] for k, v in case_details.items()})

    # Compare our five stored contribution cases against adams output.
    stored_cases = adams["top_case_contributions"]
    expected_case_keys = [
        "5:tri45->sixers72", "5:tri45->skew216", "5:int135->sixers72",
        "9:lines27->skew216", "10:tri45->sixers72",
    ]
    check("top_case_contributions_exact_five_cases_in_order",
          [f"{x['d']}:{x['S']}->{x['T']}" for x in stored_cases]
          == expected_case_keys)
    stored_case_bad = []
    for stored in stored_cases:
        key = f"{stored['d']}:{stored['S']}->{stored['T']}"
        want = interp_terms(m1[stored["S"]], n[stored["d"]][stored["T"]], degrees)
        if (stored["terms"] != want
                or stored["cov"] != fstr(cov[stored["d"]][stored["S"]][stored["T"]])):
            stored_case_bad.append(key)
    check("top_case_contributions_match_recomputed", not stored_case_bad,
          stored_case_bad)

    # "Worst case": most negative CORRELATION is (5, tri45, sixers72).
    # Most negative COVARIANCE is a different cell (tri45 -> dsline432).
    worst_corr = (corr_min[1], corr_min[2], corr_min[3])
    worst_cov = (cov_min[1], cov_min[2], cov_min[3])
    worst_note = {
        "most_negative_correlation": {
            "d": corr_min[1], "S": corr_min[2], "T": corr_min[3],
            "correlation": corr_min[0],
            "covariance": str(cov[corr_min[1]][corr_min[2]][corr_min[3]]),
        },
        "most_negative_covariance": {
            "d": cov_min[1], "S": cov_min[2], "T": cov_min[3],
            "covariance": str(cov_min[0]),
            "correlation": corr[cov_min[1]][cov_min[2]][cov_min[3]],
        },
    }

    # Stored vs recomputed scalar fields.
    scalar_mismatch = {}
    for key, ours in [
        ("image_size", {str(d): v for d, v in image_sizes.items()}),
        ("rank_A", {str(d): v for d, v in ranks.items()}),
        ("fixed_classes", {str(d): v for d, v in fixed_classes.items()}),
        ("negative_entries_A", {str(d): v for d, v in neg_entries_A.items()}),
        ("negative_counts_n_d", {str(d): {S: v for S, v in neg_counts[d].items()}
                                 for d in DS}),
    ]:
        if adams[key] != ours:
            scalar_mismatch[key] = {"stored": adams[key], "ours": ours}
    check("all_stored_scalar_fields_match_recomputed", not scalar_mismatch,
          scalar_mismatch)

    stored_checks = adams["checks"]
    checks_all_true = all(stored_checks.values())
    metadata_ok = (
        adams["d_values"] == DS
        and adams["character_rows"] == {"row0": "sign/det", "row1": "trivial"}
        and adams["title"] == (
            "Adams/power-map operators on W(E6) class functions and "
            "negative base-change correlations"
        )
    )
    check("stored_metadata_fields_correct", metadata_ok)
    independent_checks = {
        "image_sizes": claim1_image,
        "rank_A_equals_image_size": ranks == image_sizes,
        "composition_Ae_Ad_eq_A_de": not comp_bad_e_d and not comp_bad_d_e,
        "cov_dot_formula_all_1100": not dot_simple_mismatch and n_pairs == 1100,
        "trivial_mult_equals_K3073_mean": not k3073_mean_mismatch,
        "d7_d11_A_identity_neg0": d7_d11_identity and d7_d11_neg0,
        "worst_case_contrib_tri_sixers_d5": claim6_ok,
    }
    check("claim7_all_stored_checks_true", checks_all_true, stored_checks)
    check("all_stored_checks_semantically_supported",
          all(independent_checks.values()), independent_checks)

    # ------------------------------------------------------------------
    # Assemble output.
    # ------------------------------------------------------------------
    out = {
        "meta": {
            "title": "Independent verification of adams_power_map.py / K3075",
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "repo": str(REPO),
            "experiment": str(EXP),
            "inputs_sha256": {name: sha256(OUT / name) for name in INPUT_NAMES},
        },
        "input_checks": input_checks,
        "power_map": {
            "cp": {str(d): cp[d] for d in DS},
            "image_size": {str(d): image_sizes[d] for d in DS},
            "fixed_classes": {str(d): fixed_classes[d] for d in DS},
            "old_enumeration_mismatches_d2_d6": {str(d): v for d, v in old_mismatches.items()},
            "old_composition_or_identity_mismatches_d7_d12": {
                str(d): v for d, v in composed_mismatches.items()},
            "prior_full_group_verification_mismatches_d7_d11": {
                str(d): v for d, v in prior_group_mismatches.items()},
            "key_detail": {str(d): key_detail[d] for d in DS},
        },
        "m1": {
            "m1": {S: m1[S] for S in schemes},
            "mismatches_vs_census": m1_mismatches,
        },
        "A_d": {
            "A": {str(d): A[d] for d in DS},
            "rank_exact": {str(d): ranks[d] for d in DS},
            "rank_mod_1000000007": {str(d): ranks_mod[d]["1000000007"] for d in DS},
            "rank_mod_1000000009": {str(d): ranks_mod[d]["1000000009"] for d in DS},
            "negative_entries": {str(d): neg_entries_A[d] for d in DS},
            "composition_pairs": composition_pairs,
            "composition_failures_d_d": comp_bad_d_e,
            "composition_failures_e_d": comp_bad_e_d,
            "d7_d11_identity": d7_d11_identity,
            "d7_d11_n_equals_m1": d7_d11_n_equal_m1,
            "stored_mismatches": {str(d): v for d, v in A_mismatch_inner.items() if v},
        },
        "n_d": {
            "n": {str(d): {S: n[d][S] for S in schemes} for d in DS},
            "negative_counts": {str(d): neg_counts[d] for d in DS},
            "negative_totals": {str(d): neg_totals[d] for d in DS},
            "negative_carriers": {
                str(d): [{k: x[k] for k in ("row", "degree", "min", "max",
                                             "n_negative", "values")}
                         for x in carriers[d]]
                for d in DS
            },
            "stored_mismatches": {str(d): v for d, v in n_stored_mismatch.items()},
            "direct_vs_m1A_mismatches": [
                (d, S) for d in DS for S in schemes
                if n[d][S] != n_via_A[d][S]
            ],
            "fixed_point_formula_mismatches": fix_mismatch,
        },
        "covariance": {
            "pair_count": n_pairs,
            "direct_vs_K3074_mismatches": k3074_cov_mismatch,
            "full_dot_vs_cross_mismatches": full_dot_cross_mismatch,
            "nontrivial_dot_vs_cov_mismatches": dot_simple_mismatch,
            "trivial_vs_K3073_mean_mismatches": k3073_mean_mismatch,
            "correlation_vs_K3074_mismatches_gt_1e-12": corr_mismatch[:20],
            "negative_covariance_counts": {str(d): neg_cov_counts[d] for d in DS},
            "cov_min": {"value": str(cov_min[0]), "d": cov_min[1],
                        "S": cov_min[2], "T": cov_min[3]},
            "cov_max": {"value": str(cov_max[0]), "d": cov_max[1],
                        "S": cov_max[2], "T": cov_max[3]},
            "corr_min": {"value": corr_min[0], "d": corr_min[1],
                         "S": corr_min[2], "T": corr_min[3]},
            "corr_max": {"value": corr_max[0], "d": corr_max[1],
                         "S": corr_max[2], "T": corr_max[3]},
            "worst_case_note": worst_note,
            "d2": {
                "negative_coefficients": neg_totals[2],
                "correlation_min": min(d2_corrs),
                "correlation_max": max(d2_corrs),
                "covariance_min": str(min(d2_covs)),
                "all_100_correlations_positive": all(x > 0 for x in d2_corrs),
            },
        },
        "cases": case_details,
        "worst_case_note": worst_note,
        "stored_checks": stored_checks,
        "independent_check_semantics": independent_checks,
        "failures": failures,
        "verdict": "CONFIRMED" if not failures else "DISCREPANCIES_FOUND",
    }
    with open(ROOT / "adams_verify_results.json", "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("verdict:", out["verdict"])
    print("failures:", failures)
    print("image sizes:", image_sizes)
    print("fixed classes:", fixed_classes)
    print("ranks:", ranks)
    print("neg entries A:", neg_entries_A)
    print("neg totals n:", neg_totals)
    print("d5 carriers:", [(x["row"], x["degree"], x["min"], x["n_negative"])
                           for x in carriers[5]])
    print("d9 carriers rows:", [x["row"] for x in carriers[9]])
    print("d10 carriers rows:", [x["row"] for x in carriers[10]])
    print("pair count:", n_pairs, "negative cov counts:", {
        str(d): c for d, c in neg_cov_counts.items() if c})
    print("worst corr:", corr_min)
    print("worst cov:", cov_min)
    print("d2 corr range:", min(d2_corrs), max(d2_corrs),
          "cov min", min(d2_covs))
    print("stored checks all true:", checks_all_true)
    print("independent checks:", independent_checks)
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
