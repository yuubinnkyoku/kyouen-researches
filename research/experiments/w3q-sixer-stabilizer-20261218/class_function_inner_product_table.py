"""Inner-product table of the known W(E6) class functions (K3028).

The class functions known from the data / previous verifications:

    1      trivial character
    t      trace (t = 1 + chi_6)
    chi6   t - 1 (reflection character, K3022)
    pi     number of fixed lines (1-cycles in cycle_type_27)  [K3025]
    chi20  pi - t (irreducible character of degree 20)         [K3025]
    f      sixers_fixed (degree-72 permutation character)      [K3026]
    chi2, chi3, chi4 : chi6(g^k) for k=2,3,4 (t_prefix)         [K3023]

This script computes the full 9x9 Gram matrix (1/|W|) sum_C |C| g(C) h(C).

Writes output/class_function_inner_product_table.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840

NAMES = ["1", "t", "chi6", "pi", "chi20", "f", "chi2", "chi3", "chi4"]


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = fs["per_class"]

    def mk(name):
        if name == "1":
            return lambda r: 1
        if name == "t":
            return lambda r: r["trace"]
        if name == "chi6":
            return lambda r: r["trace"] - 1
        if name == "pi":
            return lambda r: r["cycle_type_27"].count(1)
        if name == "chi20":
            return lambda r: r["cycle_type_27"].count(1) - r["trace"]
        if name == "f":
            return lambda r: r["sixers_fixed"]
        k = int(name[-1])
        return lambda r, k=k: r["t_prefix"][k - 1] - 1

    F = {n: mk(n) for n in NAMES}

    def ip(g, h):
        return Fraction(sum(r["size"] * g(r) * h(r) for r in pc), W)

    mat = [[ip(F[a], F[b]) for b in NAMES] for a in NAMES]
    expected_sub = {
        ("chi6", "chi6"): 1, ("chi20", "chi20"): 1, ("f", "f"): 5,
        ("pi", "pi"): 3, ("1", "1"): 1, ("t", "t"): 2,
        ("chi6", "chi20"): 0, ("pi", "chi20"): 1, ("f", "chi20"): 1,
        ("chi20", "chi2"): 1, ("chi20", "chi3"): 1, ("chi20", "chi4"): 1,
        ("f", "chi2"): 2, ("f", "chi3"): 2, ("f", "chi4"): 3,
    }
    checks = {
        "all_integer": all(x.denominator == 1 for row in mat for x in row),
        "symmetric": all(mat[i][j] == mat[j][i] for i in range(len(NAMES))
                         for j in range(len(NAMES))),
        "spot_values": all(mat[NAMES.index(a)][NAMES.index(b)] == v
                           for (a, b), v in expected_sub.items()),
    }
    out = {
        "names": NAMES,
        "gram": [[int(x) for x in row] for row in mat],
        "checks": checks,
    }
    with open(os.path.join(OUT, "class_function_inner_product_table.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("names", NAMES)
    for n, row in zip(NAMES, out["gram"]):
        print("%-5s" % n, row)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
