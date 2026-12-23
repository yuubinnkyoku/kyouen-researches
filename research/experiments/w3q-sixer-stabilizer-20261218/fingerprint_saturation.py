"""Parity explanation and saturation of the 25x10 fingerprint lattice (K3090).

The fingerprint matrix M (rows=classes C1..C25, cols=10 schemes) has rank 7 and
SNF [1^5,2^2] (K3089).  Here we show the (Z/2)^2 torsion explicitly:

  * mod 2, sixers72 and sixerline432 (and dsline432=sixerline432) columns are 0;
    pairs351 = int135+skew216, flags135 = int135 mod 2; rank_F2(M)=5 with pivot
    columns lines27, ds36, tri45, int135, skew216;
  * all fixed counts of sixers72 and sixerline432 are even, so
        w1 = pi_sixers / 2,   w2 = pi_sixerline / 2
    are integral vectors whose doubles are columns of M; in the 7-column basis
    B=(lines,ds,tri,sixers,int,skew,sixerline) their coordinates are (1/2) on the
    sixers and sixerline basis vectors, so w1,w2 are not in L=column lattice.
    Since SNF gives torsion order 4, [w1],[w2] generate (Z/2)^2;
  * the saturated lattice Sat(L) has the integral basis
        lines, ds, tri, int, skew, sixers/2, sixerline/2
    (SNF all 1); its index over L is 4.

Writes output/fingerprint_saturation.json.
"""
import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from incidence_snf import invariant_factors  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def gf2_rank_and_nullspace(rows, ncols):
    A = [[x % 2 for x in row] for row in rows]
    m = len(A)
    r = 0
    piv = []
    for c in range(ncols):
        p = None
        for i in range(r, m):
            if A[i][c]:
                p = i
                break
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        for i in range(m):
            if i != r and A[i][c]:
                A[i] = [A[i][j] ^ A[r][j] for j in range(ncols)]
        piv.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for ri, pc in enumerate(piv):
            v[pc] = A[ri][f]
        basis.append(v)
    return r, piv, free, basis


def main():
    fp = load("character_fingerprint_matrix.json")
    cen = load("we6_set_census.json")
    schemes = fp["schemes"]
    labels = fp["classes"]
    M = fp["matrix"]
    assert len(M) == 25 and len(M[0]) == 10

    col = [[M[r][j] for r in range(25)] for j in range(10)]

    # parity facts
    all_even_cols = [schemes[j] for j in range(10)
                     if all(x % 2 == 0 for x in col[j])]
    r2, piv2, free2, basis2 = gf2_rank_and_nullspace(M, 10)
    # mod2 expression of each column in pivot basis (pivot columns)
    # For each free column, basis2 gives relations; we instead verify expected
    # relations directly.
    def xor_sum(idxs):
        v = [0] * 25
        for idx in idxs:
            v = [v[r] ^ (col[idx][r] % 2) for r in range(25)]
        return v

    zero2 = [0] * 25
    mod2_checks = {
        "lines27_is_pivot": schemes.index("lines27") in piv2,
        "ds36_is_pivot": schemes.index("ds36") in piv2,
        "tri45_is_pivot": schemes.index("tri45") in piv2,
        "int135_is_pivot": schemes.index("int135") in piv2,
        "skew216_is_pivot": schemes.index("skew216") in piv2,
        "sixers72_zero_mod2": xor_sum([schemes.index("sixers72")]) == zero2,
        "sixerline432_zero_mod2": xor_sum([schemes.index("sixerline432")]) == zero2,
        "dsline432_zero_mod2": xor_sum([schemes.index("dsline432")]) == zero2,
        "pairs_eq_int_plus_skew_mod2": xor_sum(
            [schemes.index("pairs351")]) == xor_sum(
                [schemes.index("int135"), schemes.index("skew216")]),
        "flags_eq_int_mod2": xor_sum([schemes.index("flags135")]) == xor_sum(
            [schemes.index("int135")]),
        "rank_F2_5": r2 == 5,
        "pivot_columns_expected": sorted(piv2) == [0, 1, 2, 4, 5],
    }

    # basis columns B = lines, ds, tri, sixers, int, skew, sixerline
    bcols = [0, 1, 2, 3, 4, 5, 8]
    B = [[M[r][j] for j in bcols] for r in range(25)]
    snf_B = invariant_factors(B)
    assert snf_B == [1] * 5 + [2, 2]

    # saturated basis: lines, ds, tri, int, skew, sixers/2, sixerline/2
    sat_cols = []
    for j in (0, 1, 2, 4, 5):
        sat_cols.append([M[r][j] for r in range(25)])
    w1 = [M[r][3] // 2 for r in range(25)]
    w2 = [M[r][8] // 2 for r in range(25)]
    assert all(M[r][3] % 2 == 0 and M[r][8] % 2 == 0 for r in range(25))
    sat_cols += [w1, w2]
    S = [[sat_cols[j][r] for j in range(7)] for r in range(25)]
    snf_S = invariant_factors(S)

    # w1,w2 coordinates in B: (1/2) on sixers and sixerline basis coords
    # verify B * v = w for v = (0,0,0,1/2,0,0,0) and (0,0,0,0,0,0,1/2)
    coord1 = [Fraction(1, 2) if k == 3 else Fraction(0) for k in range(7)]
    coord2 = [Fraction(1, 2) if k == 6 else Fraction(0) for k in range(7)]
    bw1 = [sum(B[r][k] * coord1[k] for k in range(7)) for r in range(25)]
    bw2 = [sum(B[r][k] * coord2[k] for k in range(7)) for r in range(25)]
    assert bw1 == w1 and bw2 == w2
    w1_not_in_L = any(x.denominator != 1 for x in coord1)
    w2_not_in_L = any(x.denominator != 1 for x in coord2)
    # verify original columns are integer combos of saturated basis:
    # basis columns: lines,ds,tri = S cols 0,1,2; int,skew = S cols 3,4;
    # sixers=2*S col5; sixerline=2*S col6; pairs=int+skew;
    # flags=int; dsline=sixerline.
    def eqvec(a, b):
        return a == b

    comb_ok = (
        eqvec(col[0], sat_cols[0]) and eqvec(col[1], sat_cols[1])
        and eqvec(col[2], sat_cols[2]) and eqvec(col[4], sat_cols[3])
        and eqvec(col[5], sat_cols[4])
        and eqvec(col[3], [2 * x for x in w1])
        and eqvec(col[8], [2 * x for x in w2])
        and eqvec(col[6], [col[4][r] + col[5][r] for r in range(25)])
        and eqvec(col[7], col[4])
        and eqvec(col[9], col[8]))

    checks = {
        **mod2_checks,
        "all_even_columns": all_even_cols == ["sixers72", "sixerline432",
                                              "dsline432"],
        "w1_w2_integral": True,
        "w1_not_in_L": w1_not_in_L,
        "w2_not_in_L": w2_not_in_L,
        "w1_w2_independent_torsion": w1_not_in_L and w2_not_in_L
            and bcols[3] == 3 and bcols[6] == 8,
        "snf_B_1_5_2_2": snf_B == [1] * 5 + [2, 2],
        "snf_saturated_basis_all_1": snf_S == [1] * 7,
        "index_L_in_sat_4": (
            __import__("math").prod(snf_B) == 4),
        "columns_integer_combos_of_saturated_basis": comb_ok,
    }

    out = {
        "title": "Parity explanation and saturation of the 25x10 fingerprint lattice",
        "all_even_columns": all_even_cols,
        "rank_F2": r2,
        "pivot_columns": [schemes[j] for j in piv2],
        "mod2_nullspace_basis": basis2,
        "w1_sixers_half": w1,
        "w2_sixerline_half": w2,
        "w1_coord_in_B": [str(Fraction(1, 2) if k == 3 else 0) for k in range(7)],
        "w2_coord_in_B": [str(Fraction(1, 2) if k == 6 else 0) for k in range(7)],
        "snf_B": snf_B,
        "snf_saturated_basis": snf_S,
        "saturated_basis_columns": ["lines27", "ds36", "tri45", "int135",
                                     "skew216", "sixers72/2", "sixerline432/2"],
        "checks": checks,
    }
    with open(os.path.join(OUT, "fingerprint_saturation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("rank_F2", r2, "pivots", [schemes[j] for j in piv2])
    print("all even columns", all_even_cols)
    print("snf_B", snf_B, "snf_S", snf_S)
    print("w1 in B coords", out["w1_coord_in_B"])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
