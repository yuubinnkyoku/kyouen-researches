"""F_34359738368 and F_68719476736 base changes of the 36 q=2 isomorphism classes (K2986).

F34359738368 = F_{2^35} contains F32 (5|35) and F128 (7|35).
  F34359738368-Frobenius = g^35.  35 mod d in {0,1,2,3,5,8,11} for class orders
  (d=12 -> 11; d=9 -> 8; d=6,10 -> 5; d=4,8 -> 3; d=3 -> 2).
  k=11 -> class(g) (g^11~g, K2972); k=8 -> class(g^8)=power[2][power[4][c]]
  (K2958); k=5 -> power[5]; k=3 -> power[3]; k=2 -> power[2]; k=1 -> c;
  k=0 -> C1.
  #X(F34359738368) = 34359738368^2+1+34359738368*t35
                    = 1180591620717411303425+34359738368*t35.
  #F34359738368-lines = c1+5c5+7c7+35c35.
  Closure: F32-isomorphism classes (35, tangent-profile complete) persist ->
  upper 35; lower = Frob classes.
  Claim: partition equals F33554432 partition.

F68719476736 = F_{2^36} contains F4,F8,F16,F64,F512,F4096,F262144.
  F68719476736-Frobenius = g^36 = (g^18)^2; class(g^18)=power[2][cls9] (K2982)
  where cls9=power[3][power[3][c]] -> cls36=power[2][cls18].
  #X(F68719476736) = 68719476736^2+1+68719476736*t36
                    = 4722366482869645213697+68719476736*t36.
  #F68719476736-lines = c1+2c2+3c3+4c4+6c6+9c9+12c12+18c18+36c36.
  Closure: F16/F64 closure (F4096, 19 components) persists -> upper 19;
  lower = Frob classes.

Writes output/f34359738368_base_change_geometry.json,
       output/f68719476736_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f33554432_base_change_geometry.json"), encoding="utf-8") as fh:
        f33554432 = json.load(fh)
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    with open(os.path.join(OUT, "f4096_base_change_geometry.json"), encoding="utf-8") as fh:
        f4096 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)

    # ---------------- F34359738368 ----------------
    cls8 = {c: power["2"][power["4"][c]] for c in labels}
    cls35 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 35 % d
        if k == 0:
            cls35[c] = "C1"
        elif k == 11:
            cls35[c] = c
        elif k == 8:
            cls35[c] = cls8[c]
        else:
            cls35[c] = power[str(k)][c]
    rows35 = []
    for rep in reps:
        cl = cls_f2[rep]
        c35 = cls35[cl]
        t35 = pc[c35]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 5, 7, 35))
        rows35.append({"rep": rep, "class_f2": cl, "class_f34359738368": c35,
                       "t35": t35,
                       "n_points_f34359738368": 1180591620717411303425 + 34359738368 * t35,
                       "n_lines_f34359738368": nl})
    by35 = defaultdict(list)
    for r in rows35:
        by35[r["class_f34359738368"]].append(r["rep"])
    part35 = sorted(sorted(v) for v in by35.values())
    part33554432 = sorted(sorted(v) for v in
                          f33554432["f33554432_frobenius_classes"]["class_to_reps"].values())

    comps = [set(m) for m in f32["isomorphism_classes"]]
    assert len(comps) == 35
    assert all(len({cls35[cls_f2[r]] for r in v}) == 1 for v in comps)
    components = sorted([sorted(v) for v in comps], key=lambda v: (-len(v), v))

    out35 = {
        "q_from": 2,
        "q_to": 34359738368,
        "n_f2_orbits": 36,
        "rows": rows35,
        "f34359738368_frobenius_classes": {
            "n": len(by35),
            "sizes": {k: len(v) for k, v in sorted(by35.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by35.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f33554432": part35 == part33554432,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f34359738368"] for r in rows35).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f34359738368"] for r in rows35).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F32-isomorphism classes (35, tangent-profile complete; "
                          "persist since F32 subset F34359738368); F128 iso classes "
                          "are not computed",
            "components": components,
            "each_component_inside_one_f34359738368_frobenius_class": True,
        },
        "bounds_f34359738368_classes": {
            "lower": len(by35),
            "upper": len(components),
            "statement": "%d <= N_F34359738368 <= %d (F34359738368-Frobenius classes; "
                         "F32 closure 35)" % (len(by35), len(components)),
        },
        "summary": {
            "t35_values": sorted(set(r["t35"] for r in rows35)),
            "min_points": min(r["n_points_f34359738368"] for r in rows35),
            "max_points": max(r["n_points_f34359738368"] for r in rows35),
            "n_orbits_with_27_f34359738368_lines": sum(
                1 for r in rows35 if r["n_lines_f34359738368"] == 27),
            "orbits_with_27_f34359738368_lines": sorted(
                r["rep"] for r in rows35 if r["n_lines_f34359738368"] == 27),
            "lower_bound_f34359738368_classes": len(by35),
            "upper_bound_f34359738368_classes": len(components),
            "partition_equals_f33554432": part35 == part33554432,
        },
        "checks": {
            "all_36_rows": len(rows35) == 36,
            "seventeen_f34359738368_frobenius_classes": len(by35) == 17,
            "partition_equals_f33554432": part35 == part33554432,
            "closure_35_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f33554432_base_change_geometry.json, "
                  "output/f32_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f34359738368_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out35, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F68719476736 ----------------
    cls9 = {c: power["3"][power["3"][c]] for c in labels}
    cls18 = {c: power["2"][cls9[c]] for c in labels}
    cls36 = {c: power["2"][cls18[c]] for c in labels}
    rows36 = []
    for rep in reps:
        cl = cls_f2[rep]
        c36 = cls36[cl]
        t36 = pc[c36]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 4, 6, 9, 12, 18, 36))
        rows36.append({"rep": rep, "class_f2": cl, "class_f68719476736": c36,
                       "t36": t36,
                       "n_points_f68719476736": 4722366482869645213697 + 68719476736 * t36,
                       "n_lines_f68719476736": nl})
    by36 = defaultdict(list)
    for r in rows36:
        by36[r["class_f68719476736"]].append(r["rep"])

    comps2 = [set(x) for x in f4096["isomorphism_closure"]["components"]]
    assert len(comps2) == 19
    assert all(len({cls36[cls_f2[r]] for r in v}) == 1 for v in comps2)
    components2 = sorted([sorted(v) for v in comps2], key=lambda v: (-len(v), v))

    out36 = {
        "q_from": 2,
        "q_to": 68719476736,
        "n_f2_orbits": 36,
        "rows": rows36,
        "f68719476736_frobenius_classes": {
            "n": len(by36),
            "sizes": {k: len(v) for k, v in sorted(by36.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by36.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f68719476736"] for r in rows36).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f68719476736"] for r in rows36).items())},
        "isomorphism_closure": {
            "n_components": len(components2),
            "closure_of": "F16/F64 (F4096) isomorphisms (19 components; persist "
                          "since F16, F64 subset F68719476736); F8/F512/F262144 "
                          "iso relations give no finer closure",
            "components": components2,
            "each_component_inside_one_f68719476736_frobenius_class": True,
        },
        "bounds_f68719476736_classes": {
            "lower": len(by36),
            "upper": len(components2),
            "statement": "%d <= N_F68719476736 <= %d (F68719476736-Frobenius classes; "
                         "F4096 closure 19)" % (len(by36), len(components2)),
        },
        "summary": {
            "t36_values": sorted(set(r["t36"] for r in rows36)),
            "min_points": min(r["n_points_f68719476736"] for r in rows36),
            "max_points": max(r["n_points_f68719476736"] for r in rows36),
            "n_orbits_with_27_f68719476736_lines": sum(
                1 for r in rows36 if r["n_lines_f68719476736"] == 27),
            "orbits_with_27_f68719476736_lines": sorted(
                r["rep"] for r in rows36 if r["n_lines_f68719476736"] == 27),
            "lower_bound_f68719476736_classes": len(by36),
            "upper_bound_f68719476736_classes": len(components2),
        },
        "checks": {
            "all_36_rows": len(rows36) == 36,
            "three_f68719476736_frobenius_classes": len(by36) == 3,
            "closure_19_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4096_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f68719476736_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out36, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F34359738368 Frobenius classes:", len(by35), out35["f34359738368_frobenius_classes"]["sizes"])
    print("  partition == F33554432:", part35 == part33554432)
    print("  point hist:", out35["point_count_histogram"])
    print("  line hist:", out35["line_count_histogram"])
    print("  t35:", out35["summary"]["t35_values"])
    print("  27 orbits:", out35["summary"]["orbits_with_27_f34359738368_lines"])
    print("  closure:", len(components))
    print("F68719476736 Frobenius classes:", len(by36), out36["f68719476736_frobenius_classes"]["sizes"])
    print("  point hist:", out36["point_count_histogram"])
    print("  line hist:", out36["line_count_histogram"])
    print("  t36:", out36["summary"]["t36_values"])
    print("  27 orbits:", out36["summary"]["orbits_with_27_f68719476736_lines"])
    print("  closure:", len(components2))
    return out35, out36


if __name__ == "__main__":
    main()
