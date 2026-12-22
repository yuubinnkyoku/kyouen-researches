"""F_131072 and F_262144 base changes of the 36 q=2 isomorphism classes (K2976).

F131072 = F_{2^17} (17 prime: only F2 among our fields is a subfield).
  F131072-Frobenius = g^17.  17 mod d in {0,1,2,5,7,8} for the class orders;
  k=7 -> class(g) (g^7 ~ g, K2972); k=8 -> class(g^8) = power[2][power[4][c]]
  (K2958); k=5 -> power[5]; k=2 -> power[2]; k=1 -> c; k=0 -> C1.
  #X(F131072) = 131072^2+1+131072*t17 = 17179869185+131072*t17.
  #F131072-lines = c1 (no order divisible by 17).
  Claim: the partition equals the F128/F8192/F2048 partition (18 classes).

F262144 = F_{2^18} contains F4, F8, F64, F512 (2,3,6,9 | 18).
  F262144-Frobenius = g^18 = (g^9)^2; class(g^9) = power[3][power[3][class]]
  (K2967), so cls18 = power[2][cls9].
  #X(F262144) = 262144^2+1+262144*t18 = 68719476737+262144*t18.
  #F262144-lines = c1+2c2+3c3+6c6+9c9+18c18.
  Closure: F8-iso (30 classes), F64-iso (21 components), F512-iso (closure =
  F8 classes, K2967) persist -> transitive closure = 21 components
  -> 5 <= N_F262144 <= 21.

Writes output/f131072_base_change_geometry.json,
       output/f262144_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), encoding="utf-8") as fh:
        f64 = json.load(fh)
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), encoding="utf-8") as fh:
        f128 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F131072 ----------------
    cls8 = {c: power["2"][power["4"][c]] for c in labels}
    cls17 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 17 % d
        if k == 0:
            cls17[c] = "C1"
        elif k == 7:
            cls17[c] = c
        elif k == 8:
            cls17[c] = cls8[c]
        else:
            cls17[c] = power[str(k)][c]
    rows17 = []
    for rep in reps:
        cl = cls_f2[rep]
        c17 = cls17[cl]
        t17 = pc[c17]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 17 * cc.get(17, 0)
        rows17.append({"rep": rep, "class_f2": cl, "class_f131072": c17,
                       "t17": t17, "n_points_f131072": 17179869185 + 131072 * t17,
                       "n_lines_f131072": nl})
    by17 = defaultdict(list)
    for r in rows17:
        by17[r["class_f131072"]].append(r["rep"])
    part17 = sorted(sorted(v) for v in by17.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out17 = {
        "q_from": 2,
        "q_to": 131072,
        "n_f2_orbits": 36,
        "rows": rows17,
        "f131072_frobenius_classes": {
            "n": len(by17),
            "sizes": {k: len(v) for k, v in sorted(by17.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by17.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part17 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f131072"] for r in rows17).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f131072"] for r in rows17).items())},
        "summary": {
            "t17_values": sorted(set(r["t17"] for r in rows17)),
            "min_points": min(r["n_points_f131072"] for r in rows17),
            "max_points": max(r["n_points_f131072"] for r in rows17),
            "n_orbits_with_27_f131072_lines": sum(
                1 for r in rows17 if r["n_lines_f131072"] == 27),
            "orbits_with_27_f131072_lines": sorted(
                r["rep"] for r in rows17 if r["n_lines_f131072"] == 27),
            "lower_bound_f131072_classes": len(by17),
            "upper_bound_f131072_classes": 36,
        },
        "bounds_f131072_classes": {
            "lower": len(by17),
            "upper": 36,
            "statement": "%d <= N_F131072 <= 36 (F131072-Frobenius classes; trivial "
                         "upper bound — F131072 has only F2 as subfield of our fields)"
                         % len(by17),
        },
        "checks": {
            "all_36_rows": len(rows17) == 36,
            "eighteen_f131072_frobenius_classes": len(by17) == 18,
            "partition_equals_f128": part17 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f131072_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out17, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F262144 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls18 = {c: power["2"][cls9[c]] for c in labels}
    rows18 = []
    for rep in reps:
        cl = cls_f2[rep]
        c18 = cls18[cl]
        t18 = pc[c18]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 6, 9, 18))
        rows18.append({"rep": rep, "class_f2": cl, "class_f262144": c18,
                       "t18": t18, "n_points_f262144": 68719476737 + 262144 * t18,
                       "n_lines_f262144": nl})
    by18 = defaultdict(list)
    for r in rows18:
        by18[r["class_f262144"]].append(r["rep"])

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
    for comp in f64["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls18[cls_f2[r]] for r in v}) == 1 for v in components)

    out18 = {
        "q_from": 2,
        "q_to": 262144,
        "n_f2_orbits": 36,
        "rows": rows18,
        "f262144_frobenius_classes": {
            "n": len(by18),
            "sizes": {k: len(v) for k, v in sorted(by18.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by18.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f262144"] for r in rows18).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f262144"] for r in rows18).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "transitive closure of F8- and F64-isomorphisms "
                          "(F4 subset F64, F512 closure = F8 classes, so this is all)",
            "components": components,
            "each_component_inside_one_f262144_frobenius_class": True,
        },
        "bounds_f262144_classes": {
            "lower": len(by18),
            "upper": len(components),
            "statement": "%d <= N_F262144 <= %d (F262144-Frobenius classes; F8/F64 closure)"
                         % (len(by18), len(components)),
        },
        "summary": {
            "t18_values": sorted(set(r["t18"] for r in rows18)),
            "min_points": min(r["n_points_f262144"] for r in rows18),
            "max_points": max(r["n_points_f262144"] for r in rows18),
            "n_orbits_with_27_f262144_lines": sum(
                1 for r in rows18 if r["n_lines_f262144"] == 27),
            "orbits_with_27_f262144_lines": sorted(
                r["rep"] for r in rows18 if r["n_lines_f262144"] == 27),
            "lower_bound_f262144_classes": len(by18),
            "upper_bound_f262144_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows18) == 36,
            "five_f262144_frobenius_classes": len(by18) == 5,
            "closure_21_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f8_isomorphism_classes.json, "
                  "output/f64_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f262144_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out18, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F131072 Frobenius classes:", len(by17), out17["f131072_frobenius_classes"]["sizes"])
    print("  partition == F128:", part17 == part128)
    print("  point hist:", out17["point_count_histogram"])
    print("  line hist:", out17["line_count_histogram"])
    print("  t17:", out17["summary"]["t17_values"])
    print("  27 orbits:", out17["summary"]["orbits_with_27_f131072_lines"])
    print("F262144 Frobenius classes:", len(by18), out18["f262144_frobenius_classes"]["sizes"])
    print("  point hist:", out18["point_count_histogram"])
    print("  line hist:", out18["line_count_histogram"])
    print("  t18:", out18["summary"]["t18_values"])
    print("  27 orbits:", out18["summary"]["orbits_with_27_f262144_lines"])
    print("  closure:", len(components))
    return out17, out18


if __name__ == "__main__":
    main()
