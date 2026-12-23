"""The 17-irrep set R is a mod-2 character-table relation (K3102).

K3100/K3101: the subset/multiset scheme characters generate the index-2 lattice

    L = { v in Z^25 : sum_{i in R} v_i == 0 (mod 2) },
    R = {2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24}.

Here we show that R is exactly a mod-2 relation among the irreducible characters:

    sum_{i in R} chi_i(C) == 0 (mod 2)   for all 25 classes C.

Thus the parity condition defining L is not an ad-hoc artifact of subset
schemes: it is a mod-2 linear relation among the irreducible characters of
W(E6).  R has weight 17 (complement weight 8: {0,1,9,18,19,20,22,23}) and lies
in the left mod-2 nullspace of the 25x25 character table (dimension 19, K3091).

Writes output/R_mod2_character_relation.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from incidence_snf import rank_mod  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    ct = load("w_e6_character_table.json")
    cv = ct["character_values"]
    labels = ct["labels"]
    deg = ct["degrees"]
    R = [2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 21, 24]
    s = [sum(cv[i][j] for i in R) % 2 for j in range(25)]
    complement = [i for i in range(25) if i not in R]
    ctr = load("char_table_modular_ranks.json")
    rank2 = rank_mod(cv, 2)

    checks = {
        "sum_R_chi_zero_mod2_all_classes": all(x == 0 for x in s),
        "R_weight_17_complement_8": len(R) == 17 and len(complement) == 8,
        "complement_expected": complement == [0, 1, 9, 18, 19, 20, 22, 23],
        "rank_F2_6_left_nullity_19": (
            rank2 == 6 and ctr["left_nullity"]["2"] == 19),
        "R_degrees": [deg[i] for i in R] == [6, 6, 10, 15, 15, 15, 15, 20,
                                             20, 24, 24, 30, 30, 60, 60, 80, 90],
    }
    out = {
        "title": "The 17-irrep parity set R is a mod-2 character-table relation",
        "R": R,
        "complement": complement,
        "R_degrees": [deg[i] for i in R],
        "sum_R_chi_mod2_per_class": s,
        "left_nullity_mod2": ctr["left_nullity"]["2"],
        "checks": checks,
    }
    with open(os.path.join(OUT, "R_mod2_character_relation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("sum_R chi mod2:", s)
    print("complement", complement, "rank mod2", rank2)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
