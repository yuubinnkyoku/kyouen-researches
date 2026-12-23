"""Class multiplication coefficients from the reconstructed W(E6) table (K3038).

For conjugacy classes C_i, C_j, C_k (sizes |C|, character table chi) define
    N_{ij}^k = |C_i| |C_j| / |W| * sum_rho chi_rho(C_i) chi_rho(C_j) chi_rho(C_k) / chi_rho(1)
(real characters, FS=1).  Then N_{ij}^k is the number of pairs (x,y) in C_i x C_j
with xy = z for a fixed z in C_k, and
    sum_k |C_k| N_{ij}^k = |C_i| |C_j|.

We compute all 25^3 = 15625 coefficients and verify:
  - all are nonnegative integers;
  - sum_k |C_k| N_{ij}^k = |C_i||C_j| for all i,j;
  - N_{ij}^k = N_{ji}^k (symmetric);
  - N_{ii}^{1} = |C_i| for every class (fixed z = identity: y = x^{-1});
  - N_{C16,C16}^{1} = 36 = |C16| (reflection pairs with product 1).

Writes output/class_multiplication_coefficients.json (full flat 25^3 table).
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
    ch = ct["character_values"]
    deg = ct["degrees"]
    labels = [r["short_label"] for r in pc]
    size = [r["size"] for r in pc]
    idx = {l: i for i, l in enumerate(labels)}

    def N(i, j, k):
        s = Fraction(0)
        for r in range(25):
            s += Fraction(ch[r][i] * ch[r][j] * ch[r][k], deg[r])
        return Fraction(size[i] * size[j], W) * s

    flat = []
    bad_frac = 0
    neg = 0
    for i in range(25):
        for j in range(25):
            for k in range(25):
                v = N(i, j, k)
                if v.denominator != 1:
                    bad_frac += 1
                if v < 0:
                    neg += 1
                flat.append(int(v))
    sumrule = all(sum(size[k] * flat[(i * 25 + j) * 25 + k] for k in range(25))
                  == size[i] * size[j] for i in range(25) for j in range(25))
    sym = all(flat[(i * 25 + j) * 25 + k] == flat[(j * 25 + i) * 25 + k]
              for i in range(25) for j in range(25) for k in range(25))
    ident = (idx["C1"], idx["C1"])
    inv_ok = all(flat[(i * 25 + i) * 25 + ident[1]] == size[i] for i in range(25))
    refl = flat[(idx["C16"] * 25 + idx["C16"]) * 25 + ident[1]]

    checks = {
        "all_15625_nonnegative_integers": bad_frac == 0 and neg == 0,
        "sum_rule": sumrule,
        "symmetric_in_i_j": sym,
        "N_ii_identity_equals_class_size": inv_ok,
        "N_C16_C16_identity_36": refl == 36,
    }
    out = {
        "labels": labels,
        "n": 25,
        "N_flat_ijk": flat,
        "checks": checks,
        "selected": {
            "N_C16_C16_C1": refl,
            "N_C16_C16_C1_size": size[idx["C16"]],
        },
    }
    with open(os.path.join(OUT, "class_multiplication_coefficients.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("frac", bad_frac, "neg", neg, "sumrule", sumrule, "sym", sym,
          "inv", inv_ok, "refl", refl)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
