"""F_137438953472 and F_274877906944 base changes of the 36 q=2 isomorphism classes (K2987).

F137438953472 = F_{2^37} (37 prime: only F2 among our fields is a subfield).
  F137438953472-Frobenius = g^37.  37 mod d in {0,1,2,5,7} for class orders
  (d=10 -> 7; d=8 -> 5; d=5 -> 2; d=4,6,9,12 -> 1).
  k=7 -> class(g) (g^7~g, K2972); k=5 -> power[5]; k=2 -> power[2];
  k=1 -> c; k=0 -> C1.
  #X(F137438953472) = 137438953472^2+1+137438953472*t37
                    = 18889465931478580854785+137438953472*t37.
  #F137438953472-lines = c1 (no order divisible by 37).
  Claim: partition equals the F128 partition.

F274877906944 = F_{2^38} contains F4 (2|38) and F524288 (19|38).
  F274877906944-Frobenius = g^38 = (g^19)^2; class(g^19) = class(g) (K2983), so
  cls38 = power[2][class] (= F4 square class).
  #X(F274877906944) = 274877906944^2+1+274877906944*t38
                    = 75557863725914323419137+274877906944*t38.
  #F274877906944-lines = c1+2c2+19c19+38c38.
  Closure: F4-iso (25 classes) persists -> upper 25; lower = Frob classes.
  Claim: partition equals F4/F16384 partition.

Writes output/f137438953472_base_change_geometry.json,
       output/f274877906944_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), encoding="utf-8") as fh:
        f16384 = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F137438953472 ----------------
    cls37 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 37 % d
        if k == 0:
            cls37[c] = "C1"
        elif k == 7:
            cls37[c] = c
        else:
            cls37[c] = power[str(k)][c]
    rows37 = []
    for rep in reps:
        cl = cls_f2[rep]
        c37 = cls37[cl]
        t37 = pc[c37]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 37 * cc.get(37, 0)
        rows37.append({"rep": rep, "class_f2": cl, "class_f137438953472": c37,
                       "t37": t37,
                       "n_points_f137438953472": 18889465931478580854785 + 137438953472 * t37,
                       "n_lines_f137438953472": nl})
    by37 = defaultdict(list)
    for r in rows37:
        by37[r["class_f137438953472"]].append(r["rep"])
    part37 = sorted(sorted(v) for v in by37.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out37 = {
        "q_from": 2,
        "q_to": 137438953472,
        "n_f2_orbits": 36,
        "rows": rows37,
        "f137438953472_frobenius_classes": {
            "n": len(by37),
            "sizes": {k: len(v) for k, v in sorted(by37.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by37.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part37 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f137438953472"] for r in rows37).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f137438953472"] for r in rows37).items())},
        "summary": {
            "t37_values": sorted(set(r["t37"] for r in rows37)),
            "min_points": min(r["n_points_f137438953472"] for r in rows37),
            "max_points": max(r["n_points_f137438953472"] for r in rows37),
            "n_orbits_with_27_f137438953472_lines": sum(
                1 for r in rows37 if r["n_lines_f137438953472"] == 27),
            "orbits_with_27_f137438953472_lines": sorted(
                r["rep"] for r in rows37 if r["n_lines_f137438953472"] == 27),
            "lower_bound_f137438953472_classes": len(by37),
            "upper_bound_f137438953472_classes": 36,
        },
        "bounds_f137438953472_classes": {
            "lower": len(by37),
            "upper": 36,
            "statement": "%d <= N_F137438953472 <= 36 (F137438953472-Frobenius "
                         "classes; trivial upper bound — F137438953472 has only F2 "
                         "as subfield of our fields)" % len(by37),
        },
        "checks": {
            "all_36_rows": len(rows37) == 36,
            "eighteen_f137438953472_frobenius_classes": len(by37) == 18,
            "partition_equals_f128": part37 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f137438953472_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out37, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F274877906944 ----------------
    cls38 = {c: power["2"][c] for c in labels}
    rows38 = []
    for rep in reps:
        cl = cls_f2[rep]
        c38 = cls38[cl]
        t38 = pc[c38]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 19, 38))
        rows38.append({"rep": rep, "class_f2": cl, "class_f274877906944": c38,
                       "t38": t38,
                       "n_points_f274877906944": 75557863725914323419137 + 274877906944 * t38,
                       "n_lines_f274877906944": nl})
    by38 = defaultdict(list)
    for r in rows38:
        by38[r["class_f274877906944"]].append(r["rep"])
    part38 = sorted(sorted(v) for v in by38.values())
    part16384 = sorted(sorted(v) for v in
                       f16384["f16384_frobenius_classes"]["class_to_reps"].values())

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

    for c in f4["f4_isomorphism_classes"]:
        m = c["members"]
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls38[cls_f2[r]] for r in v}) == 1 for v in components)

    out38 = {
        "q_from": 2,
        "q_to": 274877906944,
        "n_f2_orbits": 36,
        "rows": rows38,
        "f274877906944_frobenius_classes": {
            "n": len(by38),
            "sizes": {k: len(v) for k, v in sorted(by38.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by38.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f16384": part38 == part16384,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f274877906944"] for r in rows38).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f274877906944"] for r in rows38).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F4-isomorphisms (25 classes; persist since F4 subset "
                          "F274877906944); F524288 iso classes are not computed",
            "components": components,
            "each_component_inside_one_f274877906944_frobenius_class": True,
        },
        "bounds_f274877906944_classes": {
            "lower": len(by38),
            "upper": len(components),
            "statement": "%d <= N_F274877906944 <= %d (F274877906944-Frobenius "
                         "classes; F4 closure 25)" % (len(by38), len(components)),
        },
        "summary": {
            "t38_values": sorted(set(r["t38"] for r in rows38)),
            "min_points": min(r["n_points_f274877906944"] for r in rows38),
            "max_points": max(r["n_points_f274877906944"] for r in rows38),
            "n_orbits_with_27_f274877906944_lines": sum(
                1 for r in rows38 if r["n_lines_f274877906944"] == 27),
            "orbits_with_27_f274877906944_lines": sorted(
                r["rep"] for r in rows38 if r["n_lines_f274877906944"] == 27),
            "lower_bound_f274877906944_classes": len(by38),
            "upper_bound_f274877906944_classes": len(components),
            "partition_equals_f16384": part38 == part16384,
        },
        "checks": {
            "all_36_rows": len(rows38) == 36,
            "ten_f274877906944_frobenius_classes": len(by38) == 10,
            "partition_equals_f16384": part38 == part16384,
            "f4_closure_25_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16384_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f274877906944_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out38, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F137438953472 Frobenius classes:", len(by37), out37["f137438953472_frobenius_classes"]["sizes"])
    print("  partition == F128:", part37 == part128)
    print("  point hist:", out37["point_count_histogram"])
    print("  line hist:", out37["line_count_histogram"])
    print("  t37:", out37["summary"]["t37_values"])
    print("F274877906944 Frobenius classes:", len(by38), out38["f274877906944_frobenius_classes"]["sizes"])
    print("  partition == F16384:", part38 == part16384)
    print("  point hist:", out38["point_count_histogram"])
    print("  line hist:", out38["line_count_histogram"])
    print("  t38:", out38["summary"]["t38_values"])
    print("  27 orbits:", out38["summary"]["orbits_with_27_f274877906944_lines"])
    print("  closure:", len(components))
    return out37, out38


if __name__ == "__main__":
    main()
