"""Discriminant 37 of the permutation-character lattice of the 10 natural sets (K3096).

The 10 permutation characters pi_S (S = 10 natural W(E6)-sets) are vectors in
the character lattice Z^{25}; in the irreducible-character basis they are the
columns of the 25x10 multiplicity matrix (equivalently the 10x10 matrix m of
multiplicities on the 10 irreducibles that occur).  With the character inner
product <pi_S,pi_T> = sum_i m_{i,S} m_{i,T}, their Gram matrix H = m^T m
(10x10, rank 7) has Smith normal form

    SNF(H) = [1^6, 37],

so the lattice they span in the rank-7 real space has discriminant 37 and
discriminant group Z/37.  37 does not divide |W(E6)| = 51840 = 2^7 3^4 5.

We record:
  * H = weighted Gram from pi (class sizes / |W|) = m^T m;
  * SNF(H) = [1^6,37], rank7, trace 124;
  * a 7-column basis (lines,ds,tri,sixers,int,skew,sixerline) has Gram det 37;
  * among the C(10,7)=120 7-column subsets, exactly 10 are bases (Gram det 37)
    and 110 are dependent;
  * all 370 nonzero 7x7 minors of m are +-1, sum of squares = 370 = 10*37
    (Cauchy-Binet / pseudo-determinant of H).

Writes output/permutation_character_gram.json.
"""
import itertools
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from incidence_snf import invariant_factors  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def det_int(A):
    a = [row[:] for row in A]
    n = len(a)
    sign = 1
    prev = 1
    for k in range(n - 1):
        piv = next((i for i in range(k, n) if a[i][k]), None)
        if piv is None:
            return 0
        if piv != k:
            a[k], a[piv] = a[piv], a[k]
            sign = -sign
        pv = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pv - a[i][k] * a[k][j]) // prev
            a[i][k] = 0
        prev = pv
    return sign * a[n - 1][n - 1]


def main():
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    labels = sorted(ct["lines27"], key=lambda c: int(c[1:]))
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    W = 51840

    rows = sorted({it["row"] for S in schemes
                   for it in cen["character_decompositions"][S]})
    m = [[next((it["multiplicity"] for it in
                cen["character_decompositions"][S] if it["row"] == r), 0)
          for S in schemes] for r in rows]
    H = [[sum(m[i][a] * m[i][b] for i in range(len(rows)))
          for b in range(10)] for a in range(10)]

    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    # weighted Gram from pi equals H
    Hpi = [[sum(pc[c]["size"] * pi(schemes[a], c) * pi(schemes[b], c)
                for c in labels) // W for b in range(10)] for a in range(10)]

    inv = invariant_factors(H)
    rank = len(inv)
    trace = sum(H[i][i] for i in range(10))

    # all 7x7 minors of m
    minors = []
    for ri in itertools.combinations(range(10), 7):
        for ci in itertools.combinations(range(10), 7):
            d = det_int([[m[i][j] for j in ci] for i in ri])
            if d:
                minors.append(d)
    minor_counter = dict(Counter(minors))
    sum_sq = sum(d * d for d in minors)

    # Gram determinants of all 7-column subsets
    gram7 = {}
    for I in itertools.combinations(range(10), 7):
        G = [[H[i][j] for j in I] for i in I]
        gram7[I] = det_int(G)
    bases = [list(I) for I, v in gram7.items() if v != 0]
    basis_I = (0, 1, 2, 3, 4, 5, 8)
    basis_det = gram7[basis_I]

    # principal 7x7 minors sum (= sum of squares of all 7x7 minors of m)
    principal = 0
    for I in itertools.combinations(range(10), 7):
        principal += det_int([[H[i][j] for j in I] for i in I])

    checks = {
        "weighted_gram_equals_mTm": H == Hpi,
        "snf_1_6_37": inv == [1] * 6 + [37],
        "rank_7_trace_124": rank == 7 and trace == 124,
        "basis_gram_det_37": basis_det == 37,
        "10_bases_110_dependent": (
            len(bases) == 10 and sum(1 for v in gram7.values() if v == 0) == 110),
        "all_minors_pm1_370": (
            set(minor_counter) == {-1, 1}
            and minor_counter[-1] == 172 and minor_counter[1] == 198),
        "sum_squares_370_10x37": sum_sq == 370,
        "principal_minor_sum_370": principal == 370,
        "37_does_not_divide_W": 51840 % 37 != 0,
    }
    out = {
        "title": "Discriminant 37 of the permutation-character lattice of the 10 natural sets",
        "schemes": schemes,
        "irreducible_rows": rows,
        "multiplicity_matrix": m,
        "gram_H": H,
        "trace": trace,
        "rank": rank,
        "snf": inv,
        "basis_columns": [schemes[i] for i in basis_I],
        "basis_gram_det": basis_det,
        "num_7col_subsets": 120,
        "num_bases": len(bases),
        "base_column_index_sets": bases,
        "minor_counter": {str(k): v for k, v in minor_counter.items()},
        "sum_squares_minors": sum_sq,
        "principal_minor_sum": principal,
        "checks": checks,
    }
    with open(os.path.join(OUT, "permutation_character_gram.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("SNF", inv, "rank", rank, "trace", trace)
    print("basis det", basis_det, "num bases", len(bases),
          "minor counter", minor_counter, "sum sq", sum_sq, "principal", principal)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
