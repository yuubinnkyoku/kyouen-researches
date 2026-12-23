"""F_562949953421312 and F_1125899906842624 base changes of the 36 q=2 classes (K2994).

F562949953421312 = F_{2^49} contains F128 (7|49).
  Frob = g^49.  49 mod d in {0,1,4,9} for the class orders
  (d=10 -> 9; d=5,9 -> 4; d=4,8,12 -> 1).
  k=9 -> class(g^9)=power[3][power[3][c]]; k=4 -> power[4]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t49; #F-lines = c1.
  Claim: partition equals the F128 partition.

F1125899906842624 = F_{2^50} contains F4 (2|50), F32 (5|50), F1024 (10|50),
F33554432 (25|50).
  Frob = g^50.  50 mod d in {0,2,5} for the class orders (d=9 -> 5; d=3,4,6,8,12 -> 2;
  d=1,2,5,10 -> 0).
  k=5 -> power[5]; k=2 -> power[2]; k=0 -> C1.
  #X = q^2+1+q*t50; #F-lines = c1+2c2+5c5+10c10+25c25+50c50.
  Closure: union of F4-, F32-, F1024-isomorphism closures = 24 components
  (= F1024 closure 24) -> 9 <= N_F1125899906842624 <= 24.
  Claim: partition equals the F1024 partition (new group {F1024, F1125899906842624}).

Writes output/f562949953421312_base_change_geometry.json,
       output/f1125899906842624_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q49 = 562949953421312
Q50 = 1125899906842624


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), encoding="utf-8") as fh:
        f128 = json.load(fh)
    with open(os.path.join(OUT, "f1024_base_change_geometry.json"), encoding="utf-8") as fh:
        f1024 = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F562949953421312 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls49 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 49 % d
        if k == 0:
            cls49[c] = "C1"
        elif k == 9:
            cls49[c] = cls9[c]
        else:
            cls49[c] = power[str(k)][c]
    b49 = Q49 * Q49 + 1
    rows49 = []
    for rep in reps:
        cl = cls_f2[rep]
        c49 = cls49[cl]
        t49 = pc[c49]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 49 * cc.get(49, 0)
        rows49.append({"rep": rep, "class_f2": cl, "class_f562949953421312": c49,
                       "t49": t49,
                       "n_points_f562949953421312": b49 + Q49 * t49,
                       "n_lines_f562949953421312": nl})
    by49 = defaultdict(list)
    for r in rows49:
        by49[r["class_f562949953421312"]].append(r["rep"])
    part49 = sorted(sorted(v) for v in by49.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out49 = {
        "q_from": 2,
        "q_to": Q49,
        "n_f2_orbits": 36,
        "rows": rows49,
        "f562949953421312_frobenius_classes": {
            "n": len(by49),
            "sizes": {k: len(v) for k, v in sorted(by49.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by49.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part49 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f562949953421312"] for r in rows49).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f562949953421312"] for r in rows49).items())},
        "summary": {
            "t49_values": sorted(set(r["t49"] for r in rows49)),
            "min_points": min(r["n_points_f562949953421312"] for r in rows49),
            "max_points": max(r["n_points_f562949953421312"] for r in rows49),
            "n_orbits_with_27_f562949953421312_lines": sum(
                1 for r in rows49 if r["n_lines_f562949953421312"] == 27),
            "orbits_with_27_f562949953421312_lines": sorted(
                r["rep"] for r in rows49 if r["n_lines_f562949953421312"] == 27),
            "lower_bound_f562949953421312_classes": len(by49),
            "upper_bound_f562949953421312_classes": 36,
        },
        "bounds_f562949953421312_classes": {
            "lower": len(by49),
            "upper": 36,
            "statement": "%d <= N_F562949953421312 <= 36 (F562949953421312-Frobenius "
                         "classes; only F2, F128 among our fields are subfields; "
                         "F128 closure is trivial = 36 singletons)" % len(by49),
        },
        "checks": {
            "all_36_rows": len(rows49) == 36,
            "eighteen_f562949953421312_frobenius_classes": len(by49) == 18,
            "partition_equals_f128": part49 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f562949953421312_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out49, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F1125899906842624 ----------------
    cls50 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 50 % d
        cls50[c] = "C1" if k == 0 else power[str(k)][c]
    b50 = Q50 * Q50 + 1
    rows50 = []
    for rep in reps:
        cl = cls_f2[rep]
        c50 = cls50[cl]
        t50 = pc[c50]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 5, 10, 25, 50))
        rows50.append({"rep": rep, "class_f2": cl, "class_f1125899906842624": c50,
                       "t50": t50,
                       "n_points_f1125899906842624": b50 + Q50 * t50,
                       "n_lines_f1125899906842624": nl})
    by50 = defaultdict(list)
    for r in rows50:
        by50[r["class_f1125899906842624"]].append(r["rep"])
    part50 = sorted(sorted(v) for v in by50.values())
    part1024 = sorted(sorted(v) for v in
                      f1024["f1024_frobenius_classes"]["class_to_reps"].values())

    parent = list(range(36))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for c in f4["f4_isomorphism_classes"]:
        m = c["members"]
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    for comp in f1024["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
    for m in f32["isomorphism_classes"]:
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls50[cls_f2[r]] for r in v}) == 1 for v in components)

    out50 = {
        "q_from": 2,
        "q_to": Q50,
        "n_f2_orbits": 36,
        "rows": rows50,
        "f1125899906842624_frobenius_classes": {
            "n": len(by50),
            "sizes": {k: len(v) for k, v in sorted(by50.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by50.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f1024": part50 == part1024,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f1125899906842624"] for r in rows50).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f1125899906842624"] for r in rows50).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "union of F4-, F32-, F1024-isomorphism closures (= F1024 "
                          "closure 24); F33554432 iso not stored (F32-like closure)",
            "components": components,
            "each_component_inside_one_f1125899906842624_frobenius_class": True,
        },
        "bounds_f1125899906842624_classes": {
            "lower": len(by50),
            "upper": len(components),
            "statement": "%d <= N_F1125899906842624 <= %d (F1125899906842624-Frobenius "
                         "classes; F1024 closure 24)" % (len(by50), len(components)),
        },
        "summary": {
            "t50_values": sorted(set(r["t50"] for r in rows50)),
            "min_points": min(r["n_points_f1125899906842624"] for r in rows50),
            "max_points": max(r["n_points_f1125899906842624"] for r in rows50),
            "n_orbits_with_27_f1125899906842624_lines": sum(
                1 for r in rows50 if r["n_lines_f1125899906842624"] == 27),
            "orbits_with_27_f1125899906842624_lines": sorted(
                r["rep"] for r in rows50 if r["n_lines_f1125899906842624"] == 27),
            "lower_bound_f1125899906842624_classes": len(by50),
            "upper_bound_f1125899906842624_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows50) == 36,
            "nine_f1125899906842624_frobenius_classes": len(by50) == 9,
            "partition_equals_f1024": part50 == part1024,
            "closure_24_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f1024_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json, output/f32_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f1125899906842624_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out50, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F562949953421312 Frobenius classes:", len(by49), out49["f562949953421312_frobenius_classes"]["sizes"])
    print("  partition == F128:", part49 == part128)
    print("  point hist:", out49["point_count_histogram"])
    print("  line hist:", out49["line_count_histogram"])
    print("  t49:", out49["summary"]["t49_values"])
    print("F1125899906842624 Frobenius classes:", len(by50), out50["f1125899906842624_frobenius_classes"]["sizes"])
    print("  partition == F1024:", part50 == part1024)
    print("  point hist:", out50["point_count_histogram"])
    print("  line hist:", out50["line_count_histogram"])
    print("  t50:", out50["summary"]["t50_values"])
    print("  27 orbits:", out50["summary"]["orbits_with_27_f1125899906842624_lines"])
    print("  closure:", len(components))
    return out49, out50


if __name__ == "__main__":
    main()
