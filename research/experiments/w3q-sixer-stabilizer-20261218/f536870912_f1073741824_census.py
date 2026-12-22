"""F_536870912 and F_1073741824 base changes of the 36 q=2 isomorphism classes (K2983).

F536870912 = F_{2^29} (29 prime: only F2 among our fields is a subfield).
  F536870912-Frobenius = g^29.  29 mod d in {0,1,2,4,5,9} for the class orders.
  k=9 -> class(g^9) = power[3][power[3][c]] (K2967); k=5 -> power[5];
  k=4 -> power[4]; k=2 -> power[2]; k=1 -> c; k=0 -> C1.
  #X(F536870912) = 536870912^2+1+536870912*t29 = 288230376151711745+536870912*t29.
  #F536870912-lines = c1 (no order divisible by 29).
  Claim: partition equals the F128 partition (== F2 class partition).

F1073741824 = F_{2^30} contains F4, F8, F32, F64, F1024.
  F1073741824-Frobenius = g^30.  30 mod d = 0 for d in {1,2,3,5,6,10} -> C1;
  d=4 -> power[2]; d=8 -> power[6]; d=9 -> power[3]; d=12 -> power[6].
  #X(F1073741824) = 1073741824^2+1+1073741824*t30 = 1152921504606846977+1073741824*t30.
  #F1073741824-lines = c1+2c2+3c3+5c5+6c6+10c10+15c15+30c30.
  Closure: F8-iso (30), F32-iso (35), F1024-iso closure (24), F64-iso closure (21)
  persist -> union closure 20 components -> 5 <= N_F1073741824 <= 20.

Writes output/f536870912_base_change_geometry.json,
       output/f1073741824_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), encoding="utf-8") as fh:
        f128 = json.load(fh)
    with open(os.path.join(OUT, "f1024_base_change_geometry.json"), encoding="utf-8") as fh:
        f1024 = json.load(fh)
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), encoding="utf-8") as fh:
        f64 = json.load(fh)
    with open(os.path.join(OUT, "f8_isomorphism_classes.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F536870912 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls29 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 29 % d
        if k == 0:
            cls29[c] = "C1"
        elif k == 9:
            cls29[c] = cls9[c]
        else:
            cls29[c] = power[str(k)][c]
    rows29 = []
    for rep in reps:
        cl = cls_f2[rep]
        c29 = cls29[cl]
        t29 = pc[c29]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 29 * cc.get(29, 0)
        rows29.append({"rep": rep, "class_f2": cl, "class_f536870912": c29,
                       "t29": t29,
                       "n_points_f536870912": 288230376151711745 + 536870912 * t29,
                       "n_lines_f536870912": nl})
    by29 = defaultdict(list)
    for r in rows29:
        by29[r["class_f536870912"]].append(r["rep"])
    part29 = sorted(sorted(v) for v in by29.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out29 = {
        "q_from": 2,
        "q_to": 536870912,
        "n_f2_orbits": 36,
        "rows": rows29,
        "f536870912_frobenius_classes": {
            "n": len(by29),
            "sizes": {k: len(v) for k, v in sorted(by29.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by29.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part29 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f536870912"] for r in rows29).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f536870912"] for r in rows29).items())},
        "summary": {
            "t29_values": sorted(set(r["t29"] for r in rows29)),
            "min_points": min(r["n_points_f536870912"] for r in rows29),
            "max_points": max(r["n_points_f536870912"] for r in rows29),
            "n_orbits_with_27_f536870912_lines": sum(
                1 for r in rows29 if r["n_lines_f536870912"] == 27),
            "orbits_with_27_f536870912_lines": sorted(
                r["rep"] for r in rows29 if r["n_lines_f536870912"] == 27),
            "lower_bound_f536870912_classes": len(by29),
            "upper_bound_f536870912_classes": 36,
        },
        "bounds_f536870912_classes": {
            "lower": len(by29),
            "upper": 36,
            "statement": "%d <= N_F536870912 <= 36 (F536870912-Frobenius classes; "
                         "trivial upper bound — F536870912 has only F2 as subfield "
                         "of our fields)" % len(by29),
        },
        "checks": {
            "all_36_rows": len(rows29) == 36,
            "eighteen_f536870912_frobenius_classes": len(by29) == 18,
            "partition_equals_f128": part29 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f536870912_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out29, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F1073741824 ----------------
    cls30 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 30 % d
        cls30[c] = "C1" if k == 0 else power[str(k)][c]
    rows30 = []
    for rep in reps:
        cl = cls_f2[rep]
        c30 = cls30[cl]
        t30 = pc[c30]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 5, 6, 10, 15, 30))
        rows30.append({"rep": rep, "class_f2": cl, "class_f1073741824": c30,
                       "t30": t30,
                       "n_points_f1073741824": 1152921504606846977 + 1073741824 * t30,
                       "n_lines_f1073741824": nl})
    by30 = defaultdict(list)
    for r in rows30:
        by30[r["class_f1073741824"]].append(r["rep"])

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

    for comp in f1024["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
    for comp in f64["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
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
    assert all(len({cls30[cls_f2[r]] for r in v}) == 1 for v in components)

    out30 = {
        "q_from": 2,
        "q_to": 1073741824,
        "n_f2_orbits": 36,
        "rows": rows30,
        "f1073741824_frobenius_classes": {
            "n": len(by30),
            "sizes": {k: len(v) for k, v in sorted(by30.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by30.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f1073741824"] for r in rows30).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f1073741824"] for r in rows30).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "transitive closure of F8-, F32-, F1024-, F64-isomorphisms "
                          "(all persist; F4 also subset)",
            "components": components,
            "each_component_inside_one_f1073741824_frobenius_class": True,
        },
        "bounds_f1073741824_classes": {
            "lower": len(by30),
            "upper": len(components),
            "statement": "%d <= N_F1073741824 <= %d (F1073741824-Frobenius classes; "
                         "F8/F32/F1024/F64 closure)" % (len(by30), len(components)),
        },
        "summary": {
            "t30_values": sorted(set(r["t30"] for r in rows30)),
            "min_points": min(r["n_points_f1073741824"] for r in rows30),
            "max_points": max(r["n_points_f1073741824"] for r in rows30),
            "n_orbits_with_27_f1073741824_lines": sum(
                1 for r in rows30 if r["n_lines_f1073741824"] == 27),
            "orbits_with_27_f1073741824_lines": sorted(
                r["rep"] for r in rows30 if r["n_lines_f1073741824"] == 27),
            "lower_bound_f1073741824_classes": len(by30),
            "upper_bound_f1073741824_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows30) == 36,
            "five_f1073741824_frobenius_classes": len(by30) == 5,
            "closure_20_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f1024_base_change_geometry.json, "
                  "output/f64_base_change_geometry.json, "
                  "output/f8_isomorphism_classes.json, output/f32_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f1073741824_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out30, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F536870912 Frobenius classes:", len(by29), out29["f536870912_frobenius_classes"]["sizes"])
    print("  partition == F128:", part29 == part128)
    print("  point hist:", out29["point_count_histogram"])
    print("  line hist:", out29["line_count_histogram"])
    print("  t29:", out29["summary"]["t29_values"])
    print("F1073741824 Frobenius classes:", len(by30), out30["f1073741824_frobenius_classes"]["sizes"])
    print("  point hist:", out30["point_count_histogram"])
    print("  line hist:", out30["line_count_histogram"])
    print("  t30:", out30["summary"]["t30_values"])
    print("  27 orbits:", out30["summary"]["orbits_with_27_f1073741824_lines"])
    print("  closure:", len(components))
    return out29, out30


if __name__ == "__main__":
    main()
