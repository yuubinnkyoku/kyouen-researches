"""F_144115188075855872 and F_288230376151711744 base changes of the 36 q=2 classes (K2998).

F144115188075855872 = F_{2^57} contains F8 (3|57) and F524288 (19|57).
  Frob = g^57.  57 mod d in {0,1,2,3,7,9} for class orders
  (d=12 -> 9; d=10 -> 7; d=6,9 -> 3; d=5 -> 2; d=4,8 -> 1).
  k=9 -> class(g^9)=power[3][power[3][c]]; k=7 -> class(g) (g^7~g);
  k=3 -> power[3]; k=2 -> power[2]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t57; #F-lines = c1+3c3+19c19+57c57.
  Closure: F8-isomorphism classes (30) persist -> upper 30; lower = Frob classes.
  Claim: partition equals F2097152 partition (F8 group).

F288230376151711744 = F_{2^58} contains F4 (2|58) and F536870912 (29|58).
  Frob = g^58 = (g^29)^2; class(g^29)=class(g) (K2983) -> cls58=power[2].
  #X = q^2+1+q*t58; #F-lines = c1+2c2+29c29+58c58.
  Closure: F4-isomorphism classes (25) persist -> upper 25; lower = Frob classes.
  Claim: partition equals F16384 partition (F4 group).

Writes output/f144115188075855872_base_change_geometry.json,
       output/f288230376151711744_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q57 = 144115188075855872
Q58 = 288230376151711744


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(os.path.join(OUT, "f2097152_base_change_geometry.json"), encoding="utf-8") as fh:
        f2097 = json.load(fh)
    with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), encoding="utf-8") as fh:
        f16384 = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F144115188075855872 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls57 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 57 % d
        if k == 0:
            cls57[c] = "C1"
        elif k == 9:
            cls57[c] = cls9[c]
        elif k == 7:
            cls57[c] = c
        else:
            cls57[c] = power[str(k)][c]
    b57 = Q57 * Q57 + 1
    rows57 = []
    for rep in reps:
        cl = cls_f2[rep]
        c57 = cls57[cl]
        t57 = pc[c57]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 3, 19, 57))
        rows57.append({"rep": rep, "class_f2": cl, "class_f144115188075855872": c57,
                       "t57": t57,
                       "n_points_f144115188075855872": b57 + Q57 * t57,
                       "n_lines_f144115188075855872": nl})
    by57 = defaultdict(list)
    for r in rows57:
        by57[r["class_f144115188075855872"]].append(r["rep"])
    part57 = sorted(sorted(v) for v in by57.values())
    part2097 = sorted(sorted(v) for v in
                      f2097["f2097152_frobenius_classes"]["class_to_reps"].values())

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
    assert all(len({cls57[cls_f2[r]] for r in v}) == 1 for v in components)

    out57 = {
        "q_from": 2,
        "q_to": Q57,
        "n_f2_orbits": 36,
        "rows": rows57,
        "f144115188075855872_frobenius_classes": {
            "n": len(by57),
            "sizes": {k: len(v) for k, v in sorted(by57.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by57.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f2097152": part57 == part2097,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f144115188075855872"] for r in rows57).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f144115188075855872"] for r in rows57).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F8-isomorphism classes (30; persist since F8 subset "
                          "F144115188075855872); F524288 iso classes not stored",
            "components": components,
            "each_component_inside_one_f144115188075855872_frobenius_class": True,
        },
        "bounds_f144115188075855872_classes": {
            "lower": len(by57),
            "upper": len(components),
            "statement": "%d <= N_F144115188075855872 <= %d (F144115188075855872-Frobenius "
                         "classes; F8 closure 30)" % (len(by57), len(components)),
        },
        "summary": {
            "t57_values": sorted(set(r["t57"] for r in rows57)),
            "min_points": min(r["n_points_f144115188075855872"] for r in rows57),
            "max_points": max(r["n_points_f144115188075855872"] for r in rows57),
            "n_orbits_with_27_f144115188075855872_lines": sum(
                1 for r in rows57 if r["n_lines_f144115188075855872"] == 27),
            "orbits_with_27_f144115188075855872_lines": sorted(
                r["rep"] for r in rows57 if r["n_lines_f144115188075855872"] == 27),
            "lower_bound_f144115188075855872_classes": len(by57),
            "upper_bound_f144115188075855872_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows57) == 36,
            "twelve_f144115188075855872_frobenius_classes": len(by57) == 12,
            "partition_equals_f2097152": part57 == part2097,
            "closure_30_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f2097152_base_change_geometry.json, "
                  "output/f8_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f144115188075855872_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out57, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F288230376151711744 ----------------
    cls58 = {c: power["2"][c] for c in labels}
    b58 = Q58 * Q58 + 1
    rows58 = []
    for rep in reps:
        cl = cls_f2[rep]
        c58 = cls58[cl]
        t58 = pc[c58]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 29, 58))
        rows58.append({"rep": rep, "class_f2": cl, "class_f288230376151711744": c58,
                       "t58": t58,
                       "n_points_f288230376151711744": b58 + Q58 * t58,
                       "n_lines_f288230376151711744": nl})
    by58 = defaultdict(list)
    for r in rows58:
        by58[r["class_f288230376151711744"]].append(r["rep"])
    part58 = sorted(sorted(v) for v in by58.values())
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
    assert all(len({cls58[cls_f2[r]] for r in v}) == 1 for v in components2)

    out58 = {
        "q_from": 2,
        "q_to": Q58,
        "n_f2_orbits": 36,
        "rows": rows58,
        "f288230376151711744_frobenius_classes": {
            "n": len(by58),
            "sizes": {k: len(v) for k, v in sorted(by58.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by58.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f16384": part58 == part16384,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f288230376151711744"] for r in rows58).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f288230376151711744"] for r in rows58).items())},
        "isomorphism_closure": {
            "n_components": len(components2),
            "closure_of": "F4-isomorphisms (25 classes; persist since F4 subset "
                          "F288230376151711744); F536870912 iso classes not stored",
            "components": components2,
            "each_component_inside_one_f288230376151711744_frobenius_class": True,
        },
        "bounds_f288230376151711744_classes": {
            "lower": len(by58),
            "upper": len(components2),
            "statement": "%d <= N_F288230376151711744 <= %d (F288230376151711744-Frobenius "
                         "classes; F4 closure 25)" % (len(by58), len(components2)),
        },
        "summary": {
            "t58_values": sorted(set(r["t58"] for r in rows58)),
            "min_points": min(r["n_points_f288230376151711744"] for r in rows58),
            "max_points": max(r["n_points_f288230376151711744"] for r in rows58),
            "n_orbits_with_27_f288230376151711744_lines": sum(
                1 for r in rows58 if r["n_lines_f288230376151711744"] == 27),
            "orbits_with_27_f288230376151711744_lines": sorted(
                r["rep"] for r in rows58 if r["n_lines_f288230376151711744"] == 27),
            "lower_bound_f288230376151711744_classes": len(by58),
            "upper_bound_f288230376151711744_classes": len(components2),
        },
        "checks": {
            "all_36_rows": len(rows58) == 36,
            "ten_f288230376151711744_frobenius_classes": len(by58) == 10,
            "partition_equals_f16384": part58 == part16384,
            "closure_25_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16384_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f288230376151711744_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out58, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F144115188075855872 Frobenius classes:", len(by57), out57["f144115188075855872_frobenius_classes"]["sizes"])
    print("  partition == F2097152:", part57 == part2097)
    print("  point hist:", out57["point_count_histogram"])
    print("  line hist:", out57["line_count_histogram"])
    print("  t57:", out57["summary"]["t57_values"])
    print("  27 orbits:", out57["summary"]["orbits_with_27_f144115188075855872_lines"])
    print("  closure:", len(components))
    print("F288230376151711744 Frobenius classes:", len(by58), out58["f288230376151711744_frobenius_classes"]["sizes"])
    print("  partition == F16384:", part58 == part16384)
    print("  point hist:", out58["point_count_histogram"])
    print("  line hist:", out58["line_count_histogram"])
    print("  t58:", out58["summary"]["t58_values"])
    print("  27 orbits:", out58["summary"]["orbits_with_27_f288230376151711744_lines"])
    print("  closure:", len(components2))
    return out57, out58


if __name__ == "__main__":
    main()
