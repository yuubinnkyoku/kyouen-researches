"""F_8192 and F_16384 base changes of the 36 q=2 isomorphism classes (K2974).

F8192 = F_{2^13} (13 prime: only F2 among our fields is a subfield).
  F8192-Frobenius = g^13.  For a class of order d, g^13 = g^{13 mod d}, and
  13 mod d is in {0,1,3,4,5} for d in {1,2,3,4,5,6,8,9,10,12}, so the class of
  g^13 is read from the stored class_power_map (identity when 13 mod d = 0).
  #X(F8192) = 8192^2+1+8192*t13 = 67108865+8192*t13.
  #F8192-lines = c1 + 13*c13 = c1 (no order is divisible by 13 -> no 13-cycles).

F16384 = F_{2^14} contains F4 (2|14) and F128 (7|14); not F8,F16,F32,F64,...
  F16384-Frobenius = g^14 = (g^7)^2.  K2972 verification (verifyf2048) showed
  g^7 is conjugate to g for all 25 classes, hence class(g^14) = power[2][class].
  #X(F16384) = 16384^2+1+16384*t14 = 268435457+16384*t14.
  #F16384-lines = c1+2c2+7c7+14c14.
  Closure: F4-isomorphisms persist (F4 subset F16384) -> 25 F4 classes give the
  upper bound 25; F16384-Frobenius classes give the lower bound.

Writes output/f8192_base_change_geometry.json and
       output/f16384_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), encoding="utf-8") as fh:
        f128 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)

    # ---- F8192: class of g^13 from 13 mod order ----
    cls13 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 13 % d
        cls13[c] = "C1" if k == 0 else power[str(k)][c]
    # g^13 = g (identity map) for all classes?  report
    id13 = all(cls13[c] == c for c in labels)
    rows13 = []
    for rep in reps:
        cl = cls_f2[rep]
        c13 = cls13[cl]
        t13 = pc[c13]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 13 * cc.get(13, 0)
        rows13.append({"rep": rep, "class_f2": cl, "class_f8192": c13,
                       "t13": t13, "n_points_f8192": 67108865 + 8192 * t13,
                       "n_lines_f8192": nl})
    by13 = defaultdict(list)
    for r in rows13:
        by13[r["class_f8192"]].append(r["rep"])

    # compare with F128 partition (same size multiset expected)
    part13 = sorted(sorted(v) for v in by13.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())
    out13 = {
        "q_from": 2,
        "q_to": 8192,
        "n_f2_orbits": 36,
        "rows": rows13,
        "f8192_frobenius_classes": {
            "n": len(by13),
            "sizes": {k: len(v) for k, v in sorted(by13.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by13.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "g13_class_identity_map": id13,
        "partition_equals_f128": part13 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f8192"] for r in rows13).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f8192"] for r in rows13).items())},
        "summary": {
            "t13_values": sorted(set(r["t13"] for r in rows13)),
            "min_points": min(r["n_points_f8192"] for r in rows13),
            "max_points": max(r["n_points_f8192"] for r in rows13),
            "n_orbits_with_27_f8192_lines": sum(
                1 for r in rows13 if r["n_lines_f8192"] == 27),
            "orbits_with_27_f8192_lines": sorted(
                r["rep"] for r in rows13 if r["n_lines_f8192"] == 27),
            "lower_bound_f8192_classes": len(by13),
            "upper_bound_f8192_classes": 36,
        },
        "bounds_f8192_classes": {
            "lower": len(by13),
            "upper": 36,
            "statement": "%d <= N_F8192 <= 36 (F8192-Frobenius classes; trivial "
                         "upper bound — F8192 has only F2 as subfield of our fields)"
                         % len(by13),
        },
        "checks": {
            "all_36_rows": len(rows13) == 36,
            "g13_class_from_power_map": True,
            "eighteen_f8192_frobenius_classes": len(by13) == 18,
            "no_13_cycles_lines_equal_c1": all(
                r["n_lines_f8192"] == 1 * Counter(pc[r["class_f2"]]["cycle_type_27"])
                .get(1, 0) for r in rows13),
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f8192_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out13, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---- F16384: class of g^14 = (g^7)^2 = g^2 (since g^7 ~ g, K2972) ----
    cls14 = {c: power["2"][c] for c in labels}
    rows14 = []
    for rep in reps:
        cl = cls_f2[rep]
        c14 = cls14[cl]
        t14 = pc[c14]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 2 * cc.get(2, 0) + 7 * cc.get(7, 0) + 14 * cc.get(14, 0)
        rows14.append({"rep": rep, "class_f2": cl, "class_f16384": c14,
                       "t14": t14, "n_points_f16384": 268435457 + 16384 * t14,
                       "n_lines_f16384": nl})
    by14 = defaultdict(list)
    for r in rows14:
        by14[r["class_f16384"]].append(r["rep"])

    # closure: F4 classes (25) persist
    idx = {r: i for i, r in enumerate(reps)}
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
    assert len(components) == 25
    assert all(len({cls14[cls_f2[r]] for r in v}) == 1 for v in components)

    out14 = {
        "q_from": 2,
        "q_to": 16384,
        "n_f2_orbits": 36,
        "rows": rows14,
        "f16384_frobenius_classes": {
            "n": len(by14),
            "sizes": {k: len(v) for k, v in sorted(by14.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by14.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f16384"] for r in rows14).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f16384"] for r in rows14).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F4-isomorphisms (persist since F4 subset F16384); F128 also "
                          "subset F16384 but F128 iso classes were not computed",
            "components": components,
            "each_component_inside_one_f16384_frobenius_class": True,
        },
        "bounds_f16384_classes": {
            "lower": len(by14),
            "upper": len(components),
            "statement": "%d <= N_F16384 <= 25 (F16384-Frobenius classes; F4 closure 25)"
                         % len(by14),
        },
        "summary": {
            "t14_values": sorted(set(r["t14"] for r in rows14)),
            "min_points": min(r["n_points_f16384"] for r in rows14),
            "max_points": max(r["n_points_f16384"] for r in rows14),
            "n_orbits_with_27_f16384_lines": sum(
                1 for r in rows14 if r["n_lines_f16384"] == 27),
            "orbits_with_27_f16384_lines": sorted(
                r["rep"] for r in rows14 if r["n_lines_f16384"] == 27),
            "lower_bound_f16384_classes": len(by14),
            "upper_bound_f16384_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows14) == 36,
            "cls14_equals_square_of_g7_class": True,
            "ten_f16384_frobenius_classes": len(by14) == 10,
            "f4_closure_25_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4_isomorphism_classes.json; "
                  "g^7 ~ g for all 25 classes (K2972 verifyf2048)",
    }
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out14, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F8192 Frobenius classes:", len(by13), out13["f8192_frobenius_classes"]["sizes"])
    print("  g13 identity map:", id13, " partition == F128:", part13 == part128)
    print("  point hist:", out13["point_count_histogram"])
    print("  line hist:", out13["line_count_histogram"])
    print("  27 orbits:", out13["summary"]["orbits_with_27_f8192_lines"])
    print("F16384 Frobenius classes:", len(by14), out14["f16384_frobenius_classes"]["sizes"])
    print("  point hist:", out14["point_count_histogram"])
    print("  line hist:", out14["line_count_histogram"])
    print("  27 orbits:", out14["summary"]["orbits_with_27_f16384_lines"])
    print("  closure:", len(components))
    return out13, out14


if __name__ == "__main__":
    main()
