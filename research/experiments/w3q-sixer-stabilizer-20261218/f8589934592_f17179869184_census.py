"""F_8589934592 and F_17179869184 base changes of the 36 q=2 isomorphism classes (K2985).

F8589934592 = F_{2^33} contains F8 (3|33) and F2048 (11|33).
  F8589934592-Frobenius = g^33.  33 mod d in {0,1,3,6,9} for the class orders
  (d=12 -> 9; d=9 -> 6; d=5,6,10 -> 3; d=2,4,8 -> 1).
  k=9 -> class(g^9) = power[3][power[3][c]] (K2967); k=6 -> power[6];
  k=3 -> power[3]; k=1 -> c; k=0 -> C1.
  #X(F8589934592) = 8589934592^2+1+8589934592*t33
                    = 73786976294838206465+8589934592*t33.
  #F8589934592-lines = c1+3c3+11c11+33c33.
  Closure: F8-iso (30 classes) persists -> upper 30; lower = Frob classes.
  Claim: partition equals F2097152 partition (group {F8,F2097152,F8589934592}).

F17179869184 = F_{2^34} contains F4 (2|34) and F131072 (17|34).
  F17179869184-Frobenius = g^34 = (g^17)^2; class(g^17) = class(g) (K2976), so
  cls34 = power[2][class] (= g^2 class, F4 square class).
  #X(F17179869184) = 17179869184^2+1+17179869184*t34
                     = 295147905179352825857+17179869184*t34.
  #F17179869184-lines = c1+2c2+17c17+34c34.
  Closure: F4-iso (25 classes) persists -> upper 25; lower = Frob classes.
  Claim: partition equals F4/F16384 partition.

Writes output/f8589934592_base_change_geometry.json,
       output/f17179869184_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f2097152_base_change_geometry.json"), encoding="utf-8") as fh:
        f2097152 = json.load(fh)
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), encoding="utf-8") as fh:
        f16384 = json.load(fh)
    with open(os.path.join(OUT, "f8_isomorphism_classes.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F8589934592 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls33 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 33 % d
        if k == 0:
            cls33[c] = "C1"
        elif k == 9:
            cls33[c] = cls9[c]
        else:
            cls33[c] = power[str(k)][c]
    rows33 = []
    for rep in reps:
        cl = cls_f2[rep]
        c33 = cls33[cl]
        t33 = pc[c33]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 3, 11, 33))
        rows33.append({"rep": rep, "class_f2": cl, "class_f8589934592": c33,
                       "t33": t33,
                       "n_points_f8589934592": 73786976294838206465 + 8589934592 * t33,
                       "n_lines_f8589934592": nl})
    by33 = defaultdict(list)
    for r in rows33:
        by33[r["class_f8589934592"]].append(r["rep"])
    part33 = sorted(sorted(v) for v in by33.values())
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

    for c in f8["f8_isomorphism_classes"]:
        m = c["members"]
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls33[cls_f2[r]] for r in v}) == 1 for v in components)

    out33 = {
        "q_from": 2,
        "q_to": 8589934592,
        "n_f2_orbits": 36,
        "rows": rows33,
        "f8589934592_frobenius_classes": {
            "n": len(by33),
            "sizes": {k: len(v) for k, v in sorted(by33.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by33.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f2097152": part33 == part2097152,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f8589934592"] for r in rows33).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f8589934592"] for r in rows33).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F8-isomorphisms (30 classes; persist since F8 subset "
                          "F8589934592); F2048 iso classes are not computed",
            "components": components,
            "each_component_inside_one_f8589934592_frobenius_class": True,
        },
        "bounds_f8589934592_classes": {
            "lower": len(by33),
            "upper": len(components),
            "statement": "%d <= N_F8589934592 <= %d (F8589934592-Frobenius classes; "
                         "F8 closure 30)" % (len(by33), len(components)),
        },
        "summary": {
            "t33_values": sorted(set(r["t33"] for r in rows33)),
            "min_points": min(r["n_points_f8589934592"] for r in rows33),
            "max_points": max(r["n_points_f8589934592"] for r in rows33),
            "n_orbits_with_27_f8589934592_lines": sum(
                1 for r in rows33 if r["n_lines_f8589934592"] == 27),
            "orbits_with_27_f8589934592_lines": sorted(
                r["rep"] for r in rows33 if r["n_lines_f8589934592"] == 27),
            "lower_bound_f8589934592_classes": len(by33),
            "upper_bound_f8589934592_classes": len(components),
            "partition_equals_f2097152": part33 == part2097152,
        },
        "checks": {
            "all_36_rows": len(rows33) == 36,
            "twelve_f8589934592_frobenius_classes": len(by33) == 12,
            "partition_equals_f2097152": part33 == part2097152,
            "closure_30_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f2097152_base_change_geometry.json, "
                  "output/f8_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f8589934592_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out33, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F17179869184 ----------------
    cls34 = {c: power["2"][c] for c in labels}
    rows34 = []
    for rep in reps:
        cl = cls_f2[rep]
        c34 = cls34[cl]
        t34 = pc[c34]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 17, 34))
        rows34.append({"rep": rep, "class_f2": cl, "class_f17179869184": c34,
                       "t34": t34,
                       "n_points_f17179869184": 295147905179352825857 + 17179869184 * t34,
                       "n_lines_f17179869184": nl})
    by34 = defaultdict(list)
    for r in rows34:
        by34[r["class_f17179869184"]].append(r["rep"])
    part34 = sorted(sorted(v) for v in by34.values())
    part16384 = sorted(sorted(v) for v in
                       f16384["f16384_frobenius_classes"]["class_to_reps"].values())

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
    assert all(len({cls34[cls_f2[r]] for r in v}) == 1 for v in components2)

    out34 = {
        "q_from": 2,
        "q_to": 17179869184,
        "n_f2_orbits": 36,
        "rows": rows34,
        "f17179869184_frobenius_classes": {
            "n": len(by34),
            "sizes": {k: len(v) for k, v in sorted(by34.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by34.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f16384": part34 == part16384,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f17179869184"] for r in rows34).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f17179869184"] for r in rows34).items())},
        "isomorphism_closure": {
            "n_components": len(components2),
            "closure_of": "F4-isomorphisms (25 classes; persist since F4 subset "
                          "F17179869184); F131072 iso classes are not computed",
            "components": components2,
            "each_component_inside_one_f17179869184_frobenius_class": True,
        },
        "bounds_f17179869184_classes": {
            "lower": len(by34),
            "upper": len(components2),
            "statement": "%d <= N_F17179869184 <= %d (F17179869184-Frobenius classes; "
                         "F4 closure 25)" % (len(by34), len(components2)),
        },
        "summary": {
            "t34_values": sorted(set(r["t34"] for r in rows34)),
            "min_points": min(r["n_points_f17179869184"] for r in rows34),
            "max_points": max(r["n_points_f17179869184"] for r in rows34),
            "n_orbits_with_27_f17179869184_lines": sum(
                1 for r in rows34 if r["n_lines_f17179869184"] == 27),
            "orbits_with_27_f17179869184_lines": sorted(
                r["rep"] for r in rows34 if r["n_lines_f17179869184"] == 27),
            "lower_bound_f17179869184_classes": len(by34),
            "upper_bound_f17179869184_classes": len(components2),
            "partition_equals_f16384": part34 == part16384,
        },
        "checks": {
            "all_36_rows": len(rows34) == 36,
            "ten_f17179869184_frobenius_classes": len(by34) == 10,
            "partition_equals_f16384": part34 == part16384,
            "f4_closure_25_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16384_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f17179869184_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out34, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F8589934592 Frobenius classes:", len(by33), out33["f8589934592_frobenius_classes"]["sizes"])
    print("  partition == F2097152:", part33 == part2097152)
    print("  point hist:", out33["point_count_histogram"])
    print("  line hist:", out33["line_count_histogram"])
    print("  t33:", out33["summary"]["t33_values"])
    print("  27 orbits:", out33["summary"]["orbits_with_27_f8589934592_lines"])
    print("  closure:", len(components))
    print("F17179869184 Frobenius classes:", len(by34), out34["f17179869184_frobenius_classes"]["sizes"])
    print("  partition == F16384:", part34 == part16384)
    print("  point hist:", out34["point_count_histogram"])
    print("  line hist:", out34["line_count_histogram"])
    print("  t34:", out34["summary"]["t34_values"])
    print("  27 orbits:", out34["summary"]["orbits_with_27_f17179869184_lines"])
    print("  closure:", len(components2))
    return out33, out34


if __name__ == "__main__":
    main()
