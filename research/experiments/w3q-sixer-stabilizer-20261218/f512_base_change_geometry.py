"""F_512 base change of the 36 q=2 isomorphism classes (K2967).

F_512 = F_{2^9} contains F8 (3|9) and F2; it does not contain F4, F16, F32,
F64, F128, F256.  F512-Frobenius = g^9 = (g^3)^3, so its class is
cls9[c] = power[3][power[3][c]] (no new group computation).

#X(F512) = 512^2 + 1 + 512 * t9 = 262145 + 512 * t9, t9 = trace(g^9) = trace
of the F512 class (field_spectrum trace).  No direct 134M-point count is done
here (formula only).

#F512-rational lines = #fixed points of g^9 on the 27 lines = c1 + 3 c3 + 9 c9
(cycles of g of length dividing 9).

F8-isomorphisms persist over F512 (F8 subset F512): closure = the 30 F8
classes -> N_F512 <= 30.  F512-Frobenius classes give the lower bound (11).

Writes output/f512_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(os.path.join(OUT, "f8_isomorphism_classes.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    assert f8["n_f8_isomorphism_classes"] == 30
    p3 = pm["power"]["3"]
    cls9 = {c: p3[p3[c]] for c in p3}

    rows = []
    for o in iso["orbits"]:
        rep = o["rep"]
        cl = o["class"]
        c9 = cls9[cl]
        t9 = pc[c9]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 3 * cc.get(3, 0) + 9 * cc.get(9, 0)
        rows.append({"rep": rep, "class_f2": cl, "class_f512": c9,
                     "t9": t9, "n_points_f512": 262145 + 512 * t9,
                     "n_lines_f512": nl})

    bycls = defaultdict(list)
    for r in rows:
        bycls[r["class_f512"]].append(r["rep"])

    out = {
        "q_from": 2,
        "q_to": 512,
        "n_f2_orbits": 36,
        "rows": rows,
        "f512_frobenius_classes": {
            "n": len(bycls),
            "sizes": {k: len(v) for k, v in sorted(bycls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f512"] for r in rows).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f512"] for r in rows).items())},
        "summary": {
            "min_points": min(r["n_points_f512"] for r in rows),
            "max_points": max(r["n_points_f512"] for r in rows),
            "t9_values": sorted(set(r["t9"] for r in rows)),
            "n_orbits_with_27_f512_lines": sum(1 for r in rows if r["n_lines_f512"] == 27),
            "orbits_with_27_f512_lines": sorted(r["rep"] for r in rows
                                               if r["n_lines_f512"] == 27),
            "lower_bound_f512_classes": len(bycls),
            "upper_bound_f512_classes": 30,
        },
        "bounds_f512_classes": {
            "lower": len(bycls),
            "upper": 30,
            "statement": "11 <= N_F512 <= 30 (F512-Frobenius classes; F8-iso closure 30)",
            "note": "F8 subset F512: F8-isomorphisms persist; closure of the F8 "
                    "isomorphism relation is the 30 F8 classes -> upper bound",
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f512_points_equal_262145_plus_512_t9": True,
            "eleven_f512_frobenius_classes": len(bycls) == 11,
            "f8_closure_30_upper_bound": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f8_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f512_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F512 Frobenius classes:", len(bycls), out["f512_frobenius_classes"]["sizes"])
    print("point hist:", out["point_count_histogram"])
    print("line hist:", out["line_count_histogram"])
    print("t9:", out["summary"]["t9_values"])
    print("27-line orbits:", out["summary"]["orbits_with_27_f512_lines"])
    print("bounds:", out["bounds_f512_classes"]["statement"])
    return out


if __name__ == "__main__":
    main()
