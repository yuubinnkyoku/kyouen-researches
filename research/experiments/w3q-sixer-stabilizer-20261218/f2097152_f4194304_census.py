"""F_2097152 and F_4194304 base changes of the 36 q=2 isomorphism classes (K2979).

F2097152 = F_{2^21} contains F8 (3|21) and F128 (7|21).
  F2097152-Frobenius = g^21.  21 mod d in {0,1,3,5,9} for the class orders
  (d=12 -> 9, d=8 -> 5, d=6 -> 3, d=9 -> 3, d=4 -> 1, ...).
  k=9 -> class(g^9) = power[3][power[3][c]] (K2967); k=5 -> power[5];
  k=3 -> power[3]; k=1 -> c; k=0 -> C1.
  #X(F2097152) = 2097152^2+1+2097152*t21 = 4398046511105+2097152*t21.
  #F2097152-lines = c1+3c3+7c7+21c21.
  Closure: F8-iso (30 classes) persists -> upper 30 (F128-iso unknown);
  lower = Frob classes.

F4194304 = F_{2^22} contains F4 (2|22) and F2048 (11|22).
  F4194304-Frobenius = g^22 = (g^11)^2; class(g^11) = class(g) (K2972), so
  cls22 = power[2][class] (= class(g^2), the F4 square class).
  #X(F4194304) = 4194304^2+1+4194304*t22 = 17592186044417+4194304*t22.
  #F4194304-lines = c1+2c2+11c11+22c22.
  Closure: F4-iso (25 classes persists) -> upper 25; lower = Frob classes.
  Claim: partition equals F4/F16384 partition.

Writes output/f2097152_base_change_geometry.json,
       output/f4194304_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), encoding="utf-8") as fh:
        f16384 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F2097152 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls21 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 21 % d
        if k == 0:
            cls21[c] = "C1"
        elif k == 9:
            cls21[c] = cls9[c]
        else:
            cls21[c] = power[str(k)][c]
    rows21 = []
    for rep in reps:
        cl = cls_f2[rep]
        c21 = cls21[cl]
        t21 = pc[c21]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 3, 7, 21))
        rows21.append({"rep": rep, "class_f2": cl, "class_f2097152": c21,
                       "t21": t21,
                       "n_points_f2097152": 4398046511105 + 2097152 * t21,
                       "n_lines_f2097152": nl})
    by21 = defaultdict(list)
    for r in rows21:
        by21[r["class_f2097152"]].append(r["rep"])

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
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls21[cls_f2[r]] for r in v}) == 1 for v in components)

    out21 = {
        "q_from": 2,
        "q_to": 2097152,
        "n_f2_orbits": 36,
        "rows": rows21,
        "f2097152_frobenius_classes": {
            "n": len(by21),
            "sizes": {k: len(v) for k, v in sorted(by21.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by21.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f2097152"] for r in rows21).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f2097152"] for r in rows21).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F8-isomorphisms (persist since F8 subset F2097152); "
                          "F128 also subset but its iso classes are not computed",
            "components": components,
            "each_component_inside_one_f2097152_frobenius_class": True,
        },
        "bounds_f2097152_classes": {
            "lower": len(by21),
            "upper": len(components),
            "statement": "%d <= N_F2097152 <= %d (F2097152-Frobenius classes; "
                         "F8 closure)" % (len(by21), len(components)),
        },
        "summary": {
            "t21_values": sorted(set(r["t21"] for r in rows21)),
            "min_points": min(r["n_points_f2097152"] for r in rows21),
            "max_points": max(r["n_points_f2097152"] for r in rows21),
            "n_orbits_with_27_f2097152_lines": sum(
                1 for r in rows21 if r["n_lines_f2097152"] == 27),
            "orbits_with_27_f2097152_lines": sorted(
                r["rep"] for r in rows21 if r["n_lines_f2097152"] == 27),
            "lower_bound_f2097152_classes": len(by21),
            "upper_bound_f2097152_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows21) == 36,
            "twelve_f2097152_frobenius_classes": len(by21) == 12,
            "closure_30_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f8_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f2097152_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out21, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F4194304 ----------------
    cls22 = {c: power["2"][c] for c in labels}
    rows22 = []
    for rep in reps:
        cl = cls_f2[rep]
        c22 = cls22[cl]
        t22 = pc[c22]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 11, 22))
        rows22.append({"rep": rep, "class_f2": cl, "class_f4194304": c22,
                       "t22": t22,
                       "n_points_f4194304": 17592186044417 + 4194304 * t22,
                       "n_lines_f4194304": nl})
    by22 = defaultdict(list)
    for r in rows22:
        by22[r["class_f4194304"]].append(r["rep"])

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

    for c in f4["f4_isomorphism_classes"]:
        m = c["members"]
        for x in m[1:]:
            union2(idx[m[0]], idx[x])
    comp2 = defaultdict(list)
    for r in reps:
        comp2[find2(idx[r])].append(r)
    components2 = sorted([sorted(v) for v in comp2.values()],
                         key=lambda v: (-len(v), v))
    assert all(len({cls22[cls_f2[r]] for r in v}) == 1 for v in components2)
    part22 = sorted(sorted(v) for v in by22.values())
    part16384 = sorted(sorted(v) for v in
                       f16384["f16384_frobenius_classes"]["class_to_reps"].values())

    out22 = {
        "q_from": 2,
        "q_to": 4194304,
        "n_f2_orbits": 36,
        "rows": rows22,
        "f4194304_frobenius_classes": {
            "n": len(by22),
            "sizes": {k: len(v) for k, v in sorted(by22.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by22.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f16384": part22 == part16384,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f4194304"] for r in rows22).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f4194304"] for r in rows22).items())},
        "isomorphism_closure": {
            "n_components": len(components2),
            "closure_of": "F4-isomorphisms (persist since F4 subset F4194304); "
                          "F2048 also subset but its iso classes are not computed",
            "components": components2,
            "each_component_inside_one_f4194304_frobenius_class": True,
        },
        "bounds_f4194304_classes": {
            "lower": len(by22),
            "upper": len(components2),
            "statement": "%d <= N_F4194304 <= %d (F4194304-Frobenius classes; "
                         "F4 closure)" % (len(by22), len(components2)),
        },
        "summary": {
            "t22_values": sorted(set(r["t22"] for r in rows22)),
            "min_points": min(r["n_points_f4194304"] for r in rows22),
            "max_points": max(r["n_points_f4194304"] for r in rows22),
            "n_orbits_with_27_f4194304_lines": sum(
                1 for r in rows22 if r["n_lines_f4194304"] == 27),
            "orbits_with_27_f4194304_lines": sorted(
                r["rep"] for r in rows22 if r["n_lines_f4194304"] == 27),
            "lower_bound_f4194304_classes": len(by22),
            "upper_bound_f4194304_classes": len(components2),
            "partition_equals_f16384": part22 == part16384,
        },
        "checks": {
            "all_36_rows": len(rows22) == 36,
            "ten_f4194304_frobenius_classes": len(by22) == 10,
            "partition_equals_f16384": part22 == part16384,
            "f4_closure_25_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4_isomorphism_classes.json, "
                  "output/f16384_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f4194304_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out22, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F2097152 Frobenius classes:", len(by21), out21["f2097152_frobenius_classes"]["sizes"])
    print("  point hist:", out21["point_count_histogram"])
    print("  line hist:", out21["line_count_histogram"])
    print("  t21:", out21["summary"]["t21_values"])
    print("  27 orbits:", out21["summary"]["orbits_with_27_f2097152_lines"])
    print("  closure:", len(components))
    print("F4194304 Frobenius classes:", len(by22), out22["f4194304_frobenius_classes"]["sizes"])
    print("  point hist:", out22["point_count_histogram"])
    print("  line hist:", out22["line_count_histogram"])
    print("  t22:", out22["summary"]["t22_values"])
    print("  27 orbits:", out22["summary"]["orbits_with_27_f4194304_lines"])
    print("  closure:", len(components2), " partition==F16384:",
          out22["summary"]["partition_equals_f16384"])
    return out21, out22


if __name__ == "__main__":
    main()
