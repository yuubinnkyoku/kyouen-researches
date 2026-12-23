"""F_576460752303423488 and F_1152921504606846976 base changes of the 36 q=2 classes (K2999).

F576460752303423488 = F_{2^59} (59 prime: only F2 among our fields is a subfield).
  Frob = g^59.  59 mod d in {0,1,2,3,4,5,9,11} for the class orders
  (d=12 -> 11; d=10 -> 9; d=6 -> 5; d=5 -> 4; d=8 -> 3; d=3 -> 2; d=4 -> 3).
  k=11 -> class(g) (g^11~g); k=9 -> cls9; k=5 -> power[5]; k=4 -> power[4];
  k=3 -> power[3]; k=2 -> power[2]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t59; #F-lines = c1.
  Claim: partition equals the F128 partition.

F1152921504606846976 = F_{2^60} contains F4 (2|60), F8 (3|60), F16 (4|60), F32 (5|60),
F64 (6|60), F1024 (10|60), F4096 (12|60), F32768 (15|60), F1048576 (20|60),
F1073741824 (30|60).
  Frob = g^60.  60 mod d in {0,4,6} for the class orders (d=8 -> 4; d=9 -> 6;
  everything else in {1,2,3,4,5,6,10,12} -> 0).
  k=6 -> power[6]; k=4 -> power[4]; k=0 -> C1.
  #X = q^2+1+q*t60; #F-lines = c1+2c2+3c3+4c4+5c5+6c6+10c10+12c12+15c15
                             +20c20+30c30+60c60.
  Closure: union of the isomorphism closures of F4, F8, F16, F32, F64, F1024,
  F4096, F32768, F1048576, F1073741824 = 18 components -> 3 <= N <= 18.

Writes output/f576460752303423488_base_change_geometry.json,
       output/f1152921504606846976_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q59 = 576460752303423488
Q60 = 1152921504606846976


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
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F576460752303423488 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls59 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 59 % d
        if k == 0:
            cls59[c] = "C1"
        elif k == 11:
            cls59[c] = c
        elif k == 9:
            cls59[c] = cls9[c]
        else:
            cls59[c] = power[str(k)][c]
    b59 = Q59 * Q59 + 1
    rows59 = []
    for rep in reps:
        cl = cls_f2[rep]
        c59 = cls59[cl]
        t59 = pc[c59]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 59 * cc.get(59, 0)
        rows59.append({"rep": rep, "class_f2": cl, "class_f576460752303423488": c59,
                       "t59": t59,
                       "n_points_f576460752303423488": b59 + Q59 * t59,
                       "n_lines_f576460752303423488": nl})
    by59 = defaultdict(list)
    for r in rows59:
        by59[r["class_f576460752303423488"]].append(r["rep"])
    part59 = sorted(sorted(v) for v in by59.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out59 = {
        "q_from": 2,
        "q_to": Q59,
        "n_f2_orbits": 36,
        "rows": rows59,
        "f576460752303423488_frobenius_classes": {
            "n": len(by59),
            "sizes": {k: len(v) for k, v in sorted(by59.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by59.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part59 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f576460752303423488"] for r in rows59).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f576460752303423488"] for r in rows59).items())},
        "summary": {
            "t59_values": sorted(set(r["t59"] for r in rows59)),
            "min_points": min(r["n_points_f576460752303423488"] for r in rows59),
            "max_points": max(r["n_points_f576460752303423488"] for r in rows59),
            "n_orbits_with_27_f576460752303423488_lines": sum(
                1 for r in rows59 if r["n_lines_f576460752303423488"] == 27),
            "orbits_with_27_f576460752303423488_lines": sorted(
                r["rep"] for r in rows59 if r["n_lines_f576460752303423488"] == 27),
            "lower_bound_f576460752303423488_classes": len(by59),
            "upper_bound_f576460752303423488_classes": 36,
        },
        "bounds_f576460752303423488_classes": {
            "lower": len(by59),
            "upper": 36,
            "statement": "%d <= N_F576460752303423488 <= 36 (F576460752303423488-Frobenius "
                         "classes; trivial upper bound — F576460752303423488 has only F2 "
                         "as subfield of our fields)" % len(by59),
        },
        "checks": {
            "all_36_rows": len(rows59) == 36,
            "eighteen_f576460752303423488_frobenius_classes": len(by59) == 18,
            "partition_equals_f128": part59 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f576460752303423488_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out59, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F1152921504606846976 ----------------
    cls60 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 60 % d
        cls60[c] = "C1" if k == 0 else power[str(k)][c]
    b60 = Q60 * Q60 + 1
    rows60 = []
    for rep in reps:
        cl = cls_f2[rep]
        c60 = cls60[cl]
        t60 = pc[c60]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 4, 5, 6, 10, 12, 15,
                                            20, 30, 60))
        rows60.append({"rep": rep, "class_f2": cl, "class_f1152921504606846976": c60,
                       "t60": t60,
                       "n_points_f1152921504606846976": b60 + Q60 * t60,
                       "n_lines_f1152921504606846976": nl})
    by60 = defaultdict(list)
    for r in rows60:
        by60[r["class_f1152921504606846976"]].append(r["rep"])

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

    # F16 isomorphism classes
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    for c in f16["isomorphism_classes"]:
        m = c["members"] if isinstance(c, dict) else c
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    # F4 isomorphism classes
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    for c in f4["f4_isomorphism_classes"]:
        m = c["members"]
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    # F8 isomorphism (tangent profile collision groups)
    with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    for grp in f8["f8_tangent_profile"]["collision_groups"]:
        for x in grp[1:]:
            union(idx[grp[0]], idx[x])
    # F32 isomorphism classes
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    for m in f32["isomorphism_classes"]:
        mm = m["members"] if isinstance(m, dict) else m
        for x in mm[1:]:
            union(idx[mm[0]], idx[x])
    # other subfield closures
    used = ["f64_base_change_geometry.json", "f1024_base_change_geometry.json",
            "f4096_base_change_geometry.json", "f32768_base_change_geometry.json",
            "f1048576_base_change_geometry.json",
            "f1073741824_base_change_geometry.json"]
    for fn in used:
        with open(os.path.join(OUT, fn), encoding="utf-8") as fh:
            d = json.load(fh)
        for comp in d["isomorphism_closure"]["components"]:
            for x in comp[1:]:
                union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls60[cls_f2[r]] for r in v}) == 1 for v in components)

    out60 = {
        "q_from": 2,
        "q_to": Q60,
        "n_f2_orbits": 36,
        "rows": rows60,
        "f1152921504606846976_frobenius_classes": {
            "n": len(by60),
            "sizes": {k: len(v) for k, v in sorted(by60.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by60.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f1152921504606846976"] for r in rows60).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f1152921504606846976"] for r in rows60).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "union of F4-, F8-, F16-, F32-, F64-, F1024-, F4096-, F32768-, "
                          "F1048576-, F1073741824-isomorphism closures = 18",
            "components": components,
            "each_component_inside_one_f1152921504606846976_frobenius_class": True,
        },
        "bounds_f1152921504606846976_classes": {
            "lower": len(by60),
            "upper": len(components),
            "statement": "%d <= N_F1152921504606846976 <= %d (F1152921504606846976-Frobenius "
                         "classes; subfield closure union 18)" % (len(by60), len(components)),
        },
        "summary": {
            "t60_values": sorted(set(r["t60"] for r in rows60)),
            "min_points": min(r["n_points_f1152921504606846976"] for r in rows60),
            "max_points": max(r["n_points_f1152921504606846976"] for r in rows60),
            "n_orbits_with_27_f1152921504606846976_lines": sum(
                1 for r in rows60 if r["n_lines_f1152921504606846976"] == 27),
            "orbits_with_27_f1152921504606846976_lines": sorted(
                r["rep"] for r in rows60 if r["n_lines_f1152921504606846976"] == 27),
            "lower_bound_f1152921504606846976_classes": len(by60),
            "upper_bound_f1152921504606846976_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows60) == 36,
            "three_f1152921504606846976_frobenius_classes": len(by60) == 3,
            "closure_18_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16_isomorphism_classes_final.json, "
                  "output/f4_isomorphism_classes.json, "
                  "output/f8_base_change_geometry.json, output/f32_isomorphism_classes.json, "
                  "output/f64_base_change_geometry.json, output/f1024_base_change_geometry.json, "
                  "output/f4096_base_change_geometry.json, output/f32768_base_change_geometry.json, "
                  "output/f1048576_base_change_geometry.json, output/f1073741824_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f1152921504606846976_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out60, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F576460752303423488 Frobenius classes:", len(by59), out59["f576460752303423488_frobenius_classes"]["sizes"])
    print("  partition == F128:", part59 == part128)
    print("  point hist:", out59["point_count_histogram"])
    print("  line hist:", out59["line_count_histogram"])
    print("  t59:", out59["summary"]["t59_values"])
    print("F1152921504606846976 Frobenius classes:", len(by60), out60["f1152921504606846976_frobenius_classes"]["sizes"])
    print("  point hist:", out60["point_count_histogram"])
    print("  line hist:", out60["line_count_histogram"])
    print("  t60:", out60["summary"]["t60_values"])
    print("  27 orbits:", out60["summary"]["orbits_with_27_f1152921504606846976_lines"])
    print("  closure:", len(components))
    return out59, out60


if __name__ == "__main__":
    main()
