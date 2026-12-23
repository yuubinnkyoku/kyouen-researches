"""Exterior and symmetric powers of the reflection representation V of W(E6) (K3112).

Let V = chi_6 (row 3, degree 6) be the true 6-dimensional reflection
representation (zeta_weil_polynomials.json: reflection_row_index=3).  Row 2 is
sign tensor V; our earlier row-2 computation was the sign-twisted representation.
Using Adams power sums p_d(g) = chi_6(g^d) and Newton's identities we compute

    Lambda^k V  (k=1..6)   and   Sym^k V (k=1..6)

and decompose them into the 25 irreducibles.

Result:
  Lambda^1..6 V are ALL irreducible:
    rows [3,6,9,5,2,0]  (degrees [6,15,20,15,6,1])
    = chi6, chi15, chi20, chi15', chi6', sign.
  Sym^1..6 V decomp (rows,multiplicities):
    1: {3:1}
    2: {1:1, 11:1}
    3: {3:1,11:1,15:1}
    4: {1:1,3:1,8:1,11:2,20:1}
    5: {1:1,3:2,6:1,11:2,15:2,17:1,20:1}
    6: {1:2,3:2,6:1,8:2,11:4,13:1,15:1,17:1,20:2,23:1}.

Also 27 lines = 1 + chi6(row3) + chi20(row11) = V + Sym^2 V
(Lambda^5 V = row2 is the sign twist).

Writes output/reflection_lambda_ring.json.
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
    zeta = load("zeta_weil_polynomials.json")["class_results"]
    cen = load("we6_set_census.json")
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

    def decomp(v):
        out = {}
        for i in range(25):
            m = sum(pc[c]["size"] * v[labels.index(c)] * cv[i][labels.index(c)]
                    for c in labels) // W
            if m:
                out[str(i)] = m
        return out

    i0 = 3  # reflection rep chi6
    lam = {}
    sym = {}
    for k in range(1, 7):
        e = [Fraction(0)] * 25
        h = [Fraction(0)] * 25
        for j, c in enumerate(labels):
            p = [Fraction(cv[i0][labels.index(classpow(c, d))])
                 for d in range(1, k + 1)]
            ee = [Fraction(0)] * (k + 1)
            hh = [Fraction(0)] * (k + 1)
            ee[0] = 1
            hh[0] = 1
            for m in range(1, k + 1):
                se = Fraction(0)
                sh = Fraction(0)
                for d in range(1, m + 1):
                    se += (-1) ** (d - 1) * ee[m - d] * p[d - 1]
                    sh += hh[m - d] * p[d - 1]
                ee[m] = se / m
                hh[m] = sh / m
            e[j] = ee[k]
            h[j] = hh[k]
        assert all(x.denominator == 1 for x in e + h)
        lam[str(k)] = decomp([int(x) for x in e])
        sym[str(k)] = decomp([int(x) for x in h])

    exp_lam = {
        "1": {"3": 1}, "2": {"6": 1}, "3": {"9": 1},
        "4": {"5": 1}, "5": {"2": 1}, "6": {"0": 1},
    }
    exp_sym = {
        "1": {"3": 1},
        "2": {"1": 1, "11": 1},
        "3": {"3": 1, "11": 1, "15": 1},
        "4": {"1": 1, "3": 1, "8": 1, "11": 2, "20": 1},
        "5": {"1": 1, "3": 2, "6": 1, "11": 2, "15": 2, "17": 1,
              "20": 1},
        "6": {"1": 2, "3": 2, "6": 1, "8": 2, "11": 4, "13": 1,
              "15": 1, "17": 1, "20": 2, "23": 1},
    }
    lam_dims = [sum(deg[int(i)] * m for i, m in lam[str(k)].items())
                for k in range(1, 7)]
    sym_dims = [sum(deg[int(i)] * m for i, m in sym[str(k)].items())
                for k in range(1, 7)]
    exp_lam_dims = [math.comb(6, k) for k in range(1, 7)]
    exp_sym_dims = [math.comb(6 + k - 1, k) for k in range(1, 7)]
    lines = {str(it["row"]): it["multiplicity"]
             for it in cen["character_decompositions"]["lines27"]}
    checks = {
        "Lambda_powers_expected": lam == exp_lam,
        "Sym_powers_expected": sym == exp_sym,
        "lambda_dims_binomial": lam_dims == exp_lam_dims,
        "sym_dims_multiset": sym_dims == exp_sym_dims,
        "lambda_powers_all_irreducible": all(len(lam[str(k)]) == 1
                                             for k in range(1, 7)),
        "Lambda_6_is_sign_row0": lam["6"] == {"0": 1},
        "27_lines_V_plus_Sym2": (
            lines == {"1": 1, "3": 1, "11": 1}
            and lines["3"] == lam["1"]["3"] and lines["11"] == sym["2"]["11"]),
    }
    out = {
        "title": "Exterior/symmetric powers of the reflection representation of W(E6)",
        "reflection_row": i0,
        "lambda_powers": lam,
        "symmetric_powers": sym,
        "lambda_dims": lam_dims,
        "symmetric_dims": sym_dims,
        "pi_lines27": lines,
        "checks": checks,
    }
    with open(os.path.join(OUT, "reflection_lambda_ring.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("Lambda:", lam)
    print("Sym:", sym)
    print("dims lam", lam_dims, "sym", sym_dims)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
