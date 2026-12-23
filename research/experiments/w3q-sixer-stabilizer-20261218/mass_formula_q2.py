"""Mass formula at q=2 verified on all 18 represented W(E6) classes (K3021).

For a Frobenius class C, the "mass" of its F_q-forms is
    mass_C(q) = sum over F_q-isomorphism classes c with Frobenius class C of 1/|Aut_Fq(c)|.
The mass formula (used in K2953 at q=4 for C1) says
    mass_C(q) = |C| * P_C(q) / 51840
where |C| is the size of the W(E6) class and P_C(q) the Das polynomial
(field_spectrum.json: P_at_q, formula Pr[C](q) = |C| P_C(q)/(51840 q^4)).

Here we test this identity at q=2 against the *computed* |Aut_F2| orders of all
36 F2-isomorphism orbits (f2_isomorphism_classes.json):
    sum_{c in C(F2)} 1/|Aut_F2(c)|  ==  |C| P_C(2) / 51840   for all 18 classes.
Also:
    total mass = sum_C mass_C(2) = 16 = q^4  (from sum |C|P_C(2) = 51840 q^4);
    #F2-forms in C = |PGL4(F2)| mass_C = |C| P_C(2)/51840 * 20160
                  = sum of orbit sizes of the F2 orbits in C.

Writes output/mass_formula_q2.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
PGL4_F2 = 20160  # |GL4(2)| = |PGL4(2)|


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = {r["short_label"]: r for r in fs["per_class"]}
    iso = json.load(open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8"))
    by = {}
    for o in iso["orbits"]:
        by.setdefault(o["class"], []).append(o)

    rows = {}
    mism = []
    forms_ok = True
    for c in sorted(by, key=lambda x: int(x[1:])):
        mass = sum(Fraction(1, o["aut_order"]) for o in by[c])
        rhs = Fraction(pc[c]["size"] * pc[c]["P_at_2"], 51840)
        forms = PGL4_F2 * mass
        orbit_sum = sum(o["size"] for o in by[c])
        if mass != rhs:
            mism.append(c)
        if forms != orbit_sum:
            forms_ok = False
        rows[c] = {"size": pc[c]["size"], "P_at_2": pc[c]["P_at_2"],
                   "n_forms": len(by[c]), "mass": str(mass),
                   "rhs": str(rhs), "forms_from_mass": str(forms),
                   "orbit_size_sum": orbit_sum}

    total_mass = sum(Fraction(1, o["aut_order"]) for o in iso["orbits"])
    total_forms = sum(o["size"] for o in iso["orbits"])
    sum_sizeP = sum(pc[c]["size"] * pc[c]["P_at_2"] for c in by)
    checks = {
        "mass_formula_holds_18_of_18": mism == [],
        "total_mass_16_equals_2_pow_4": total_mass == 16,
        "total_forms_322560": total_forms == 322560,
        "sum_sizeP_equals_51840_x_16": sum_sizeP == 51840 * 16,
        "forms_from_mass_equal_orbit_sums": forms_ok,
    }
    out = {
        "formula": "mass_C(q) = sum_{c in C} 1/|Aut_Fq(c)| = |C| P_C(q) / 51840",
        "q": 2,
        "PGL4_F2": PGL4_F2,
        "rows": rows,
        "total_mass": str(total_mass),
        "total_forms": total_forms,
        "sum_size_times_P_at_2": sum_sizeP,
        "checks": checks,
    }
    with open(os.path.join(OUT, "mass_formula_q2.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("mass formula mismatches:", mism)
    print("total mass:", total_mass, "total forms:", total_forms,
          "sum |C|P_C(2):", sum_sizeP)
    print("checks all true:", all(checks.values()))
    return out


if __name__ == "__main__":
    main()
