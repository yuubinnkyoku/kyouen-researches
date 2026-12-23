"""Kernel/image decomposition of the center map Z(C[W]) -> End_W(V) (K3116).

Z(C[W]) has dimension 25 (class sums / 25 primitive central idempotents e_i).
Its image in End_W(V) (V = direct sum of the 10 natural permutation modules)
has dimension 10 (the irreps occurring in V); the kernel has dimension 15 and
is spanned by the idempotents e_j for the 15 irreps NOT occurring in V.

We record:
  * V rows [1,3,6,8,11,13,15,17,20,23]; absent rows
    [0,2,4,5,7,9,10,12,14,16,18,19,21,22,24] (degrees
    [1,6,10,15,15,20,20,24,30,60,60,64,80,81,90]);
  * kernel projector e_ker = 1 - e_support = sum_{j absent} e_j with exact
    rational class-sum coefficients; check sum of absent e_j coefficients;
  * dim center 25 = image 10 + kernel 15; ranks of e_i on V:
    M_i d_i for present rows and 0 for absent rows (sum 1881 = dim V).

Writes output/center_kernel.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    W = 51840
    ctbl = load("w_e6_character_table.json")
    cv = ctbl["character_values"]
    deg = ctbl["degrees"]
    rows = load("hecke_algebra_dimension.json")["irreducible_rows"]
    present = set(rows)
    absent = [i for i in range(25) if i not in present]

    # kernel projector = 1 - support projector = sum_{j absent} e_j
    ker_coeffs = {}
    for c in labels:
        # sum_{j absent} d_j chi_j(C) * |C|/W
        val = sum(deg[j] * cv[j][labels.index(c)] for j in absent) \
            * Fraction(pc[c]["size"], W)
        ker_coeffs[c] = str(val)
    # check against 1 - support projector
    support_coeff = {
        c: Fraction(pc[c]["size"], W)
        * sum(deg[i] * cv[i][labels.index(c)] for i in rows)
        for c in labels}
    support_ok = all(
        Fraction(ker_coeffs[c]) == (Fraction(1) if c == "C1" else Fraction(0))
        - support_coeff[c] for c in labels)

    # center dimension, image, kernel
    h = load("hecke_algebra_dimension.json")
    iso = load("isotypic_decomposition_center.json")["isotypic_dims_Mi_di"]
    ranks = [0] * 25
    for k, r in enumerate(rows):
        ranks[r] = iso[k]
    checks = {
        "center_dim25_image10_kernel15": (
            len(rows) == 10 and len(absent) == 15),
        "absent_rows_expected": absent == [0, 2, 4, 5, 7, 9, 10, 12, 14,
                                           16, 18, 19, 21, 22, 24],
        "absent_degrees_expected": [deg[j] for j in absent] == [
            1, 6, 10, 15, 15, 20, 20, 24, 30, 60, 60, 64, 80, 81, 90],
        "kernel_projector_1_minus_support": support_ok,
        "ranks_present_nonzero_absent_zero": (
            all(ranks[r] > 0 for r in rows)
            and all(ranks[j] == 0 for j in absent)
            and sum(ranks) == 1881),
    }
    out = {
        "title": "Kernel/image decomposition of the center map Z(C[W]) -> End_W(V)",
        "center_dimension": 25,
        "image_dimension": 10,
        "kernel_dimension": 15,
        "present_rows": rows,
        "absent_rows": absent,
        "absent_degrees": [deg[j] for j in absent],
        "kernel_projector_coefficients": ker_coeffs,
        "ranks_on_V": ranks,
        "checks": checks,
    }
    with open(os.path.join(OUT, "center_kernel.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("absent", absent, "degrees", out["absent_degrees"])
    print("support_ok", support_ok, "ranks sum", sum(ranks))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
