"""F_35184372088832 and F_70368744177664 base changes of the 36 q=2 classes (K2992).

F35184372088832 = F_{2^45} contains F8 (3|45), F32 (5|45), F512 (9|45),
F32768 (15|45).
  Frob = g^45.  45 mod d in {0,1,3,5,9} for the class orders
  (d=12 -> 9; d=8,10 -> 5; d=6 -> 3; d=4 -> 1).
  k=9 -> class(g^9)=power[3][power[3][c]]; k=5 -> power[5]; k=3 -> power[3];
  k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t45; #F-lines = c1+3c3+5c5+9c9+15c15+45c45.
  Closure: union of F8-, F32-, F32768-isomorphism closures = 29 components
  (= F32768 closure; F8/F32 closures coarser) -> 9 <= N <= 29.
  Claim: partition is NEW (not equal to F1024: F1024 has C11,C12,C14,C6,C8).

F70368744177664 = F_{2^46} contains F4 (2|46) and F8388608 (23|46).
  Frob = g^46 = (g^23)^2; class(g^23)=class(g) (K2980) -> cls46=power[2].
  #X = q^2+1+q*t46; #F-lines = c1+2c2+23c23+46c46.
  Closure: F4-isomorphism classes (25) persist -> upper 25; lower = Frob classes.
  Claim: partition equals F4/F16384 partition (group extended by 70368744177664).

Writes output/f35184372088832_base_change_geometry.json,
       output/f70368744177664_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q45 = 35184372088832
Q46 = 70368744177664


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    with open(os.path.join(OUT, "f32768_base_change_geometry.json"), encoding="utf-8") as fh:
        f32768 = json.load(fh)
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), encoding="utf-8") as fh:
        f16384 = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F35184372088832 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls45 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 45 % d
        if k == 0:
            cls45[c] = "C1"
        elif k == 9:
            cls45[c] = cls9[c]
        else:
            cls45[c] = power[str(k)][c]
    b45 = Q45 * Q45 + 1
    rows45 = []
    for rep in reps:
        cl = cls_f2[rep]
        c45 = cls45[cl]
        t45 = pc[c45]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 3, 5, 9, 15, 45))
        rows45.append({"rep": rep, "class_f2": cl, "class_f35184372088832": c45,
                       "t45": t45,
                       "n_points_f35184372088832": b45 + Q45 * t45,
                       "n_lines_f35184372088832": nl})
    by45 = defaultdict(list)
    for r in rows45:
        by45[r["class_f35184372088832"]].append(r["rep"])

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
    for m in f32["isomorphism_classes"]:
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    for comp in f32768["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls45[cls_f2[r]] for r in v}) == 1 for v in components)

    out45 = {
        "q_from": 2,
        "q_to": Q45,
        "n_f2_orbits": 36,
        "rows": rows45,
        "f35184372088832_frobenius_classes": {
            "n": len(by45),
            "sizes": {k: len(v) for k, v in sorted(by45.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by45.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f35184372088832"] for r in rows45).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f35184372088832"] for r in rows45).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "union of F8-, F32-, F32768-isomorphism closures "
                          "(= F32768 closure 29; F8/F32 closures coarser); "
                          "F512 iso data not stored",
            "components": components,
            "each_component_inside_one_f35184372088832_frobenius_class": True,
        },
        "bounds_f35184372088832_classes": {
            "lower": len(by45),
            "upper": len(components),
            "statement": "%d <= N_F35184372088832 <= %d (F35184372088832-Frobenius "
                         "classes; F32768 closure 29)" % (len(by45), len(components)),
        },
        "summary": {
            "t45_values": sorted(set(r["t45"] for r in rows45)),
            "min_points": min(r["n_points_f35184372088832"] for r in rows45),
            "max_points": max(r["n_points_f35184372088832"] for r in rows45),
            "n_orbits_with_27_f35184372088832_lines": sum(
                1 for r in rows45 if r["n_lines_f35184372088832"] == 27),
            "orbits_with_27_f35184372088832_lines": sorted(
                r["rep"] for r in rows45 if r["n_lines_f35184372088832"] == 27),
            "lower_bound_f35184372088832_classes": len(by45),
            "upper_bound_f35184372088832_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows45) == 36,
            "nine_f35184372088832_frobenius_classes": len(by45) == 9,
            "closure_29_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f8_base_change_geometry.json, "
                  "output/f32_isomorphism_classes.json, "
                  "output/f32768_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f35184372088832_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out45, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F70368744177664 ----------------
    cls46 = {c: power["2"][c] for c in labels}
    b46 = Q46 * Q46 + 1
    rows46 = []
    for rep in reps:
        cl = cls_f2[rep]
        c46 = cls46[cl]
        t46 = pc[c46]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 23, 46))
        rows46.append({"rep": rep, "class_f2": cl, "class_f70368744177664": c46,
                       "t46": t46,
                       "n_points_f70368744177664": b46 + Q46 * t46,
                       "n_lines_f70368744177664": nl})
    by46 = defaultdict(list)
    for r in rows46:
        by46[r["class_f70368744177664"]].append(r["rep"])
    part46 = sorted(sorted(v) for v in by46.values())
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
    assert all(len({cls46[cls_f2[r]] for r in v}) == 1 for v in components2)

    out46 = {
        "q_from": 2,
        "q_to": Q46,
        "n_f2_orbits": 36,
        "rows": rows46,
        "f70368744177664_frobenius_classes": {
            "n": len(by46),
            "sizes": {k: len(v) for k, v in sorted(by46.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by46.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f16384": part46 == part16384,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f70368744177664"] for r in rows46).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f70368744177664"] for r in rows46).items())},
        "isomorphism_closure": {
            "n_components": len(components2),
            "closure_of": "F4-isomorphisms (25 classes; persist since F4 subset "
                          "F70368744177664); F8388608 iso classes not computed",
            "components": components2,
            "each_component_inside_one_f70368744177664_frobenius_class": True,
        },
        "bounds_f70368744177664_classes": {
            "lower": len(by46),
            "upper": len(components2),
            "statement": "%d <= N_F70368744177664 <= %d (F70368744177664-Frobenius "
                         "classes; F4 closure 25)" % (len(by46), len(components2)),
        },
        "summary": {
            "t46_values": sorted(set(r["t46"] for r in rows46)),
            "min_points": min(r["n_points_f70368744177664"] for r in rows46),
            "max_points": max(r["n_points_f70368744177664"] for r in rows46),
            "n_orbits_with_27_f70368744177664_lines": sum(
                1 for r in rows46 if r["n_lines_f70368744177664"] == 27),
            "orbits_with_27_f70368744177664_lines": sorted(
                r["rep"] for r in rows46 if r["n_lines_f70368744177664"] == 27),
            "lower_bound_f70368744177664_classes": len(by46),
            "upper_bound_f70368744177664_classes": len(components2),
            "partition_equals_f16384": part46 == part16384,
        },
        "checks": {
            "all_36_rows": len(rows46) == 36,
            "ten_f70368744177664_frobenius_classes": len(by46) == 10,
            "partition_equals_f16384": part46 == part16384,
            "f4_closure_25_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16384_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f70368744177664_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out46, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F35184372088832 Frobenius classes:", len(by45), out45["f35184372088832_frobenius_classes"]["sizes"])
    print("  point hist:", out45["point_count_histogram"])
    print("  line hist:", out45["line_count_histogram"])
    print("  t45:", out45["summary"]["t45_values"])
    print("  27 orbits:", out45["summary"]["orbits_with_27_f35184372088832_lines"])
    print("  closure:", len(components))
    print("F70368744177664 Frobenius classes:", len(by46), out46["f70368744177664_frobenius_classes"]["sizes"])
    print("  partition == F16384:", part46 == part16384)
    print("  point hist:", out46["point_count_histogram"])
    print("  line hist:", out46["line_count_histogram"])
    print("  t46:", out46["summary"]["t46_values"])
    print("  27 orbits:", out46["summary"]["orbits_with_27_f70368744177664_lines"])
    print("  closure:", len(components2))
    return out45, out46


if __name__ == "__main__":
    main()
