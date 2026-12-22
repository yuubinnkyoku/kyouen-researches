"""F_524288 and F_1048576 base changes of the 36 q=2 isomorphism classes (K2978).

F524288 = F_{2^19} (19 prime: only F2 among our fields is a subfield).
  F524288-Frobenius = g^19; 19 mod d in {0,1,3,4,7,9} for the class orders.
  k=7 -> class(g) (g^7 ~ g, K2972); k=9 -> class(g^9) = power[3][power[3][c]]
  (K2967); k=4 -> power[4]; k=3 -> power[3]; k=1 -> c; k=0 -> C1.
  #X(F524288) = 524288^2+1+524288*t19 = 274877906945+524288*t19.
  #F524288-lines = c1 (no order divisible by 19).
  Claim: partition equals the F128/F2048/F8192/F131072 partition.

F1048576 = F_{2^20} contains F4, F16, F32, F1024 (2,4,5,10 | 20).
  F1048576-Frobenius = g^20 = (g^10)^2; class(g^10) = power[2][power[5][class]]
  (K2970), so cls20 = power[2][cls10].
  #X(F1048576) = 1048576^2+1+1048576*t20 = 1099511627777+1048576*t20.
  #F1048576-lines = c1+2c2+4c4+5c5+10c10+20c20.
  Closure: F1024-iso closure (24 components) and F16-iso (22 classes) persist
  -> transitive closure 21 components -> 6 <= N_F1048576 <= 21.

Writes output/f524288_base_change_geometry.json,
       output/f1048576_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f1024_base_change_geometry.json"), encoding="utf-8") as fh:
        f1024 = json.load(fh)
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), encoding="utf-8") as fh:
        f128 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F524288 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls19 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 19 % d
        if k == 0:
            cls19[c] = "C1"
        elif k == 7:
            cls19[c] = c
        elif k == 9:
            cls19[c] = cls9[c]
        else:
            cls19[c] = power[str(k)][c]
    rows19 = []
    for rep in reps:
        cl = cls_f2[rep]
        c19 = cls19[cl]
        t19 = pc[c19]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 19 * cc.get(19, 0)
        rows19.append({"rep": rep, "class_f2": cl, "class_f524288": c19,
                       "t19": t19,
                       "n_points_f524288": 274877906945 + 524288 * t19,
                       "n_lines_f524288": nl})
    by19 = defaultdict(list)
    for r in rows19:
        by19[r["class_f524288"]].append(r["rep"])
    part19 = sorted(sorted(v) for v in by19.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out19 = {
        "q_from": 2,
        "q_to": 524288,
        "n_f2_orbits": 36,
        "rows": rows19,
        "f524288_frobenius_classes": {
            "n": len(by19),
            "sizes": {k: len(v) for k, v in sorted(by19.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by19.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part19 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f524288"] for r in rows19).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f524288"] for r in rows19).items())},
        "summary": {
            "t19_values": sorted(set(r["t19"] for r in rows19)),
            "min_points": min(r["n_points_f524288"] for r in rows19),
            "max_points": max(r["n_points_f524288"] for r in rows19),
            "n_orbits_with_27_f524288_lines": sum(
                1 for r in rows19 if r["n_lines_f524288"] == 27),
            "orbits_with_27_f524288_lines": sorted(
                r["rep"] for r in rows19 if r["n_lines_f524288"] == 27),
            "lower_bound_f524288_classes": len(by19),
            "upper_bound_f524288_classes": 36,
        },
        "bounds_f524288_classes": {
            "lower": len(by19),
            "upper": 36,
            "statement": "%d <= N_F524288 <= 36 (F524288-Frobenius classes; trivial "
                         "upper bound — F524288 has only F2 as subfield of our fields)"
                         % len(by19),
        },
        "checks": {
            "all_36_rows": len(rows19) == 36,
            "eighteen_f524288_frobenius_classes": len(by19) == 18,
            "partition_equals_f128": part19 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f524288_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out19, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F1048576 ----------------
    cls10 = {c: power["2"][power["5"][c]] for c in labels}
    cls20 = {c: power["2"][cls10[c]] for c in labels}
    rows20 = []
    for rep in reps:
        cl = cls_f2[rep]
        c20 = cls20[cl]
        t20 = pc[c20]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 4, 5, 10, 20))
        rows20.append({"rep": rep, "class_f2": cl, "class_f1048576": c20,
                       "t20": t20,
                       "n_points_f1048576": 1099511627777 + 1048576 * t20,
                       "n_lines_f1048576": nl})
    by20 = defaultdict(list)
    for r in rows20:
        by20[r["class_f1048576"]].append(r["rep"])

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
    for c in f16["isomorphism_classes"]:
        m = c["members"] if isinstance(c, dict) else c
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls20[cls_f2[r]] for r in v}) == 1 for v in components)

    out20 = {
        "q_from": 2,
        "q_to": 1048576,
        "n_f2_orbits": 36,
        "rows": rows20,
        "f1048576_frobenius_classes": {
            "n": len(by20),
            "sizes": {k: len(v) for k, v in sorted(by20.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by20.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f1048576"] for r in rows20).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f1048576"] for r in rows20).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "transitive closure of F1024- and F16-isomorphisms "
                          "(both persist over F1048576)",
            "components": components,
            "each_component_inside_one_f1048576_frobenius_class": True,
        },
        "bounds_f1048576_classes": {
            "lower": len(by20),
            "upper": len(components),
            "statement": "%d <= N_F1048576 <= %d (F1048576-Frobenius classes; "
                         "F1024/F16 closure)" % (len(by20), len(components)),
        },
        "summary": {
            "t20_values": sorted(set(r["t20"] for r in rows20)),
            "min_points": min(r["n_points_f1048576"] for r in rows20),
            "max_points": max(r["n_points_f1048576"] for r in rows20),
            "n_orbits_with_27_f1048576_lines": sum(
                1 for r in rows20 if r["n_lines_f1048576"] == 27),
            "orbits_with_27_f1048576_lines": sorted(
                r["rep"] for r in rows20 if r["n_lines_f1048576"] == 27),
            "lower_bound_f1048576_classes": len(by20),
            "upper_bound_f1048576_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows20) == 36,
            "six_f1048576_frobenius_classes": len(by20) == 6,
            "closure_21_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f1024_base_change_geometry.json, "
                  "output/f16_isomorphism_classes_final.json",
    }
    with open(os.path.join(OUT, "f1048576_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out20, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F524288 Frobenius classes:", len(by19), out19["f524288_frobenius_classes"]["sizes"])
    print("  partition == F128:", part19 == part128)
    print("  point hist:", out19["point_count_histogram"])
    print("  line hist:", out19["line_count_histogram"])
    print("  t19:", out19["summary"]["t19_values"])
    print("F1048576 Frobenius classes:", len(by20), out20["f1048576_frobenius_classes"]["sizes"])
    print("  point hist:", out20["point_count_histogram"])
    print("  line hist:", out20["line_count_histogram"])
    print("  t20:", out20["summary"]["t20_values"])
    print("  27 orbits:", out20["summary"]["orbits_with_27_f1048576_lines"])
    print("  closure:", len(components))
    return out19, out20


if __name__ == "__main__":
    main()
