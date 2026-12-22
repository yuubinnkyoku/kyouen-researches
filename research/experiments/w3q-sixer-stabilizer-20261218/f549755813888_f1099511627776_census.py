"""F_549755813888 and F_1099511627776 base changes of the 36 q=2 classes (K2989).

F549755813888 = F_{2^39} contains F8 (3|39) and F8192 (13|39).
  F549755813888-Frobenius = g^39.  39 mod d in {0,1,3,4,7,9} for class orders
  (d=10 -> 9; d=8 -> 7; d=5 -> 4; d=4,6,9,12 -> 3; d=2 -> 1).
  k=9 -> class(g^9) = power[3][power[3][c]] (K2967); k=7 -> class(g) (g^7~g);
  k=4 -> power[4]; k=3 -> power[3]; k=1 -> c; k=0 -> C1.
  #X(F549755813888) = 549755813888^2+1+549755813888*t39
                    = 302231454903657293676545+549755813888*t39.
  #F549755813888-lines = c1+3c3+13c13+39c39.
  Closure: F8-iso (30 classes) persists -> upper 30; lower = Frob classes.
  Claim: partition equals F2097152 partition (group {F8,F2097152,F8589934592,
  F549755813888}).

F1099511627776 = F_{2^40} contains F4,F16,F32,F256,F1024,F1048576.
  F1099511627776-Frobenius = g^40 = (g^20)^2; class(g^20)=cls20 (K2982),
  cls20 = power[2][cls10], cls10=power[2][power[5][c]].
  #X(F1099511627776) = 1099511627776^2+1+1099511627776*t40
                    = 1208925819614629174706177+1099511627776*t40.
  #F1099511627776-lines = c1+2c2+4c4+5c5+8c8+10c10+20c20+40c40.
  Closure: union of F16-, F32-, F1024-, F1048576-isomorphism closures
  = 21 components -> 5 <= N_F1099511627776 <= 21.

Writes output/f549755813888_base_change_geometry.json,
       output/f1099511627776_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    with open(os.path.join(OUT, "f1024_base_change_geometry.json"), encoding="utf-8") as fh:
        f1024 = json.load(fh)
    with open(os.path.join(OUT, "f1048576_base_change_geometry.json"), encoding="utf-8") as fh:
        f1048576 = json.load(fh)
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F549755813888 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls39 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 39 % d
        if k == 0:
            cls39[c] = "C1"
        elif k == 7:
            cls39[c] = c
        elif k == 9:
            cls39[c] = cls9[c]
        else:
            cls39[c] = power[str(k)][c]
    rows39 = []
    for rep in reps:
        cl = cls_f2[rep]
        c39 = cls39[cl]
        t39 = pc[c39]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 3, 13, 39))
        rows39.append({"rep": rep, "class_f2": cl, "class_f549755813888": c39,
                       "t39": t39,
                       "n_points_f549755813888": 302231454903657293676545 + 549755813888 * t39,
                       "n_lines_f549755813888": nl})
    by39 = defaultdict(list)
    for r in rows39:
        by39[r["class_f549755813888"]].append(r["rep"])
    part39 = sorted(sorted(v) for v in by39.values())
    part2097152 = sorted(sorted(v) for v in
                         f2097152["f2097152_frobenius_classes"]["class_to_reps"].values())

    out39 = {
        "q_from": 2,
        "q_to": 549755813888,
        "n_f2_orbits": 36,
        "rows": rows39,
        "f549755813888_frobenius_classes": {
            "n": len(by39),
            "sizes": {k: len(v) for k, v in sorted(by39.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by39.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f2097152": part39 == part2097152,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f549755813888"] for r in rows39).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f549755813888"] for r in rows39).items())},
        "summary": {
            "t39_values": sorted(set(r["t39"] for r in rows39)),
            "min_points": min(r["n_points_f549755813888"] for r in rows39),
            "max_points": max(r["n_points_f549755813888"] for r in rows39),
            "n_orbits_with_27_f549755813888_lines": sum(
                1 for r in rows39 if r["n_lines_f549755813888"] == 27),
            "orbits_with_27_f549755813888_lines": sorted(
                r["rep"] for r in rows39 if r["n_lines_f549755813888"] == 27),
            "lower_bound_f549755813888_classes": len(by39),
            "upper_bound_f549755813888_classes": 30,
        },
        "bounds_f549755813888_classes": {
            "lower": len(by39),
            "upper": 30,
            "statement": "%d <= N_F549755813888 <= 30 (F549755813888-Frobenius "
                         "classes; F8 closure 30)" % len(by39),
        },
        "checks": {
            "all_36_rows": len(rows39) == 36,
            "twelve_f549755813888_frobenius_classes": len(by39) == 12,
            "partition_equals_f2097152": part39 == part2097152,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f2097152_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f549755813888_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out39, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F1099511627776 ----------------
    cls10 = {c: power["2"][power["5"][c]] for c in labels}
    cls20 = {c: power["2"][cls10[c]] for c in labels}
    cls40 = {c: power["2"][cls20[c]] for c in labels}
    rows40 = []
    for rep in reps:
        cl = cls_f2[rep]
        c40 = cls40[cl]
        t40 = pc[c40]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 4, 5, 8, 10, 20, 40))
        rows40.append({"rep": rep, "class_f2": cl, "class_f1099511627776": c40,
                       "t40": t40,
                       "n_points_f1099511627776": 1208925819614629174706177 + 1099511627776 * t40,
                       "n_lines_f1099511627776": nl})
    by40 = defaultdict(list)
    for r in rows40:
        by40[r["class_f1099511627776"]].append(r["rep"])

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

    for c in f16["isomorphism_classes"]:
        m = c["members"] if isinstance(c, dict) else c
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    for comp in f1024["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
    for comp in f1048576["isomorphism_closure"]["components"]:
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
    assert all(len({cls40[cls_f2[r]] for r in v}) == 1 for v in components)

    out40 = {
        "q_from": 2,
        "q_to": 1099511627776,
        "n_f2_orbits": 36,
        "rows": rows40,
        "f1099511627776_frobenius_classes": {
            "n": len(by40),
            "sizes": {k: len(v) for k, v in sorted(by40.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by40.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f1099511627776"] for r in rows40).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f1099511627776"] for r in rows40).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "transitive closure of F16-, F32-, F1024-, F1048576-isomorphisms "
                          "(all persist; F4 also subset)",
            "components": components,
            "each_component_inside_one_f1099511627776_frobenius_class": True,
        },
        "bounds_f1099511627776_classes": {
            "lower": len(by40),
            "upper": len(components),
            "statement": "%d <= N_F1099511627776 <= %d (F1099511627776-Frobenius "
                         "classes; F16/F32/F1024/F1048576 closure)"
                         % (len(by40), len(components)),
        },
        "summary": {
            "t40_values": sorted(set(r["t40"] for r in rows40)),
            "min_points": min(r["n_points_f1099511627776"] for r in rows40),
            "max_points": max(r["n_points_f1099511627776"] for r in rows40),
            "n_orbits_with_27_f1099511627776_lines": sum(
                1 for r in rows40 if r["n_lines_f1099511627776"] == 27),
            "orbits_with_27_f1099511627776_lines": sorted(
                r["rep"] for r in rows40 if r["n_lines_f1099511627776"] == 27),
            "lower_bound_f1099511627776_classes": len(by40),
            "upper_bound_f1099511627776_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows40) == 36,
            "five_f1099511627776_frobenius_classes": len(by40) == 5,
            "closure_21_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16_isomorphism_classes_final.json, "
                  "output/f1024_base_change_geometry.json, "
                  "output/f1048576_base_change_geometry.json, "
                  "output/f32_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f1099511627776_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out40, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F549755813888 Frobenius classes:", len(by39), out39["f549755813888_frobenius_classes"]["sizes"])
    print("  partition == F2097152:", part39 == part2097152)
    print("  point hist:", out39["point_count_histogram"])
    print("  line hist:", out39["line_count_histogram"])
    print("  t39:", out39["summary"]["t39_values"])
    print("  27 orbits:", out39["summary"]["orbits_with_27_f549755813888_lines"])
    print("F1099511627776 Frobenius classes:", len(by40), out40["f1099511627776_frobenius_classes"]["sizes"])
    print("  point hist:", out40["point_count_histogram"])
    print("  line hist:", out40["line_count_histogram"])
    print("  t40:", out40["summary"]["t40_values"])
    print("  27 orbits:", out40["summary"]["orbits_with_27_f1099511627776_lines"])
    print("  closure:", len(components))
    return out39, out40


if __name__ == "__main__":
    main()
