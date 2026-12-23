"""Aut_F2 order census of the 36 F2-isomorphism classes (K3027).

From f2_isomorphism_classes.json (aut_order, size per orbit):
  - distribution of |Aut_F2| over the 36 orbits,
  - number of F2-forms (= orbit sizes, sum 322560) with each aut order,
  - total mass sum 1/|Aut_F2| = 16 (= q^4, K3021),
  - rigid F2-forms (|Aut|=1): 9 orbits, 181440 forms.

Writes output/aut_order_census.json.
"""
import json
import os
from collections import defaultdict
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def main():
    iso = json.load(open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8"))
    orb = defaultdict(int)
    forms = defaultdict(int)
    for o in iso["orbits"]:
        orb[o["aut_order"]] += 1
        forms[o["aut_order"]] += o["size"]
    total_mass = sum(Fraction(1, o["aut_order"]) for o in iso["orbits"])
    total_forms = sum(o["size"] for o in iso["orbits"])
    checks = {
        "36_orbits": len(iso["orbits"]) == 36,
        "aut_order_distribution": dict(orb) == {1: 9, 2: 10, 4: 4, 5: 1, 6: 2,
                                                12: 2, 16: 1, 18: 2, 24: 2,
                                                48: 2, 720: 1},
        "forms_by_aut_order": dict(forms) == {1: 181440, 2: 100800, 4: 20160,
                                              5: 4032, 6: 6720, 12: 3360,
                                              16: 1260, 18: 2240, 24: 1680,
                                              48: 840, 720: 28},
        "total_forms_322560": total_forms == 322560,
        "total_mass_16": total_mass == 16,
        "rigid_forms_181440": forms[1] == 181440 and orb[1] == 9,
    }
    out = {
        "n_orbits": len(iso["orbits"]),
        "aut_order_distribution_orbits": {str(k): v for k, v in sorted(orb.items())},
        "forms_by_aut_order": {str(k): v for k, v in sorted(forms.items())},
        "total_forms": total_forms,
        "total_mass": str(total_mass),
        "rigid_forms": forms[1],
        "rigid_orbits": orb[1],
        "checks": checks,
    }
    with open(os.path.join(OUT, "aut_order_census.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("aut order dist:", dict(sorted(orb.items())))
    print("forms by aut:", dict(sorted(forms.items())))
    print("total forms", total_forms, "mass", total_mass, "rigid", forms[1])
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
