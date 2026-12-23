"""The 25x10 fixed-point fingerprint matrix of the 10 natural W(E6)-sets (K3089).

Rows = 25 conjugacy classes (C1..C25), columns = 10 natural W(E6)-sets,
entry = pi_S(C) = #fixed points of a class C element on S.

We compute:
  * rank over Q and Smith normal form of the 25x10 integer matrix;
  * exact integer relations among the 10 columns (nullspace over Q);
  * SNF of a 7-column basis submatrix and of the 10x10 irreducible-multiplicity
    matrix (from K3069 character_decompositions);
  * ranks modulo primes 2,3,5,7,11,13.

Result: the 10 permutation characters span a rank-7 lattice; SNF is 1^5,2^2,0^3
(torsion (Z/2)^2), and the 3 independent relations are exactly
  pairs351 = int135 + skew216,  flags135 = int135,  dsline432 = sixerline432.
A 7-column basis (lines, ds, tri, sixers, int, skew, sixerline) has the same
SNF 1^5,2^2; the multiplicity matrix has rank 7 and SNF all 1.

Writes output/character_fingerprint_matrix.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from incidence_snf import invariant_factors, rank_mod  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def rank_rational(rows):
    # rank over Q via exact Fraction elimination
    from fractions import Fraction
    A = [[Fraction(x) for x in row] for row in rows]
    m, n = len(A), len(A[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c]:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(n)]
        r += 1
    return r


def main():
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    labels = sorted(ct["lines27"], key=lambda c: int(c[1:]))
    M = [[sum(1 for x in ct[S][c] if x == 1) for S in schemes]
         for c in labels]
    assert len(M) == 25 and len(M[0]) == 10

    inv = invariant_factors(M)
    rank = len(inv)
    # relations: columns pairs(6)=int(4)+skew(5); flags(7)=int(4); dsline(9)=sixerline(8)
    rels = []
    for terms in ((("pairs351", 1), ("int135", -1), ("skew216", -1)),
                  (("flags135", 1), ("int135", -1)),
                  (("dsline432", 1), ("sixerline432", -1))):
        v = [0] * 10
        for s, c in terms:
            v[schemes.index(s)] += c
        rels.append(v)
    rel_ok = all(
        sum(M[r][j] * v[j] for j in range(10)) == 0
        for r in range(25) for v in rels)
    rel_rank = rank_rational(rels)
    # basis columns: lines, ds, tri, sixers, int, skew, sixerline
    bcols = [0, 1, 2, 3, 4, 5, 8]
    B = [[row[j] for j in bcols] for row in M]
    inv_B = invariant_factors(B)

    # multiplicity matrix (union of irreducibles in the 10 decompositions)
    rows = sorted({it["row"] for S in schemes
                   for it in cen["character_decompositions"][S]})
    mult = [[next((it["multiplicity"] for it in
                   cen["character_decompositions"][S] if it["row"] == r), 0)
             for S in schemes] for r in rows]
    inv_mult = invariant_factors(mult)
    rank_mult = rank_rational(mult)

    primes = [2, 3, 5, 7, 11, 13]
    ranks_mod = {p: rank_mod(M, p) for p in primes}

    checks = {
        "rank_7": rank == 7,
        "snf_1_5_2_2": inv == [1] * 5 + [2, 2],
        "three_relations_hold": rel_ok,
        "relation_space_dim_3": rel_rank == 3 and 10 - rank == 3,
        "basis_submatrix_snf_same": inv_B == [1] * 5 + [2, 2],
        "multiplicity_matrix_rank_7_snf_all_1": (
            rank_mult == 7 and inv_mult == [1] * 7),
        "union_irreps_10": rows == [1, 3, 6, 8, 11, 13, 15, 17, 20, 23],
        "rank_mod_p_matches_snf": (
            ranks_mod == {2: 5, 3: 7, 5: 7, 7: 7, 11: 7, 13: 7}
            and rank - ranks_mod[2] == sum(1 for d in inv if d % 2 == 0)),
    }
    out = {
        "title": "25x10 fixed-point fingerprint matrix of the 10 natural W(E6)-sets",
        "schemes": schemes,
        "classes": labels,
        "matrix": M,
        "rank_Q": rank,
        "snf_nonzero": inv,
        "torsion": "(Z/2)^2",
        "relations": rels,
        "relation_space_dim": rel_rank,
        "basis_columns": [schemes[j] for j in bcols],
        "basis_snf": inv_B,
        "multiplicity_rows": rows,
        "multiplicity_matrix": mult,
        "multiplicity_snf": inv_mult,
        "ranks_mod_p": {str(p): ranks_mod[p] for p in primes},
        "checks": checks,
    }
    with open(os.path.join(OUT, "character_fingerprint_matrix.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("rank", rank, "SNF", inv, "torsion (Z/2)^2")
    print("relations: pairs=int+skew, flags=int, dsline=sixerline; rank", rel_rank)
    print("basis SNF", inv_B, "mult rank", rank_mult, "mult SNF", inv_mult)
    print("ranks mod p", ranks_mod)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
