"""F_9223372036854775808 and F_18446744073709551616 base changes of the 36 q=2 classes (K3002).

F9223372036854775808 = F_{2^63} contains F8 (3|63), F128 (7|63), F512 (9|63),
F2097152 (21|63).
  Frob = g^63.  63 mod d in {0,1,3,7} for class orders
  (d=8 -> 7; d=4,5,6,10,12 -> 3; d=2 -> 1).
  k=7 -> class(g) (g^7~g); k=3 -> power[3]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t63; #F-lines = c1+3c3+7c7+9c9+21c21+63c63.
  Closure: F8-isomorphism (30) / F2097152 closure (30) union = 30 components;
  F128/F512 iso data not stored -> 11 <= N <= 30.

F18446744073709551616 = F_{2^64} contains F4 (2|64), F16 (4|64), F256 (8|64),
F65536 (16|64), F4294967296 (32|64).
  Frob = g^64.  64 mod d in {0,1,4} for class orders (d=5,6,10,12 -> 4; d=3,9 -> 1).
  k=4 -> power[4]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t64; #F-lines = c1+2c2+4c4+8c8+16c16+32c32+64c64.
  Closure: union of F4-, F16-, F65536-, F4294967296-isomorphism closures
  = 22 components -> 6 <= N <= 22.

Writes output/f9223372036854775808_base_change_geometry.json,
       output/f18446744073709551616_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q63 = 9223372036854775808
Q64 = 18446744073709551616


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(os.path.join(OUT, "f4294967296_base_change_geometry.json"), encoding="utf-8") as fh:
        f4294 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F9223372036854775808 ----------------
    cls63 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 63 % d
        if k == 0:
            cls63[c] = "C1"
        elif k == 7:
            cls63[c] = c
        else:
            cls63[c] = power[str(k)][c]
    b63 = Q63 * Q63 + 1
    rows63 = []
    for rep in reps:
        cl = cls_f2[rep]
        c63 = cls63[cl]
        t63 = pc[c63]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 3, 7, 9, 21, 63))
        rows63.append({"rep": rep, "class_f2": cl, "class_f9223372036854775808": c63,
                       "t63": t63,
                       "n_points_f9223372036854775808": b63 + Q63 * t63,
                       "n_lines_f9223372036854775808": nl})
    by63 = defaultdict(list)
    for r in rows63:
        by63[r["class_f9223372036854775808"]].append(r["rep"])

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

    with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    for grp in f8["f8_tangent_profile"]["collision_groups"]:
        for x in grp[1:]:
            union(idx[grp[0]], idx[x])
    with open(os.path.join(OUT, "f2097152_base_change_geometry.json"), encoding="utf-8") as fh:
        f2097 = json.load(fh)
    for comp in f2097["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls63[cls_f2[r]] for r in v}) == 1 for v in components)

    out63 = {
        "q_from": 2,
        "q_to": Q63,
        "n_f2_orbits": 36,
        "rows": rows63,
        "f9223372036854775808_frobenius_classes": {
            "n": len(by63),
            "sizes": {k: len(v) for k, v in sorted(by63.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by63.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f9223372036854775808"] for r in rows63).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f9223372036854775808"] for r in rows63).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "union of F8-isomorphism (tangent profile) and F2097152 "
                          "closure = 30 components; F128/F512 iso data not stored",
            "components": components,
            "each_component_inside_one_f9223372036854775808_frobenius_class": True,
        },
        "bounds_f9223372036854775808_classes": {
            "lower": len(by63),
            "upper": len(components),
            "statement": "%d <= N_F9223372036854775808 <= %d (F9223372036854775808-Frobenius "
                         "classes; closure 30)" % (len(by63), len(components)),
        },
        "summary": {
            "t63_values": sorted(set(r["t63"] for r in rows63)),
            "min_points": min(r["n_points_f9223372036854775808"] for r in rows63),
            "max_points": max(r["n_points_f9223372036854775808"] for r in rows63),
            "n_orbits_with_27_f9223372036854775808_lines": sum(
                1 for r in rows63 if r["n_lines_f9223372036854775808"] == 27),
            "orbits_with_27_f9223372036854775808_lines": sorted(
                r["rep"] for r in rows63 if r["n_lines_f9223372036854775808"] == 27),
            "lower_bound_f9223372036854775808_classes": len(by63),
            "upper_bound_f9223372036854775808_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows63) == 36,
            "eleven_f9223372036854775808_frobenius_classes": len(by63) == 11,
            "closure_30_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f8_base_change_geometry.json, "
                  "output/f2097152_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f9223372036854775808_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out63, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F18446744073709551616 ----------------
    cls64 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 64 % d
        if k == 0:
            cls64[c] = "C1"
        elif k == 1:
            cls64[c] = c
        else:
            cls64[c] = power[str(k)][c]
    b64 = Q64 * Q64 + 1
    rows64 = []
    for rep in reps:
        cl = cls_f2[rep]
        c64 = cls64[cl]
        t64 = pc[c64]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 4, 8, 16, 32, 64))
        rows64.append({"rep": rep, "class_f2": cl, "class_f18446744073709551616": c64,
                       "t64": t64,
                       "n_points_f18446744073709551616": b64 + Q64 * t64,
                       "n_lines_f18446744073709551616": nl})
    by64 = defaultdict(list)
    for r in rows64:
        by64[r["class_f18446744073709551616"]].append(r["rep"])
    part64 = sorted(sorted(v) for v in by64.values())
    part4294 = sorted(sorted(v) for v in
                      f4294["f4294967296_frobenius_classes"]["class_to_reps"].values())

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

    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    for c in f4["f4_isomorphism_classes"]:
        m = c["members"]
        for x in m[1:]:
            union2(idx[m[0]], idx[x])
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    for c in f16["isomorphism_classes"]:
        m = c["members"] if isinstance(c, dict) else c
        for x in m[1:]:
            union2(idx[m[0]], idx[x])
    for fn in ("f65536_base_change_geometry.json", "f4294967296_base_change_geometry.json"):
        with open(os.path.join(OUT, fn), encoding="utf-8") as fh:
            d = json.load(fh)
        for comp in d["isomorphism_closure"]["components"]:
            for x in comp[1:]:
                union2(idx[comp[0]], idx[x])
    comp2 = defaultdict(list)
    for r in reps:
        comp2[find2(idx[r])].append(r)
    components2 = sorted([sorted(v) for v in comp2.values()],
                         key=lambda v: (-len(v), v))
    assert all(len({cls64[cls_f2[r]] for r in v}) == 1 for v in components2)

    out64 = {
        "q_from": 2,
        "q_to": Q64,
        "n_f2_orbits": 36,
        "rows": rows64,
        "f18446744073709551616_frobenius_classes": {
            "n": len(by64),
            "sizes": {k: len(v) for k, v in sorted(by64.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by64.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f4294967296": part64 == part4294,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f18446744073709551616"] for r in rows64).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f18446744073709551616"] for r in rows64).items())},
        "isomorphism_closure": {
            "n_components": len(components2),
            "closure_of": "union of F4-, F16-, F65536-, F4294967296-isomorphism closures "
                          "= 22 components; F256 iso data not stored",
            "components": components2,
            "each_component_inside_one_f18446744073709551616_frobenius_class": True,
        },
        "bounds_f18446744073709551616_classes": {
            "lower": len(by64),
            "upper": len(components2),
            "statement": "%d <= N_F18446744073709551616 <= %d (F18446744073709551616-Frobenius "
                         "classes; closure 22)" % (len(by64), len(components2)),
        },
        "summary": {
            "t64_values": sorted(set(r["t64"] for r in rows64)),
            "min_points": min(r["n_points_f18446744073709551616"] for r in rows64),
            "max_points": max(r["n_points_f18446744073709551616"] for r in rows64),
            "n_orbits_with_27_f18446744073709551616_lines": sum(
                1 for r in rows64 if r["n_lines_f18446744073709551616"] == 27),
            "orbits_with_27_f18446744073709551616_lines": sorted(
                r["rep"] for r in rows64 if r["n_lines_f18446744073709551616"] == 27),
            "lower_bound_f18446744073709551616_classes": len(by64),
            "upper_bound_f18446744073709551616_classes": len(components2),
        },
        "checks": {
            "all_36_rows": len(rows64) == 36,
            "six_f18446744073709551616_frobenius_classes": len(by64) == 6,
            "partition_equals_f4294967296": part64 == part4294,
            "closure_22_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4294967296_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json, output/f16_isomorphism_classes_final.json, "
                  "output/f65536_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f18446744073709551616_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out64, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F9223372036854775808 Frobenius classes:", len(by63), out63["f9223372036854775808_frobenius_classes"]["sizes"])
    print("  point hist:", out63["point_count_histogram"])
    print("  line hist:", out63["line_count_histogram"])
    print("  t63:", out63["summary"]["t63_values"])
    print("  27 orbits:", out63["summary"]["orbits_with_27_f9223372036854775808_lines"])
    print("  closure:", len(components))
    print("F18446744073709551616 Frobenius classes:", len(by64), out64["f18446744073709551616_frobenius_classes"]["sizes"])
    print("  partition == F4294967296:", part64 == part4294)
    print("  point hist:", out64["point_count_histogram"])
    print("  line hist:", out64["line_count_histogram"])
    print("  t64:", out64["summary"]["t64_values"])
    print("  27 orbits:", out64["summary"]["orbits_with_27_f18446744073709551616_lines"])
    print("  closure:", len(components2))
    return out63, out64


if __name__ == "__main__":
    main()
