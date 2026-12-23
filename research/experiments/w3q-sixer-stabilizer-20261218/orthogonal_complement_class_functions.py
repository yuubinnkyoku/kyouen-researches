"""Dual interpretation of the orthogonal complement v1,v2 as class functions (K3118).

K3105 gave the orthogonal complement W=L_ord^perp of the ordered-tuple
character lattice (dim2, basis v1,v2 in irrep coordinates).  Under the Fourier
transform v -> f_v(C)=sum_i v_i chi_i(C), we find:

  v1  ->  -9 * delta_{C14}
  v2  ->  -36 * delta_{C12} + 6 * delta_{C13} - 9 * delta_{C14}.

Hence W corresponds to class functions supported on the three classes
C12, C13, C14:

  * C14 (order 9) has pi_S(C14)=0 for all 10 schemes, so all ordered-tuple
    characters pi^k and (pi)_k vanish on C14;
  * C12 (order 6, size 720) and C13 (order 12, size 4320) have identical
    fixed-count rows (tri45=1, others 0); ordered-tuple characters take the
    same value on them (1 for pi^k and for (pi)_1; 0 for (pi)_k, k>=2);
  * the C12/C13 part -36 delta_C12 + 6 delta_C13 is proportional to
    -|C13| delta_C12 + |C12| delta_C13 (720*36 = 4320*6 = 25920), so it is
    orthogonal to any class function constant on C12,C13.

Writes output/orthogonal_complement_class_functions.json.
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
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    oc = load("ordered_tuple_orthogonal_complement.json")
    v1 = oc["v1"]
    v2 = oc["v2"]

    def f_from_v(v):
        return [sum(v[i] * cv[i][j] for i in range(25)) for j in range(25)]

    f1 = f_from_v(v1)
    f2 = f_from_v(v2)
    ci = {c: labels.index(c) for c in ("C12", "C13", "C14")}
    exp1 = [0] * 25
    exp1[ci["C14"]] = -9
    exp2 = [0] * 25
    exp2[ci["C12"]] = -36
    exp2[ci["C13"]] = 6
    exp2[ci["C14"]] = -9

    # ordered-tuple characters: pi^k and (pi)_k, k=1..12
    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    chars = []
    for S in schemes:
        for k in range(1, 13):
            chars.append([pi(S, c) ** k for c in labels])
            v = []
            for c in labels:
                x = pi(S, c)
                y = 1
                for j in range(k):
                    y *= max(x - j, 0)
                v.append(y)
            chars.append(v)

    def inner(f, g):
        return sum(Fraction(pc[c]["size"], W) * f[labels.index(c)]
                   * g[labels.index(c)] for c in labels)

    orth1 = all(inner(f1, g) == 0 for g in chars)
    orth2 = all(inner(f2, g) == 0 for g in chars)
    sizes = {c: pc[c]["size"] for c in ("C12", "C13", "C14")}
    pi14 = {S: pi(S, "C14") for S in schemes}
    pi12 = {S: pi(S, "C12") for S in schemes}
    pi13 = {S: pi(S, "C13") for S in schemes}
    checks = {
        "f1_equals_minus9_delta_C14": f1 == exp1,
        "f2_equals_minus36_C12_plus6_C13_minus9_C14": f2 == exp2,
        "f1_f2_orthogonal_to_all_ordered_tuple_chars": orth1 and orth2,
        "C14_pi_all_zero": all(v == 0 for v in pi14.values()),
        "C12_C13_pi_identical_only_tri45_1": (
            pi12 == pi13
            and [S for S in schemes if pi12[S] == 1] == ["tri45"]),
        "sizes_720_4320_ratio6_balanced": (
            sizes == {"C12": 720, "C13": 4320, "C14": 5760},
        ),
        "C12_C13_balance_720x36_eq_4320x6": (
            720 * 36 == 4320 * 6 == 25920),
    }
    out = {
        "title": "Orthogonal complement of ordered-tuple lattice as class functions on C12,C13,C14",
        "f1": f1,
        "f2": f2,
        "f1_support": [labels[j] for j in range(25) if f1[j]],
        "f2_support": [labels[j] for j in range(25) if f2[j]],
        "class_sizes": sizes,
        "pi_C12": pi12,
        "pi_C13": pi13,
        "pi_C14": pi14,
        "checks": checks,
    }
    with open(os.path.join(OUT, "orthogonal_complement_class_functions.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("f1", [(labels[j], f1[j]) for j in range(25) if f1[j]])
    print("f2", [(labels[j], f2[j]) for j in range(25) if f2[j]])
    print("orth", orth1, orth2, "sizes", sizes)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
