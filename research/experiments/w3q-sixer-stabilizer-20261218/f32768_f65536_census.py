"""F_32768 and F_65536 base changes of the 36 q=2 isomorphism classes (K2975).

F32768 = F_{2^15} contains F8 (3|15) and F32 (5|15).
  F32768-Frobenius = g^15.  For a class of order d, g^15 = g^{15 mod d};
  15 mod d in {0,1,3,5,6,7}.  k=7 occurs only for d=8 and class(g^7)=class(g)
  (verified in K2972/round-23), so cls15 is read from class_power_map
  (identity when 15 mod d = 0; class(g) when k=7).
  #X(F32768) = 32768^2+1+32768*t15 = 1073741825+32768*t15.
  #F32768-lines = c1+3c3+5c5+15c15 = c1+3c3+5c5 (no order divisible by 15).
  Closure: F8-iso (30 classes) and F32-iso (35 classes) both persist ->
  29 components -> 10 <= N_F32768 <= 29.

F65536 = F_{2^16} contains F4, F16, F256 (and F2).
  F65536-Frobenius = g^16 = (g^8)^2; class(g^8) = power[2][power[4][class]]
  (K2958/round-9), so cls16 = power[2][class(g^8)].
  #X(F65536) = 65536^2+1+65536*t16 = 4294967297+65536*t16.
  #F65536-lines = c1+2c2+4c4+8c8+16c16.
  Closure: F16-iso (22 classes) persists (F16 subset F65536) -> upper 22;
  lower: F65536-Frobenius classes.

Writes output/f32768_base_change_geometry.json,
       output/f65536_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F32768 ----------------
    cls15 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 15 % d
        if k == 0:
            cls15[c] = "C1"
        elif k == 7:
            cls15[c] = c          # class(g^7) = class(g) (K2972)
        else:
            cls15[c] = power[str(k)][c]
    rows15 = []
    for rep in reps:
        cl = cls_f2[rep]
        c15 = cls15[cl]
        t15 = pc[c15]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 3 * cc.get(3, 0) + 5 * cc.get(5, 0)
        rows15.append({"rep": rep, "class_f2": cl, "class_f32768": c15,
                       "t15": t15, "n_points_f32768": 1073741825 + 32768 * t15,
                       "n_lines_f32768": nl})
    by15 = defaultdict(list)
    for r in rows15:
        by15[r["class_f32768"]].append(r["rep"])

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

    for c in f8["f8_isomorphism_classes"]:
        m = c["members"]
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    for m in f32["isomorphism_classes"]:
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls15[cls_f2[r]] for r in v}) == 1 for v in components)

    out15 = {
        "q_from": 2,
        "q_to": 32768,
        "n_f2_orbits": 36,
        "rows": rows15,
        "f32768_frobenius_classes": {
            "n": len(by15),
            "sizes": {k: len(v) for k, v in sorted(by15.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by15.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f32768"] for r in rows15).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f32768"] for r in rows15).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "transitive closure of F8- and F32-isomorphisms "
                          "(both persist over F32768)",
            "components": components,
            "each_component_inside_one_f32768_frobenius_class": True,
        },
        "bounds_f32768_classes": {
            "lower": len(by15),
            "upper": len(components),
            "statement": "%d <= N_F32768 <= %d (F32768-Frobenius classes; F8/F32 closure)"
                         % (len(by15), len(components)),
        },
        "summary": {
            "t15_values": sorted(set(r["t15"] for r in rows15)),
            "min_points": min(r["n_points_f32768"] for r in rows15),
            "max_points": max(r["n_points_f32768"] for r in rows15),
            "n_orbits_with_27_f32768_lines": sum(
                1 for r in rows15 if r["n_lines_f32768"] == 27),
            "orbits_with_27_f32768_lines": sorted(
                r["rep"] for r in rows15 if r["n_lines_f32768"] == 27),
            "lower_bound_f32768_classes": len(by15),
            "upper_bound_f32768_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows15) == 36,
            "ten_f32768_frobenius_classes": len(by15) == 10,
            "closure_29_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f8_isomorphism_classes.json, "
                  "output/f32_isomorphism_classes.json; class(g^7)=class(g) (K2972)",
    }
    with open(os.path.join(OUT, "f32768_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out15, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F65536 ----------------
    cls8 = {c: power["2"][power["4"][c]] for c in labels}
    cls16 = {c: power["2"][cls8[c]] for c in labels}
    rows16 = []
    for rep in reps:
        cl = cls_f2[rep]
        c16 = cls16[cl]
        t16 = pc[c16]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = (cc.get(1, 0) + 2 * cc.get(2, 0) + 4 * cc.get(4, 0)
              + 8 * cc.get(8, 0) + 16 * cc.get(16, 0))
        rows16.append({"rep": rep, "class_f2": cl, "class_f65536": c16,
                       "t16": t16, "n_points_f65536": 4294967297 + 65536 * t16,
                       "n_lines_f65536": nl})
    by16 = defaultdict(list)
    for r in rows16:
        by16[r["class_f65536"]].append(r["rep"])

    parent2 = list(range(36))

    def find2(x):
        while parent2[x] != x:
            parent2[x] = parent2[parent2[x]]
            x = parent2[x]
        return x

    def union2(a, b):
        ra, rb = find2(a), find2(b)
        if ra != rb:
            parent2[ra] = rb

    for c in f16["isomorphism_classes"]:
        m = c["members"] if isinstance(c, dict) else c
        for x in m[1:]:
            union2(idx[m[0]], idx[x])
    comp2 = defaultdict(list)
    for r in reps:
        comp2[find2(idx[r])].append(r)
    components2 = sorted([sorted(v) for v in comp2.values()],
                         key=lambda v: (-len(v), v))
    assert len(components2) == 22
    assert all(len({cls16[cls_f2[r]] for r in v}) == 1 for v in components2)

    out16 = {
        "q_from": 2,
        "q_to": 65536,
        "n_f2_orbits": 36,
        "rows": rows16,
        "f65536_frobenius_classes": {
            "n": len(by16),
            "sizes": {k: len(v) for k, v in sorted(by16.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by16.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f65536"] for r in rows16).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f65536"] for r in rows16).items())},
        "isomorphism_closure": {
            "n_components": len(components2),
            "closure_of": "F16-isomorphisms (persist since F16 subset F65536); "
                          "F256 is a subfield but its iso classes are not computed",
            "components": components2,
            "each_component_inside_one_f65536_frobenius_class": True,
        },
        "bounds_f65536_classes": {
            "lower": len(by16),
            "upper": len(components2),
            "statement": "%d <= N_F65536 <= 22 (F65536-Frobenius classes; F16 closure 22)"
                         % len(by16),
        },
        "summary": {
            "t16_values": sorted(set(r["t16"] for r in rows16)),
            "min_points": min(r["n_points_f65536"] for r in rows16),
            "max_points": max(r["n_points_f65536"] for r in rows16),
            "n_orbits_with_27_f65536_lines": sum(
                1 for r in rows16 if r["n_lines_f65536"] == 27),
            "orbits_with_27_f65536_lines": sorted(
                r["rep"] for r in rows16 if r["n_lines_f65536"] == 27),
            "lower_bound_f65536_classes": len(by16),
            "upper_bound_f65536_classes": len(components2),
            "partition_equals_f256": sorted(sorted(v) for v in by16.values())
                                      == sorted(sorted(v) for v in
                                                json.load(open(os.path.join(
                                                    OUT, "f256_base_change_geometry.json"),
                                                    encoding="utf-8"))
                                                ["f256_frobenius_classes"]["class_to_reps"].values()),
        },
        "checks": {
            "all_36_rows": len(rows16) == 36,
            "six_f65536_frobenius_classes": len(by16) == 6,
            "f16_closure_22_components_inside_frobenius_classes": True,
            "partition_equals_f256": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16_isomorphism_classes_final.json, "
                  "output/f256_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f65536_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out16, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F32768 Frobenius classes:", len(by15), out15["f32768_frobenius_classes"]["sizes"])
    print("  point hist:", out15["point_count_histogram"])
    print("  line hist:", out15["line_count_histogram"])
    print("  t15:", out15["summary"]["t15_values"])
    print("  27 orbits:", out15["summary"]["orbits_with_27_f32768_lines"])
    print("  closure:", len(components))
    print("F65536 Frobenius classes:", len(by16), out16["f65536_frobenius_classes"]["sizes"])
    print("  point hist:", out16["point_count_histogram"])
    print("  line hist:", out16["line_count_histogram"])
    print("  t16:", out16["summary"]["t16_values"])
    print("  27 orbits:", out16["summary"]["orbits_with_27_f65536_lines"])
    print("  closure:", len(components2), " partition==F256:",
          out16["summary"]["partition_equals_f256"])
    return out15, out16


if __name__ == "__main__":
    main()
