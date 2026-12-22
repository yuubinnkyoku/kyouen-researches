"""F_2147483648 and F_4294967296 base changes of the 36 q=2 isomorphism classes (K2984).

F2147483648 = F_{2^31} (31 prime: only F2 among our fields is a subfield).
  F2147483648-Frobenius = g^31.  31 mod d in {0,1,3,4,7} for the class orders
  (d=8,12 -> 7; d=9 -> 4; d=4 -> 3).
  k=7 -> class(g) (g^7~g, K2972); k=4 -> power[4]; k=3 -> power[3];
  k=1 -> c; k=0 -> C1.
  #X(F2147483648) = 2147483648^2+1+2147483648*t31 = 4611686018427387905+2147483648*t31.
  #F2147483648-lines = c1 (no order divisible by 31).
  Claim: partition equals the F128 partition.

F4294967296 = F_{2^32} contains F4, F16, F256, F65536.
  F4294967296-Frobenius = g^32 = (g^16)^2; class(g^16) = power[2][power[2][power[4][c]]]
  (K2975/F65536), so cls32 = power[2][class(g^16)].
  #X(F4294967296) = 4294967296^2+1+4294967296*t32 = 18446744073709551617+4294967296*t32.
  #F4294967296-lines = c1+2c2+4c4+8c8+16c16+32c32.
  Closure: F16-iso (22 classes) persists -> upper 22; lower = Frob classes.
  Claim: partition equals F256 (=F65536) partition.

Writes output/f2147483648_base_change_geometry.json,
       output/f4294967296_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f256_base_change_geometry.json"), encoding="utf-8") as fh:
        f256 = json.load(fh)
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F2147483648 ----------------
    cls31 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 31 % d
        if k == 0:
            cls31[c] = "C1"
        elif k == 7:
            cls31[c] = c
        else:
            cls31[c] = power[str(k)][c]
    rows31 = []
    for rep in reps:
        cl = cls_f2[rep]
        c31 = cls31[cl]
        t31 = pc[c31]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 31 * cc.get(31, 0)
        rows31.append({"rep": rep, "class_f2": cl, "class_f2147483648": c31,
                       "t31": t31,
                       "n_points_f2147483648": 4611686018427387905 + 2147483648 * t31,
                       "n_lines_f2147483648": nl})
    by31 = defaultdict(list)
    for r in rows31:
        by31[r["class_f2147483648"]].append(r["rep"])
    part31 = sorted(sorted(v) for v in by31.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out31 = {
        "q_from": 2,
        "q_to": 2147483648,
        "n_f2_orbits": 36,
        "rows": rows31,
        "f2147483648_frobenius_classes": {
            "n": len(by31),
            "sizes": {k: len(v) for k, v in sorted(by31.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by31.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part31 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f2147483648"] for r in rows31).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f2147483648"] for r in rows31).items())},
        "summary": {
            "t31_values": sorted(set(r["t31"] for r in rows31)),
            "min_points": min(r["n_points_f2147483648"] for r in rows31),
            "max_points": max(r["n_points_f2147483648"] for r in rows31),
            "n_orbits_with_27_f2147483648_lines": sum(
                1 for r in rows31 if r["n_lines_f2147483648"] == 27),
            "orbits_with_27_f2147483648_lines": sorted(
                r["rep"] for r in rows31 if r["n_lines_f2147483648"] == 27),
            "lower_bound_f2147483648_classes": len(by31),
            "upper_bound_f2147483648_classes": 36,
        },
        "bounds_f2147483648_classes": {
            "lower": len(by31),
            "upper": 36,
            "statement": "%d <= N_F2147483648 <= 36 (F2147483648-Frobenius classes; "
                         "trivial upper bound — F2147483648 has only F2 as subfield "
                         "of our fields)" % len(by31),
        },
        "checks": {
            "all_36_rows": len(rows31) == 36,
            "eighteen_f2147483648_frobenius_classes": len(by31) == 18,
            "partition_equals_f128": part31 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f2147483648_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out31, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F4294967296 ----------------
    cls16 = {c: power["2"][power["2"][power["4"][c]]] for c in labels}
    cls32 = {c: power["2"][cls16[c]] for c in labels}
    rows32 = []
    for rep in reps:
        cl = cls_f2[rep]
        c32 = cls32[cl]
        t32 = pc[c32]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 4, 8, 16, 32))
        rows32.append({"rep": rep, "class_f2": cl, "class_f4294967296": c32,
                       "t32": t32,
                       "n_points_f4294967296": 18446744073709551617 + 4294967296 * t32,
                       "n_lines_f4294967296": nl})
    by32 = defaultdict(list)
    for r in rows32:
        by32[r["class_f4294967296"]].append(r["rep"])
    part32 = sorted(sorted(v) for v in by32.values())
    part256 = sorted(sorted(v) for v in
                     f256["f256_frobenius_classes"]["class_to_reps"].values())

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
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls32[cls_f2[r]] for r in v}) == 1 for v in components)

    out32 = {
        "q_from": 2,
        "q_to": 4294967296,
        "n_f2_orbits": 36,
        "rows": rows32,
        "f4294967296_frobenius_classes": {
            "n": len(by32),
            "sizes": {k: len(v) for k, v in sorted(by32.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by32.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f256": part32 == part256,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f4294967296"] for r in rows32).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f4294967296"] for r in rows32).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F16-isomorphisms (22 classes; persist since F16 subset "
                          "F4294967296); F256/F65536 iso classes are not computed",
            "components": components,
            "each_component_inside_one_f4294967296_frobenius_class": True,
        },
        "bounds_f4294967296_classes": {
            "lower": len(by32),
            "upper": len(components),
            "statement": "%d <= N_F4294967296 <= %d (F4294967296-Frobenius classes; "
                         "F16 closure 22)" % (len(by32), len(components)),
        },
        "summary": {
            "t32_values": sorted(set(r["t32"] for r in rows32)),
            "min_points": min(r["n_points_f4294967296"] for r in rows32),
            "max_points": max(r["n_points_f4294967296"] for r in rows32),
            "n_orbits_with_27_f4294967296_lines": sum(
                1 for r in rows32 if r["n_lines_f4294967296"] == 27),
            "orbits_with_27_f4294967296_lines": sorted(
                r["rep"] for r in rows32 if r["n_lines_f4294967296"] == 27),
            "lower_bound_f4294967296_classes": len(by32),
            "upper_bound_f4294967296_classes": len(components),
            "partition_equals_f256": part32 == part256,
        },
        "checks": {
            "all_36_rows": len(rows32) == 36,
            "six_f4294967296_frobenius_classes": len(by32) == 6,
            "partition_equals_f256": part32 == part256,
            "closure_22_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f256_base_change_geometry.json, "
                  "output/f16_isomorphism_classes_final.json",
    }
    with open(os.path.join(OUT, "f4294967296_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out32, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F2147483648 Frobenius classes:", len(by31), out31["f2147483648_frobenius_classes"]["sizes"])
    print("  partition == F128:", part31 == part128)
    print("  point hist:", out31["point_count_histogram"])
    print("  line hist:", out31["line_count_histogram"])
    print("  t31:", out31["summary"]["t31_values"])
    print("F4294967296 Frobenius classes:", len(by32), out32["f4294967296_frobenius_classes"]["sizes"])
    print("  partition == F256:", part32 == part256)
    print("  point hist:", out32["point_count_histogram"])
    print("  line hist:", out32["line_count_histogram"])
    print("  t32:", out32["summary"]["t32_values"])
    print("  27 orbits:", out32["summary"]["orbits_with_27_f4294967296_lines"])
    print("  closure:", len(components))
    return out31, out32


if __name__ == "__main__":
    main()
