"""Inner-product Gram matrix of chi_k(g) = chi_refl(g^k), k=1..4 (K3024).

Using t_prefix (K3023) and the reflection character chi = t - 1 (K3022), the
four class functions chi_k(g) = chi(g^k) have the Gram matrix

    <chi_i, chi_j> = (1/|W|) sum_C |C| chi_i(C) chi_j(C)

and inner products with the trivial character:

    [[1, 0, 0, 1],
     [0, 3, 1, 2],
     [0, 1, 4, 0],
     [1, 2, 0, 8]]

    <chi_1,1>=0, <chi_2,1>=1, <chi_3,1>=0, <chi_4,1>=1.

In particular <chi_2, 1> = 1 is the Frobenius-Schur indicator of chi (K3023),
and <chi_1, chi_4> = 1 is a nontrivial fourth-power correlation.

Writes output/trace_power_gram.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
EXPECTED = [[1, 0, 0, 1], [0, 3, 1, 2], [0, 1, 4, 0], [1, 2, 0, 8]]
EXPECTED_TRIV = [0, 1, 0, 1]


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = fs["per_class"]

    def chi(r, k):
        return r["t_prefix"][k - 1] - 1

    gram = [[Fraction(sum(r["size"] * chi(r, i) * chi(r, j) for r in pc), W)
             for j in (1, 2, 3, 4)] for i in (1, 2, 3, 4)]
    triv = [Fraction(sum(r["size"] * chi(r, i) for r in pc), W) for i in (1, 2, 3, 4)]
    gram_i = [[int(x) for x in row] for row in gram]
    triv_i = [int(x) for x in triv]
    checks = {
        "gram_equals_expected_integer_matrix": gram_i == EXPECTED,
        "triv_inner_products_0_1_0_1": triv_i == EXPECTED_TRIV,
        "all_integer": all(x.denominator == 1 for row in gram for x in row),
    }
    out = {
        "gram_chi_1_to_4": gram_i,
        "inner_chi_i_trivial": triv_i,
        "expected": EXPECTED,
        "checks": checks,
    }
    with open(os.path.join(OUT, "trace_power_gram.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("gram:", gram_i)
    print("triv:", triv_i)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
