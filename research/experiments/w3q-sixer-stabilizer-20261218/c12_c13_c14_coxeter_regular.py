"""Geometric meaning of C12, C13, C14: Coxeter powers and a regular order-9 element (K3122).

Using the true reflection representation V=chi6 (row3), we compute the
characteristic polynomial of V at the three "invisible" classes C12, C13, C14
from the power sums p_d(g)=chi6(g^d) via Newton identities:

  C13 (order 12, trace 0):  charpoly = Phi_3(t) Phi_12(t)
       = (t^2+t+1)(t^4-t^2+1): eigenvalues are the Coxeter exponents
       {1,4,5,7,8,11} mod 12 -> C13 is a Coxeter class.
  C12 (order 6, trace 2):   charpoly = Phi_3(t) Phi_6(t)^2
       = (t^2-t+1)^2 (t^2+t+1), and C13^2 = C12 -> C12 is (Coxeter)^2.
  C14 (order 9, trace 1):   charpoly = Phi_9(t) = t^6 + t^3 + 1
       -> all six eigenvalues are primitive 9th roots; C14 is a regular
       element of order 9 (C14^3 = C11 order 3, C14^9 = 1).

Writes output/c12_c13_c14_coxeter_regular.json.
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


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    ctbl = load("w_e6_character_table.json")
    cv = ctbl["character_values"]
    zeta = load("zeta_weil_polynomials.json")["class_results"]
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

    i0 = 3
    polys = {}
    for C in ("C12", "C13", "C14"):
        p = [Fraction(cv[i0][labels.index(classpow(C, d))])
             for d in range(1, 7)]
        e = [Fraction(1)]
        for k in range(1, 7):
            s = Fraction(0)
            for i in range(1, k + 1):
                s += (-1) ** (i - 1) * e[k - i] * p[i - 1]
            e.append(s / k)
        poly = [int(e[k]) if k == 0 else int(((-1) ** k) * e[k])
                for k in range(7)]
        polys[C] = poly

    # integer polynomials (ascending coefficients? we store descending below)
    # Our poly list is [1, -e1, e2, -e3, ...]: descending degree 6..0.
    exp_C12 = [1, -1, 2, -1, 2, -1, 1]   # (t^2-t+1)^2(t^2+t+1)
    exp_C13 = [1, 1, 0, -1, 0, 1, 1]      # (t^2+t+1)(t^4-t^2+1)
    exp_C14 = [1, 0, 0, 1, 0, 0, 1]       # t^6+t^3+1 = Phi_9
    # verify factorizations by multiplication (ascending representation)
    f12 = poly_mul(poly_mul([1, -1, 1], [1, -1, 1]), [1, 1, 1])
    f13 = poly_mul([1, 1, 1], [1, 0, -1, 0, 1])
    checks = {
        "C13_charpoly_Phi3_Phi12": polys["C13"] == exp_C13
            and f13[::-1] == exp_C13,
        "C12_charpoly_Phi3_Phi6sq": polys["C12"] == exp_C12
            and f12[::-1] == exp_C12,
        "C14_charpoly_Phi9_t6_plus_t3_plus_1": polys["C14"] == exp_C14,
        "C13_squared_equals_C12": classpow("C13", 2) == "C12",
        "C14_order9_powers_3_C11_9_C1": (
            classpow("C14", 3) == "C11" and classpow("C14", 9) == "C1"),
        "C13_powers_Coxeter_pattern": [
            classpow("C13", d) for d in (1, 5, 7, 11)] == ["C13"] * 4,
        "traces_orders": (
            pc["C13"]["order"] == 12 and pc["C13"]["trace"] == 0
            and pc["C12"]["order"] == 6 and pc["C12"]["trace"] == 2
            and pc["C14"]["order"] == 9 and pc["C14"]["trace"] == 1),
    }
    out = {
        "title": "C12, C13, C14 as Coxeter powers / regular order-9 element",
        "characteristic_polynomials_descending": polys,
        "expected": {"C12": exp_C12, "C13": exp_C13, "C14": exp_C14},
        "interpretation": {
            "C13": "Coxeter element: eigenvalues Coxeter exponents {1,4,5,7,8,11}; charpoly Phi3*Phi12",
            "C12": "(Coxeter)^2: C13^2=C12; charpoly Phi3*Phi6^2",
            "C14": "regular element of order 9: charpoly Phi9=t^6+t^3+1",
        },
        "checks": checks,
    }
    with open(os.path.join(OUT, "c12_c13_c14_coxeter_regular.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for C in polys:
        print(C, polys[C])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
