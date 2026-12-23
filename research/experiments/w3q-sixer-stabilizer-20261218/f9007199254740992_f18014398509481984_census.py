"""F_9007199254740992 and F_18014398509481984 base changes of the 36 q=2 classes (K2996).

F9007199254740992 = F_{2^53} (53 prime: only F2 among our fields is a subfield).
  Frob = g^53.  53 mod d in {0,1,2,3,5,8} for the class orders
  (d=9 -> 8; d=6,8,12 -> 5; d=5,10 -> 3; d=4 -> 1).
  k=8 -> class(g^8)=power[2][power[4][c]]; k=5 -> power[5]; k=3 -> power[3];
  k=2 -> power[2]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t53; #F-lines = c1.
  Claim: partition equals the F128 partition.

F18014398509481984 = F_{2^54} contains F4 (2|54), F8 (3|54), F64 (6|54),
F512 (9|54), F262144 (18|54), F134217728 (27|54).
  Frob = g^54.  54 mod d in {0,2,4,6} for the class orders
  (d=8,12 -> 6; d=5,10 -> 4; d=4 -> 2; d=1,2,3,6,9 -> 0).
  k=6 -> power[6]; k=4 -> power[4]; k=2 -> power[2]; k=0 -> C1.
  #X = q^2+1+q*t54; #F-lines = c1+2c2+3c3+6c6+9c9+18c18+27c27+54c54.
  Closure: union of F4-, F8-, F64-, F262144-isomorphism closures = 21 components
  -> 5 <= N <= 21.  (F512/F134217728 iso data not stored.)
  Claim: partition equals the F262144 partition (5 classes).

Writes output/f9007199254740992_base_change_geometry.json,
       output/f18014398509481984_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q53 = 9007199254740992
Q54 = 18014398509481984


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
    with open(os.path.join(OUT, "f262144_base_change_geometry.json"), encoding="utf-8") as fh:
        f262144 = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), encoding="utf-8") as fh:
        f64 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F9007199254740992 ----------------
    cls8 = {c: power["2"][power["4"][c]] for c in labels}
    cls53 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 53 % d
        if k == 0:
            cls53[c] = "C1"
        elif k == 8:
            cls53[c] = cls8[c]
        else:
            cls53[c] = power[str(k)][c]
    b53 = Q53 * Q53 + 1
    rows53 = []
    for rep in reps:
        cl = cls_f2[rep]
        c53 = cls53[cl]
        t53 = pc[c53]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 53 * cc.get(53, 0)
        rows53.append({"rep": rep, "class_f2": cl, "class_f9007199254740992": c53,
                       "t53": t53,
                       "n_points_f9007199254740992": b53 + Q53 * t53,
                       "n_lines_f9007199254740992": nl})
    by53 = defaultdict(list)
    for r in rows53:
        by53[r["class_f9007199254740992"]].append(r["rep"])
    part53 = sorted(sorted(v) for v in by53.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out53 = {
        "q_from": 2,
        "q_to": Q53,
        "n_f2_orbits": 36,
        "rows": rows53,
        "f9007199254740992_frobenius_classes": {
            "n": len(by53),
            "sizes": {k: len(v) for k, v in sorted(by53.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by53.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part53 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f9007199254740992"] for r in rows53).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f9007199254740992"] for r in rows53).items())},
        "summary": {
            "t53_values": sorted(set(r["t53"] for r in rows53)),
            "min_points": min(r["n_points_f9007199254740992"] for r in rows53),
            "max_points": max(r["n_points_f9007199254740992"] for r in rows53),
            "n_orbits_with_27_f9007199254740992_lines": sum(
                1 for r in rows53 if r["n_lines_f9007199254740992"] == 27),
            "orbits_with_27_f9007199254740992_lines": sorted(
                r["rep"] for r in rows53 if r["n_lines_f9007199254740992"] == 27),
            "lower_bound_f9007199254740992_classes": len(by53),
            "upper_bound_f9007199254740992_classes": 36,
        },
        "bounds_f9007199254740992_classes": {
            "lower": len(by53),
            "upper": 36,
            "statement": "%d <= N_F9007199254740992 <= 36 (F9007199254740992-Frobenius "
                         "classes; trivial upper bound — F9007199254740992 has only F2 "
                         "as subfield of our fields)" % len(by53),
        },
        "checks": {
            "all_36_rows": len(rows53) == 36,
            "eighteen_f9007199254740992_frobenius_classes": len(by53) == 18,
            "partition_equals_f128": part53 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f9007199254740992_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out53, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F18014398509481984 ----------------
    cls54 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 54 % d
        cls54[c] = "C1" if k == 0 else power[str(k)][c]
    b54 = Q54 * Q54 + 1
    rows54 = []
    for rep in reps:
        cl = cls_f2[rep]
        c54 = cls54[cl]
        t54 = pc[c54]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 6, 9, 18, 27, 54))
        rows54.append({"rep": rep, "class_f2": cl, "class_f18014398509481984": c54,
                       "t54": t54,
                       "n_points_f18014398509481984": b54 + Q54 * t54,
                       "n_lines_f18014398509481984": nl})
    by54 = defaultdict(list)
    for r in rows54:
        by54[r["class_f18014398509481984"]].append(r["rep"])
    part54 = sorted(sorted(v) for v in by54.values())
    part262144 = sorted(sorted(v) for v in
                       f262144["f262144_frobenius_classes"]["class_to_reps"].values())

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
    for grp in f8["f8_tangent_profile"]["collision_groups"]:
        for x in grp[1:]:
            union(idx[grp[0]], idx[x])
    for d in (f64, f262144):
        for comp in d["isomorphism_closure"]["components"]:
            for x in comp[1:]:
                union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls54[cls_f2[r]] for r in v}) == 1 for v in components)

    out54 = {
        "q_from": 2,
        "q_to": Q54,
        "n_f2_orbits": 36,
        "rows": rows54,
        "f18014398509481984_frobenius_classes": {
            "n": len(by54),
            "sizes": {k: len(v) for k, v in sorted(by54.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by54.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f262144": part54 == part262144,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f18014398509481984"] for r in rows54).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f18014398509481984"] for r in rows54).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "union of F4-, F8-, F64-, F262144-isomorphism closures "
                          "(= F262144 closure 21); F512/F134217728 iso data not stored",
            "components": components,
            "each_component_inside_one_f18014398509481984_frobenius_class": True,
        },
        "bounds_f18014398509481984_classes": {
            "lower": len(by54),
            "upper": len(components),
            "statement": "%d <= N_F18014398509481984 <= %d (F18014398509481984-Frobenius "
                         "classes; F262144 closure 21)" % (len(by54), len(components)),
        },
        "summary": {
            "t54_values": sorted(set(r["t54"] for r in rows54)),
            "min_points": min(r["n_points_f18014398509481984"] for r in rows54),
            "max_points": max(r["n_points_f18014398509481984"] for r in rows54),
            "n_orbits_with_27_f18014398509481984_lines": sum(
                1 for r in rows54 if r["n_lines_f18014398509481984"] == 27),
            "orbits_with_27_f18014398509481984_lines": sorted(
                r["rep"] for r in rows54 if r["n_lines_f18014398509481984"] == 27),
            "lower_bound_f18014398509481984_classes": len(by54),
            "upper_bound_f18014398509481984_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows54) == 36,
            "five_f18014398509481984_frobenius_classes": len(by54) == 5,
            "partition_equals_f262144": part54 == part262144,
            "closure_21_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f262144_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json, output/f8_base_change_geometry.json, "
                  "output/f64_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f18014398509481984_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out54, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F9007199254740992 Frobenius classes:", len(by53), out53["f9007199254740992_frobenius_classes"]["sizes"])
    print("  partition == F128:", part53 == part128)
    print("  point hist:", out53["point_count_histogram"])
    print("  line hist:", out53["line_count_histogram"])
    print("  t53:", out53["summary"]["t53_values"])
    print("F18014398509481984 Frobenius classes:", len(by54), out54["f18014398509481984_frobenius_classes"]["sizes"])
    print("  partition == F262144:", part54 == part262144)
    print("  point hist:", out54["point_count_histogram"])
    print("  line hist:", out54["line_count_histogram"])
    print("  t54:", out54["summary"]["t54_values"])
    print("  27 orbits:", out54["summary"]["orbits_with_27_f18014398509481984_lines"])
    print("  closure:", len(components))
    return out53, out54


if __name__ == "__main__":
    main()
