"""F_36028797018963968 and F_72057594037927936 base changes of the 36 q=2 classes (K2997).

F36028797018963968 = F_{2^55} contains F32 (5|55) and F2048 (11|55).
  Frob = g^55.  55 mod d in {0,1,3,5,7} for the class orders
  (d=8,12 -> 7; d=10 -> 5; d=4 -> 3; d=6 -> 1).
  k=7 -> class(g) (g^7~g); k=5 -> power[5]; k=3 -> power[3]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t55; #F-lines = c1+5c5+11c11+55c55.
  Closure: F32-isomorphism classes (35 classes; persist since F32 subset F55)
  -> upper 35; lower = Frob classes.
  Claim: partition equals F34359738368 partition (F32 group).

F72057594037927936 = F_{2^56} contains F4 (2|56), F16 (4|56), F256 (8|56),
F128 (7|56), F16384 (14|56), F268435456 (28|56).
  Frob = g^56.  56 mod d in {0,1,2,6,8} for class orders
  (d=10 -> 6 [C25]; d=12 -> 8 [C13,C24]; d=3,6,9 -> 2; d=5 -> 1).
  k=6 -> power[6]; k=8 -> class(g^8)=power[2][power[4][c]]; k=2 -> power[2];
  k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t56; #F-lines = c1+2c2+4c4+7c7+8c8+14c14+28c28+56c56.
  Closure: union of F4-, F16-, F16384-isomorphism closures = 22 components
  -> 6 <= N <= 22.  (Note: F8 is NOT a subfield since 3 does not divide 56.)
  Claim: partition equals F4294967296 partition (F256 group).

Writes output/f36028797018963968_base_change_geometry.json,
       output/f72057594037927936_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q55 = 36028797018963968
Q56 = 72057594037927936


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(os.path.join(OUT, "f34359738368_base_change_geometry.json"), encoding="utf-8") as fh:
        f3435 = json.load(fh)
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    with open(os.path.join(OUT, "f4294967296_base_change_geometry.json"), encoding="utf-8") as fh:
        f4294 = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), encoding="utf-8") as fh:
        f16384 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F36028797018963968 ----------------
    cls55 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 55 % d
        if k == 0:
            cls55[c] = "C1"
        elif k == 7:
            cls55[c] = c
        else:
            cls55[c] = power[str(k)][c]
    b55 = Q55 * Q55 + 1
    rows55 = []
    for rep in reps:
        cl = cls_f2[rep]
        c55 = cls55[cl]
        t55 = pc[c55]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 5, 11, 55))
        rows55.append({"rep": rep, "class_f2": cl, "class_f36028797018963968": c55,
                       "t55": t55,
                       "n_points_f36028797018963968": b55 + Q55 * t55,
                       "n_lines_f36028797018963968": nl})
    by55 = defaultdict(list)
    for r in rows55:
        by55[r["class_f36028797018963968"]].append(r["rep"])
    part55 = sorted(sorted(v) for v in by55.values())
    part3435 = sorted(sorted(v) for v in
                      f3435["f34359738368_frobenius_classes"]["class_to_reps"].values())

    comps = []
    for m in f32["isomorphism_classes"]:
        mm = m["members"] if isinstance(m, dict) else m
        comps.append(set(mm))
    assert len(comps) == 35
    assert all(len({cls55[cls_f2[r]] for r in v}) == 1 for v in comps)
    components = sorted([sorted(v) for v in comps], key=lambda v: (-len(v), v))

    out55 = {
        "q_from": 2,
        "q_to": Q55,
        "n_f2_orbits": 36,
        "rows": rows55,
        "f36028797018963968_frobenius_classes": {
            "n": len(by55),
            "sizes": {k: len(v) for k, v in sorted(by55.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by55.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f34359738368": part55 == part3435,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f36028797018963968"] for r in rows55).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f36028797018963968"] for r in rows55).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F32-isomorphism classes (35, tangent-profile complete; "
                          "persist since F32 subset F36028797018963968); F2048 iso "
                          "classes are not computed",
            "components": components,
            "each_component_inside_one_f36028797018963968_frobenius_class": True,
        },
        "bounds_f36028797018963968_classes": {
            "lower": len(by55),
            "upper": len(components),
            "statement": "%d <= N_F36028797018963968 <= %d (F36028797018963968-Frobenius "
                         "classes; F32 closure 35)" % (len(by55), len(components)),
        },
        "summary": {
            "t55_values": sorted(set(r["t55"] for r in rows55)),
            "min_points": min(r["n_points_f36028797018963968"] for r in rows55),
            "max_points": max(r["n_points_f36028797018963968"] for r in rows55),
            "n_orbits_with_27_f36028797018963968_lines": sum(
                1 for r in rows55 if r["n_lines_f36028797018963968"] == 27),
            "orbits_with_27_f36028797018963968_lines": sorted(
                r["rep"] for r in rows55 if r["n_lines_f36028797018963968"] == 27),
            "lower_bound_f36028797018963968_classes": len(by55),
            "upper_bound_f36028797018963968_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows55) == 36,
            "seventeen_f36028797018963968_frobenius_classes": len(by55) == 17,
            "partition_equals_f34359738368": part55 == part3435,
            "closure_35_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f34359738368_base_change_geometry.json, "
                  "output/f32_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f36028797018963968_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out55, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F72057594037927936 ----------------
    cls8 = {c: power["2"][power["4"][c]] for c in labels}
    cls56 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 56 % d
        if k == 0:
            cls56[c] = "C1"
        elif k == 1:
            cls56[c] = c
        elif k == 8:
            cls56[c] = cls8[c]
        else:
            cls56[c] = power[str(k)][c]
    b56 = Q56 * Q56 + 1
    rows56 = []
    for rep in reps:
        cl = cls_f2[rep]
        c56 = cls56[cl]
        t56 = pc[c56]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 4, 7, 8, 14, 28, 56))
        rows56.append({"rep": rep, "class_f2": cl, "class_f72057594037927936": c56,
                       "t56": t56,
                       "n_points_f72057594037927936": b56 + Q56 * t56,
                       "n_lines_f72057594037927936": nl})
    by56 = defaultdict(list)
    for r in rows56:
        by56[r["class_f72057594037927936"]].append(r["rep"])
    part56 = sorted(sorted(v) for v in by56.values())
    part4294 = sorted(sorted(v) for v in
                      f4294["f4294967296_frobenius_classes"]["class_to_reps"].values())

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
    for c in f16["isomorphism_classes"]:
        m = c["members"] if isinstance(c, dict) else c
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    for comp in f16384["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components2 = sorted([sorted(v) for v in comp.values()],
                         key=lambda v: (-len(v), v))
    assert all(len({cls56[cls_f2[r]] for r in v}) == 1 for v in components2)

    out56 = {
        "q_from": 2,
        "q_to": Q56,
        "n_f2_orbits": 36,
        "rows": rows56,
        "f72057594037927936_frobenius_classes": {
            "n": len(by56),
            "sizes": {k: len(v) for k, v in sorted(by56.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by56.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f4294967296": part56 == part4294,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f72057594037927936"] for r in rows56).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f72057594037927936"] for r in rows56).items())},
        "isomorphism_closure": {
            "n_components": len(components2),
            "closure_of": "union of F4-, F16-, F16384-isomorphism closures (= 22); "
                          "F8 is NOT a subfield (3 does not divide 56); F128/"
                          "F268435456 iso classes not stored",
            "components": components2,
            "each_component_inside_one_f72057594037927936_frobenius_class": True,
        },
        "bounds_f72057594037927936_classes": {
            "lower": len(by56),
            "upper": len(components2),
            "statement": "%d <= N_F72057594037927936 <= %d (F72057594037927936-Frobenius "
                         "classes; F4/F16/F16384 closure 22)" % (len(by56), len(components2)),
        },
        "summary": {
            "t56_values": sorted(set(r["t56"] for r in rows56)),
            "min_points": min(r["n_points_f72057594037927936"] for r in rows56),
            "max_points": max(r["n_points_f72057594037927936"] for r in rows56),
            "n_orbits_with_27_f72057594037927936_lines": sum(
                1 for r in rows56 if r["n_lines_f72057594037927936"] == 27),
            "orbits_with_27_f72057594037927936_lines": sorted(
                r["rep"] for r in rows56 if r["n_lines_f72057594037927936"] == 27),
            "lower_bound_f72057594037927936_classes": len(by56),
            "upper_bound_f72057594037927936_classes": len(components2),
        },
        "checks": {
            "all_36_rows": len(rows56) == 36,
            "six_f72057594037927936_frobenius_classes": len(by56) == 6,
            "partition_equals_f4294967296": part56 == part4294,
            "closure_22_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4294967296_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json, output/f16_isomorphism_classes_final.json, "
                  "output/f16384_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f72057594037927936_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out56, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F36028797018963968 Frobenius classes:", len(by55), out55["f36028797018963968_frobenius_classes"]["sizes"])
    print("  partition == F34359738368:", part55 == part3435)
    print("  point hist:", out55["point_count_histogram"])
    print("  line hist:", out55["line_count_histogram"])
    print("  t55:", out55["summary"]["t55_values"])
    print("  27 orbits:", out55["summary"]["orbits_with_27_f36028797018963968_lines"])
    print("  closure:", len(components))
    print("F72057594037927936 Frobenius classes:", len(by56), out56["f72057594037927936_frobenius_classes"]["sizes"])
    print("  partition == F4294967296:", part56 == part4294)
    print("  point hist:", out56["point_count_histogram"])
    print("  line hist:", out56["line_count_histogram"])
    print("  t56:", out56["summary"]["t56_values"])
    print("  27 orbits:", out56["summary"]["orbits_with_27_f72057594037927936_lines"])
    print("  closure:", len(components2))
    return out55, out56


if __name__ == "__main__":
    main()
