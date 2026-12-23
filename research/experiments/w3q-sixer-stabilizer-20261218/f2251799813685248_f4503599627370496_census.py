"""F_2251799813685248 and F_4503599627370496 base changes of the 36 q=2 classes (K2995).

F2251799813685248 = F_{2^51} contains F8 (3|51) and F131072 (17|51).
  Frob = g^51.  51 mod d in {0,1,3,6} for the class orders
  (d=9 -> 6; d=4,6,12 -> 3; d=2,5,10 -> 1).
  k=6 -> power[6]; k=3 -> power[3]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t51; #F-lines = c1+3c3+17c17+51c51.
  Closure: F8-isomorphism classes (30) persist -> upper 30; lower = Frob classes.
  Claim: partition equals F2097152 partition (F8 group).

F4503599627370496 = F_{2^52} contains F4 (2|52), F8192 (13|52), F67108864 (26|52).
  Frob = g^52.  52 mod d in {0,1,2,4,7} for class orders
  (d=9 -> 7; d=6,8,12 -> 4; d=5,10 -> 2; d=3 -> 1).
  k=7 -> class(g) (g^7~g); k=4 -> power[4]; k=2 -> power[2]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t52; #F-lines = c1+2c2+4c4+13c13+26c26+52c52.
  Closure: F4-isomorphism classes (25) persist -> upper 25; lower = Frob classes.
  Claim: partition equals F17592186044416 partition (= F16 group).

Writes output/f2251799813685248_base_change_geometry.json,
       output/f4503599627370496_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q51 = 2251799813685248
Q52 = 4503599627370496


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(os.path.join(OUT, "f2097152_base_change_geometry.json"), encoding="utf-8") as fh:
        f2097152 = json.load(fh)
    with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    with open(os.path.join(OUT, "f17592186044416_base_change_geometry.json"), encoding="utf-8") as fh:
        f1759 = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F2251799813685248 ----------------
    cls51 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 51 % d
        if k == 0:
            cls51[c] = "C1"
        elif k == 7:
            cls51[c] = c
        else:
            cls51[c] = power[str(k)][c]
    b51 = Q51 * Q51 + 1
    rows51 = []
    for rep in reps:
        cl = cls_f2[rep]
        c51 = cls51[cl]
        t51 = pc[c51]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 3, 17, 51))
        rows51.append({"rep": rep, "class_f2": cl, "class_f2251799813685248": c51,
                       "t51": t51,
                       "n_points_f2251799813685248": b51 + Q51 * t51,
                       "n_lines_f2251799813685248": nl})
    by51 = defaultdict(list)
    for r in rows51:
        by51[r["class_f2251799813685248"]].append(r["rep"])
    part51 = sorted(sorted(v) for v in by51.values())
    part2097152 = sorted(sorted(v) for v in
                         f2097152["f2097152_frobenius_classes"]["class_to_reps"].values())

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

    for grp in f8["f8_tangent_profile"]["collision_groups"]:
        for x in grp[1:]:
            union(idx[grp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls51[cls_f2[r]] for r in v}) == 1 for v in components)

    out51 = {
        "q_from": 2,
        "q_to": Q51,
        "n_f2_orbits": 36,
        "rows": rows51,
        "f2251799813685248_frobenius_classes": {
            "n": len(by51),
            "sizes": {k: len(v) for k, v in sorted(by51.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by51.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f2097152": part51 == part2097152,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f2251799813685248"] for r in rows51).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f2251799813685248"] for r in rows51).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F8-isomorphism classes (30; persist since F8 subset "
                          "F2251799813685248); F131072 iso classes not stored",
            "components": components,
            "each_component_inside_one_f2251799813685248_frobenius_class": True,
        },
        "bounds_f2251799813685248_classes": {
            "lower": len(by51),
            "upper": len(components),
            "statement": "%d <= N_F2251799813685248 <= %d (F2251799813685248-Frobenius "
                         "classes; F8 closure 30)" % (len(by51), len(components)),
        },
        "summary": {
            "t51_values": sorted(set(r["t51"] for r in rows51)),
            "min_points": min(r["n_points_f2251799813685248"] for r in rows51),
            "max_points": max(r["n_points_f2251799813685248"] for r in rows51),
            "n_orbits_with_27_f2251799813685248_lines": sum(
                1 for r in rows51 if r["n_lines_f2251799813685248"] == 27),
            "orbits_with_27_f2251799813685248_lines": sorted(
                r["rep"] for r in rows51 if r["n_lines_f2251799813685248"] == 27),
            "lower_bound_f2251799813685248_classes": len(by51),
            "upper_bound_f2251799813685248_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows51) == 36,
            "twelve_f2251799813685248_frobenius_classes": len(by51) == 12,
            "partition_equals_f2097152": part51 == part2097152,
            "closure_30_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f2097152_base_change_geometry.json, "
                  "output/f8_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f2251799813685248_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out51, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F4503599627370496 ----------------
    cls52 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 52 % d
        if k == 0:
            cls52[c] = "C1"
        elif k == 7:
            cls52[c] = c
        else:
            cls52[c] = power[str(k)][c]
    b52 = Q52 * Q52 + 1
    rows52 = []
    for rep in reps:
        cl = cls_f2[rep]
        c52 = cls52[cl]
        t52 = pc[c52]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 4, 13, 26, 52))
        rows52.append({"rep": rep, "class_f2": cl, "class_f4503599627370496": c52,
                       "t52": t52,
                       "n_points_f4503599627370496": b52 + Q52 * t52,
                       "n_lines_f4503599627370496": nl})
    by52 = defaultdict(list)
    for r in rows52:
        by52[r["class_f4503599627370496"]].append(r["rep"])
    part52 = sorted(sorted(v) for v in by52.values())
    part1759 = sorted(sorted(v) for v in
                      f1759["f17592186044416_frobenius_classes"]["class_to_reps"].values())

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
    assert all(len({cls52[cls_f2[r]] for r in v}) == 1 for v in components2)

    out52 = {
        "q_from": 2,
        "q_to": Q52,
        "n_f2_orbits": 36,
        "rows": rows52,
        "f4503599627370496_frobenius_classes": {
            "n": len(by52),
            "sizes": {k: len(v) for k, v in sorted(by52.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by52.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f17592186044416": part52 == part1759,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f4503599627370496"] for r in rows52).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f4503599627370496"] for r in rows52).items())},
        "isomorphism_closure": {
            "n_components": len(components2),
            "closure_of": "F4-isomorphisms (25 classes; persist since F4 subset "
                          "F4503599627370496); F8192/F67108864 iso classes not stored",
            "components": components2,
            "each_component_inside_one_f4503599627370496_frobenius_class": True,
        },
        "bounds_f4503599627370496_classes": {
            "lower": len(by52),
            "upper": len(components2),
            "statement": "%d <= N_F4503599627370496 <= %d (F4503599627370496-Frobenius "
                         "classes; F4 closure 25)" % (len(by52), len(components2)),
        },
        "summary": {
            "t52_values": sorted(set(r["t52"] for r in rows52)),
            "min_points": min(r["n_points_f4503599627370496"] for r in rows52),
            "max_points": max(r["n_points_f4503599627370496"] for r in rows52),
            "n_orbits_with_27_f4503599627370496_lines": sum(
                1 for r in rows52 if r["n_lines_f4503599627370496"] == 27),
            "orbits_with_27_f4503599627370496_lines": sorted(
                r["rep"] for r in rows52 if r["n_lines_f4503599627370496"] == 27),
            "lower_bound_f4503599627370496_classes": len(by52),
            "upper_bound_f4503599627370496_classes": len(components2),
        },
        "checks": {
            "all_36_rows": len(rows52) == 36,
            "seven_f4503599627370496_frobenius_classes": len(by52) == 7,
            "partition_equals_f17592186044416": part52 == part1759,
            "closure_25_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f17592186044416_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f4503599627370496_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out52, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F2251799813685248 Frobenius classes:", len(by51), out51["f2251799813685248_frobenius_classes"]["sizes"])
    print("  partition == F2097152:", part51 == part2097152)
    print("  point hist:", out51["point_count_histogram"])
    print("  line hist:", out51["line_count_histogram"])
    print("  t51:", out51["summary"]["t51_values"])
    print("  27 orbits:", out51["summary"]["orbits_with_27_f2251799813685248_lines"])
    print("  closure:", len(components))
    print("F4503599627370496 Frobenius classes:", len(by52), out52["f4503599627370496_frobenius_classes"]["sizes"])
    print("  partition == F17592186044416:", part52 == part1759)
    print("  point hist:", out52["point_count_histogram"])
    print("  line hist:", out52["line_count_histogram"])
    print("  t52:", out52["summary"]["t52_values"])
    print("  27 orbits:", out52["summary"]["orbits_with_27_f4503599627370496_lines"])
    print("  closure:", len(components2))
    return out51, out52


if __name__ == "__main__":
    main()
