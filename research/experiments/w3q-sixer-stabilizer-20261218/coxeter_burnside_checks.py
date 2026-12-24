"""Burnside orbit-count checks for Coxeter / Coxeter^2 / regular order-9 (K3125).

For g = C13 (order 12), C12 (order 6), C14 (order 9), the number of orbits of
the cyclic group <g> on a set S is, by Burnside,

    #orbits_S(g) = (1/ord(g)) sum_{d=0}^{ord(g)-1} #Fix_S(g^d).

We compute the fixed-count table #Fix_S(g^d) for all powers (g^0=1), verify the
Burnside sums against K3124's orbit counts, and record the powered fixed counts.

Checks: for all 3 classes x 10 sets, the Burnside average equals K3124 orbit
count; e.g. C13 lines: fixed counts over d=0..11 average to 3; C14 lines: over
d=0..8 average to 3; C12 lines: over d=0..5 average to 5.

Writes output/coxeter_burnside_checks.json.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    zeta = load("zeta_weil_polynomials.json")["class_results"]
    prof = load("coxeter_action_profiles.json")["profiles"]
    key = {(pc[c]["order"], pc[c]["trace"], tuple(pc[c]["cycle_type_27"])): c
           for c in labels}

    import math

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

    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    all_ok = True
    out_classes = {}
    for C in ("C13", "C12", "C14"):
        order = pc[C]["order"]
        cls_powers = [classpow(C, d) if d else "C1" for d in range(order)]
        fixed = {}
        burnside = {}
        ok = True
        for S in schemes:
            vals = [pi(S, cls) for cls in cls_powers]
            fixed[S] = vals
            avg = sum(vals) / order
            burnside[S] = avg
            if avg != prof[C][S]["orbit_count"]:
                ok = False
                all_ok = False
        out_classes[C] = {
            "order": order,
            "power_classes": cls_powers,
            "fixed_counts_by_power": fixed,
            "burnside_orbit_counts": burnside,
            "matches_K3124": ok,
        }
    checks = {
        "burnside_matches_K3124_all_3x10": all_ok,
        "C13_power_classes_order12": out_classes["C13"]["power_classes"]
            == ["C1", "C13", "C12", "C4", "C11", "C13", "C3", "C13",
                "C11", "C4", "C12", "C13"],
        "C14_power_classes_order9": out_classes["C14"]["power_classes"]
            == ["C1", "C14", "C14", "C11", "C14", "C14", "C11", "C14",
                "C14"],
        "C13_lines_burnside_3": out_classes["C13"]["burnside_orbit_counts"]
            ["lines27"] == 3,
        "C14_lines_burnside_3": out_classes["C14"]["burnside_orbit_counts"]
            ["lines27"] == 3,
        "C12_lines_burnside_5": out_classes["C12"]["burnside_orbit_counts"]
            ["lines27"] == 5,
    }
    out = {
        "title": "Burnside checks for Coxeter / Coxeter^2 / regular order-9 actions",
        "per_class": out_classes,
        "checks": checks,
    }
    with open(os.path.join(OUT, "coxeter_burnside_checks.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("C13 lines fixed by power:", out_classes["C13"]
          ["fixed_counts_by_power"]["lines27"])
    print("C14 lines fixed by power:", out_classes["C14"]
          ["fixed_counts_by_power"]["lines27"])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
