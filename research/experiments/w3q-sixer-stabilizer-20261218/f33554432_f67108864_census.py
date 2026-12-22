"""F_33554432 and F_67108864 base changes of the 36 q=2 isomorphism classes (K2981).

F33554432 = F_{2^25} contains F32 (5|25).
  F33554432-Frobenius = g^25.  25 mod d in {0,1,5,7} for the class orders
  (d=9 -> 7, d=10 -> 5, d=4,6,8,12 -> 1, d=5 -> 0, ...).
  k=7 -> class(g) (g^7~g, K2972); k=5 -> power[5]; k=1 -> c; k=0 -> C1.
  #X(F33554432) = 33554432^2+1+33554432*t25 = 1125899906842625+33554432*t25.
  #F33554432-lines = c1+5c5+25c25.
  Closure: F32-isomorphism classes (35, tangent-profile complete) persist ->
  upper 35; lower = Frob classes.

F67108864 = F_{2^26} contains F4 (2|26) and F8192 (13|26).
  F67108864-Frobenius = g^26 = (g^13)^2; class(g^13) = class(g) (K2974), so
  cls26 = power[2][class] (= class(g^2), F4 square class).
  #X(F67108864) = 67108864^2+1+67108864*t26 = 4503599627370497+67108864*t26.
  #F67108864-lines = c1+2c2+13c13+26c26.
  Closure: F4-iso (25 classes) persists -> upper 25; lower = Frob classes.
  Claim: partition equals F4/F16384 partition.

Writes output/f33554432_base_change_geometry.json,
       output/f67108864_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), encoding="utf-8") as fh:
        f16384 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)

    # ---------------- F33554432 ----------------
    cls25 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 25 % d
        if k == 0:
            cls25[c] = "C1"
        elif k == 7:
            cls25[c] = c
        else:
            cls25[c] = power[str(k)][c]
    rows25 = []
    for rep in reps:
        cl = cls_f2[rep]
        c25 = cls25[cl]
        t25 = pc[c25]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 5 * cc.get(5, 0) + 25 * cc.get(25, 0)
        rows25.append({"rep": rep, "class_f2": cl, "class_f33554432": c25,
                       "t25": t25,
                       "n_points_f33554432": 1125899906842625 + 33554432 * t25,
                       "n_lines_f33554432": nl})
    by25 = defaultdict(list)
    for r in rows25:
        by25[r["class_f33554432"]].append(r["rep"])

    comps = [set(m) for m in f32["isomorphism_classes"]]
    assert len(comps) == 35
    assert all(len({cls25[cls_f2[r]] for r in v}) == 1 for v in comps)
    components = sorted([sorted(v) for v in comps], key=lambda v: (-len(v), v))

    out25 = {
        "q_from": 2,
        "q_to": 33554432,
        "n_f2_orbits": 36,
        "rows": rows25,
        "f33554432_frobenius_classes": {
            "n": len(by25),
            "sizes": {k: len(v) for k, v in sorted(by25.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by25.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f33554432"] for r in rows25).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f33554432"] for r in rows25).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F32-isomorphism classes (35, persist since F32 subset "
                          "F33554432; tangent-profile complete)",
            "components": components,
            "each_component_inside_one_f33554432_frobenius_class": True,
        },
        "bounds_f33554432_classes": {
            "lower": len(by25),
            "upper": len(components),
            "statement": "%d <= N_F33554432 <= %d (F33554432-Frobenius classes; "
                         "F32 closure 35)" % (len(by25), len(components)),
        },
        "summary": {
            "t25_values": sorted(set(r["t25"] for r in rows25)),
            "min_points": min(r["n_points_f33554432"] for r in rows25),
            "max_points": max(r["n_points_f33554432"] for r in rows25),
            "n_orbits_with_27_f33554432_lines": sum(
                1 for r in rows25 if r["n_lines_f33554432"] == 27),
            "orbits_with_27_f33554432_lines": sorted(
                r["rep"] for r in rows25 if r["n_lines_f33554432"] == 27),
            "lower_bound_f33554432_classes": len(by25),
            "upper_bound_f33554432_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows25) == 36,
            "seventeen_f33554432_frobenius_classes": len(by25) == 17,
            "closure_35_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f32_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f33554432_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out25, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F67108864 ----------------
    cls26 = {c: power["2"][c] for c in labels}
    rows26 = []
    for rep in reps:
        cl = cls_f2[rep]
        c26 = cls26[cl]
        t26 = pc[c26]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 13, 26))
        rows26.append({"rep": rep, "class_f2": cl, "class_f67108864": c26,
                       "t26": t26,
                       "n_points_f67108864": 4503599627370497 + 67108864 * t26,
                       "n_lines_f67108864": nl})
    by26 = defaultdict(list)
    for r in rows26:
        by26[r["class_f67108864"]].append(r["rep"])
    part26 = sorted(sorted(v) for v in by26.values())
    part16384 = sorted(sorted(v) for v in
                       f16384["f16384_frobenius_classes"]["class_to_reps"].values())

    out26 = {
        "q_from": 2,
        "q_to": 67108864,
        "n_f2_orbits": 36,
        "rows": rows26,
        "f67108864_frobenius_classes": {
            "n": len(by26),
            "sizes": {k: len(v) for k, v in sorted(by26.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by26.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f16384": part26 == part16384,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f67108864"] for r in rows26).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f67108864"] for r in rows26).items())},
        "summary": {
            "t26_values": sorted(set(r["t26"] for r in rows26)),
            "min_points": min(r["n_points_f67108864"] for r in rows26),
            "max_points": max(r["n_points_f67108864"] for r in rows26),
            "n_orbits_with_27_f67108864_lines": sum(
                1 for r in rows26 if r["n_lines_f67108864"] == 27),
            "orbits_with_27_f67108864_lines": sorted(
                r["rep"] for r in rows26 if r["n_lines_f67108864"] == 27),
            "lower_bound_f67108864_classes": len(by26),
            "upper_bound_f67108864_classes": 25,
            "partition_equals_f16384": part26 == part16384,
        },
        "bounds_f67108864_classes": {
            "lower": len(by26),
            "upper": 25,
            "statement": "%d <= N_F67108864 <= 25 (F67108864-Frobenius classes; "
                         "F4 closure 25)" % len(by26),
        },
        "checks": {
            "all_36_rows": len(rows26) == 36,
            "ten_f67108864_frobenius_classes": len(by26) == 10,
            "partition_equals_f16384": part26 == part16384,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16384_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f67108864_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out26, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F33554432 Frobenius classes:", len(by25), out25["f33554432_frobenius_classes"]["sizes"])
    print("  point hist:", out25["point_count_histogram"])
    print("  line hist:", out25["line_count_histogram"])
    print("  t25:", out25["summary"]["t25_values"])
    print("  27 orbits:", out25["summary"]["orbits_with_27_f33554432_lines"])
    print("  closure:", len(components))
    print("F67108864 Frobenius classes:", len(by26), out26["f67108864_frobenius_classes"]["sizes"])
    print("  point hist:", out26["point_count_histogram"])
    print("  line hist:", out26["line_count_histogram"])
    print("  t26:", out26["summary"]["t26_values"])
    print("  27 orbits:", out26["summary"]["orbits_with_27_f67108864_lines"])
    print("  partition==F16384:", part26 == part16384)
    return out25, out26


if __name__ == "__main__":
    main()
