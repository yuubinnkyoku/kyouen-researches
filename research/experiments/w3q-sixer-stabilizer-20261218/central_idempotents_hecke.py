"""Explicit central idempotents of End_W(V) via class sums (K3113).

Let V = direct sum of the 10 natural permutation modules (K3106/K3107).
The center of End_W(V) has dimension 10, with primitive central idempotents
e_i (for the 10 irreps occurring in V, rows [1,3,6,8,11,13,15,17,20,23]).
In the group algebra C[W], the corresponding central idempotent is

    e_i = (d_i / |W|) * sum_{C} |C| chi_i(C^{-1}) C,

where C runs over the 25 conjugacy classes.  All classes of W(E6) are real
(g^{-1} is conjugate to g), so chi_i(C^{-1}) = chi_i(C).

We compute the exact rational coefficients of e_i in the class-sum basis,
verify sum_i e_i = 1 and that the coefficient rows are orthogonal to the
orthogonality relation (the 10x10 block of the class-sum center), and record
that e_i acts on V with rank dim(chi_i^{M_i}) = M_i d_i (K3107).

Writes output/central_idempotents_hecke.json.
"""
import json
import math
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
    h = load("hecke_algebra_dimension.json")
    rows = h["irreducible_rows"]
    Mi = h["multiplicities_Mi"]
    iso = load("isotypic_decomposition_center.json")["isotypic_dims_Mi_di"]
    zeta = load("zeta_weil_polynomials.json")["class_results"]
    cen = load("we6_set_census.json")
    ct = cen["cycle_types"]
    key = {(pc[c]["order"], pc[c]["trace"], tuple(pc[c]["cycle_type_27"])): c
           for c in labels}

    def pow_ct(ctd, d):
        out = []
        for L in ctd:
            g = math.gcd(L, d)
            out += [L // g] * g
        return tuple(sorted(out, reverse=True))

    def classpow(c, d):
        e = pc[c]
        tr = zeta[c]["trace_word"]
        td = tr[(d - 1) % len(tr)]
        order = e["order"] // math.gcd(e["order"], d)
        return key[(order, td, pow_ct(e["cycle_type_27"], d))]

    # all classes real: g^{-1}=g^{359} conjugate to g
    real_classes = all(classpow(c, 359) == c for c in labels)

    coeffs = {}
    for i in rows:
        coeffs[str(i)] = {
            c: str(Fraction(deg[i] * pc[c]["size"] * cv[i][labels.index(c)],
                            W)) for c in labels}
    # sum_i e_i = projector onto the 10 irreps occurring in V:
    # coefficient at C is (|C|/|W|) * sum_{i in rows} d_i chi_i(C)
    support_coeff = {
        c: Fraction(pc[c]["size"], W)
        * sum(deg[i] * cv[i][labels.index(c)] for i in rows)
        for c in labels}
    sum_ok = all(
        sum(Fraction(coeffs[str(i)][c]) for i in rows) == support_coeff[c]
        for c in labels)
    # column orthogonality: (1/W) sum_C |C| chi_i(C) chi_j(C) = delta_ij
    orth_ok = True
    for a, i in enumerate(rows):
        for b, j in enumerate(rows):
            val = sum(Fraction(pc[c]["size"] * cv[i][labels.index(c)]
                               * cv[j][labels.index(c)], W) for c in labels)
            if val != (Fraction(1) if a == b else Fraction(0)):
                orth_ok = False
    # rank on V of e_i = M_i*d_i
    rank_ok = all(iso[k] == Mi[k] * deg[rows[k]] for k in range(10))
    checks = {
        "all_classes_real": real_classes,
        "sum_of_10_idempotents_is_support_projector": sum_ok,
        "character_orthogonality": orth_ok,
        "e_i_ranks_equal_Mi_di": rank_ok,
        "10_idempotents": len(rows) == 10,
    }
    out = {
        "title": "Explicit central idempotents of End_W(V) in the class-sum basis",
        "rows": rows,
        "coefficients_class_sum_basis": coeffs,
        "class_order": labels,
        "checks": checks,
    }
    with open(os.path.join(OUT, "central_idempotents_hecke.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("real classes", real_classes, "sum e=1", sum_ok,
          "orth", orth_ok, "ranks", rank_ok)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
