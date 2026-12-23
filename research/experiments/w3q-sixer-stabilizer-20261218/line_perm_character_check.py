"""27-line permutation character decomposition: pi = 1 + chi_6 + chi_20 (K3025).

W(E6) acts on the 27 lines of a cubic surface.  For a class C let
    pi(C) = number of 1-cycles in cycle_type_27 = number of fixed lines.
We already know chi_6 := t - 1 is the 6-dimensional reflection character (K3022).
Define chi_20 := pi - t = pi - 1 - chi_6.

This script verifies:
  - <pi, 1> = 1 (one orbit on 27 lines), <pi, pi> = 3,
  - <pi, chi_6> = 1, <pi, chi_20> = 1, <chi_6, chi_20> = 0,
  - <chi_20, chi_20> = 1 and chi_20(C1) = 20 -> chi_20 is an irreducible
    character of degree 20.
Hence the 27-line permutation character is pi = 1 + chi_6 + chi_20
(1 + 6 + 20 = 27 at the identity), multiplicity-free.

Writes output/line_perm_character_check.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = fs["per_class"]

    def pi(r):
        return r["cycle_type_27"].count(1)

    def chi6(r):
        return r["trace"] - 1

    def chi20(r):
        return pi(r) - r["trace"]

    def ip(f, g):
        return Fraction(sum(r["size"] * f(r) * g(r) for r in pc), W)

    one = lambda r: 1
    vals20 = sorted(set(chi20(r) for r in pc))
    checks = {
        "pi_degree_27": pi(pc[0]) == 27,
        "chi6_degree_6": chi6(pc[0]) == 6,
        "chi20_degree_20": chi20(pc[0]) == 20,
        "sum_degrees_27": chi6(pc[0]) + chi20(pc[0]) + 1 == 27,
        "pi_trivial_1": ip(pi, one) == 1,
        "pi_norm_3": ip(pi, pi) == 3,
        "pi_chi6_1": ip(pi, chi6) == 1,
        "pi_chi20_1": ip(pi, chi20) == 1,
        "chi6_chi20_0": ip(chi6, chi20) == 0,
        "chi20_norm_1_irreducible": ip(chi20, chi20) == 1,
        "chi20_values_integer": all(isinstance(v, int) for v in vals20),
    }
    out = {
        "pi": "number of 1-cycles in cycle_type_27 (fixed lines)",
        "chi6": "t - 1 (reflection character, K3022)",
        "chi20": "pi - t = pi - 1 - chi6",
        "inner_products": {
            "pi_1": str(ip(pi, one)), "pi_pi": str(ip(pi, pi)),
            "pi_chi6": str(ip(pi, chi6)), "pi_chi20": str(ip(pi, chi20)),
            "chi6_chi20": str(ip(chi6, chi20)),
            "chi20_chi20": str(ip(chi20, chi20)),
        },
        "chi20_values": [chi20(r) for r in pc],
        "chi20_value_set": vals20,
        "checks": checks,
    }
    with open(os.path.join(OUT, "line_perm_character_check.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("inner products:", out["inner_products"])
    print("chi20 degree:", chi20(pc[0]), "value set:", vals20)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
