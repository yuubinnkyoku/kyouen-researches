"""Verification of the reconstructed W(E6) character table (K3037).

Checks on the 25x25 table from K3036 (character_values, degrees):
  - all values integers;
  - row orthonormality: <chi_i,chi_j> = delta_ij;
  - column orthogonality: sum_i chi_i(C)^2 = |W|/|C|;
  - Frobenius-Schur indicators: nu_i = (1/|W|) sum_C |C| chi_i(C^2) = 1 for all 25
    (all characters real; C^2 from the square class map);
  - sign-twist permutation: chi -> chi x sign is an involution on the 25 characters
    preserving degrees; fixed points (self-twist characters) and pairs listed.
    Fixed points are the 5 characters of degrees 10, 20, 60, 80, 90.

Writes output/character_table_verification.json.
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
    ct = json.load(open(os.path.join(OUT, "w_e6_character_table.json"), encoding="utf-8"))
    chars = ct["character_values"]
    degs = ct["degrees"]
    labels = ct["labels"]
    idx = {l: i for i, l in enumerate(labels)}
    size = [r["size"] for r in pc]
    pm = json.load(open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8"))["power"]
    sign = json.load(open(os.path.join(OUT, "sign_character_and_twists.json"),
                          encoding="utf-8"))["sign"]
    sign_v = [sign[l] for l in labels]

    def ip(a, b):
        return Fraction(sum(size[j] * a[j] * b[j] for j in range(25)), W)

    row_ok = all(ip(chars[i], chars[k]) == (1 if i == k else 0)
                 for i in range(25) for k in range(25))
    col_ok = all(sum(chars[i][j] ** 2 for i in range(25)) == W // size[j]
                 for j in range(25))
    ints_ok = all(isinstance(x, int) for row in chars for x in row)

    fs_ind = [Fraction(sum(size[j] * chars[i][idx[pm["2"][labels[j]]]]
                          for j in range(25)), W) for i in range(25)]
    fs_ok = all(x == 1 for x in fs_ind)

    pair = []
    fixed = []
    for i in range(25):
        tv = [chars[i][j] * sign_v[j] for j in range(25)]
        k = [kk for kk in range(25) if chars[kk] == tv]
        pair.append(k)
        if k == [i]:
            fixed.append(i)
    involution_ok = all(len(k) == 1 for k in pair) and all(pair[pair[i][0]] == [i]
                                                            for i in range(25))
    deg_preserved = all(degs[pair[i][0]] == degs[i] for i in range(25))

    checks = {
        "all_integer": ints_ok,
        "row_orthonormal": row_ok,
        "column_orthogonality": col_ok,
        "fs_indicators_all_1": fs_ok,
        "sign_twist_is_involution_on_25": involution_ok,
        "sign_twist_degree_preserving": deg_preserved,
        "five_fixed_points": sorted(degs[i] for i in fixed) == [10, 20, 60, 80, 90],
        "ten_pairs": len(fixed) == 5,
    }
    out = {
        "row_orthonormal": row_ok,
        "column_orthogonality": col_ok,
        "fs_indicators": [str(x) for x in fs_ind],
        "sign_twist_pairs": pair,
        "sign_twist_fixed_indices": fixed,
        "sign_twist_fixed_degrees": sorted(degs[i] for i in fixed),
        "checks": checks,
    }
    with open(os.path.join(OUT, "character_table_verification.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("row orth", row_ok, "col orth", col_ok, "fs all1", fs_ok)
    print("fixed", fixed, [degs[i] for i in fixed])
    print("pair", pair)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
