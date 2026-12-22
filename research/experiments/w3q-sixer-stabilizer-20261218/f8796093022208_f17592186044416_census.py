"""F_8796093022208 and F_17592186044416 base changes of the 36 q=2 classes (K2991).

F8796093022208 = F_{2^43} (43 prime: only F2 among our fields is a subfield).
  F8796093022208-Frobenius = g^43.  43 mod d in {0,1,3,7} for the class orders
  (d=9,12 -> 7; d=4,8,10 -> 3; d=2,3,6 -> 1).
  k=7 -> class(g^7)=class(g) (K2974); k=3 -> power[3]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t43; #F-lines = c1 (no order divisible by 43).
  Claim: partition equals the F128 partition.

F17592186044416 = F_{2^44} contains F4 (2|44), F16 (4|44), F2048 (11|44), F4194304 (22|44).
  Frob = g^44 = (g^22)^2; class(g^22)=class(g^2) (K2980: g^22~g^2), so
  cls44 = power[2][power[2][c]] (= g^4 class).
  #X = q^2+1+q*t44; #F-lines = c1+2c2+4c4+11c11+22c22+44c44.
  Closure: F4-isomorphism classes (25) persist -> upper 25; lower = Frob classes.

Writes output/f8796093022208_base_change_geometry.json,
       output/f17592186044416_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q43 = 8796093022208
Q44 = 17592186044416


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
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F8796093022208 ----------------
    cls43 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 43 % d
        if k == 0:
            cls43[c] = "C1"
        elif k == 7:
            cls43[c] = c
        else:
            cls43[c] = power[str(k)][c]
    b43 = Q43 * Q43 + 1
    rows43 = []
    for rep in reps:
        cl = cls_f2[rep]
        c43 = cls43[cl]
        t43 = pc[c43]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 43 * cc.get(43, 0)
        rows43.append({"rep": rep, "class_f2": cl, "class_f8796093022208": c43,
                       "t43": t43,
                       "n_points_f8796093022208": b43 + Q43 * t43,
                       "n_lines_f8796093022208": nl})
    by43 = defaultdict(list)
    for r in rows43:
        by43[r["class_f8796093022208"]].append(r["rep"])
    part43 = sorted(sorted(v) for v in by43.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out43 = {
        "q_from": 2,
        "q_to": Q43,
        "n_f2_orbits": 36,
        "rows": rows43,
        "f8796093022208_frobenius_classes": {
            "n": len(by43),
            "sizes": {k: len(v) for k, v in sorted(by43.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by43.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part43 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f8796093022208"] for r in rows43).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f8796093022208"] for r in rows43).items())},
        "summary": {
            "t43_values": sorted(set(r["t43"] for r in rows43)),
            "min_points": min(r["n_points_f8796093022208"] for r in rows43),
            "max_points": max(r["n_points_f8796093022208"] for r in rows43),
            "n_orbits_with_27_f8796093022208_lines": sum(
                1 for r in rows43 if r["n_lines_f8796093022208"] == 27),
            "orbits_with_27_f8796093022208_lines": sorted(
                r["rep"] for r in rows43 if r["n_lines_f8796093022208"] == 27),
            "lower_bound_f8796093022208_classes": len(by43),
            "upper_bound_f8796093022208_classes": 36,
        },
        "bounds_f8796093022208_classes": {
            "lower": len(by43),
            "upper": 36,
            "statement": "%d <= N_F8796093022208 <= 36 (F8796093022208-Frobenius "
                         "classes; trivial upper bound — F8796093022208 has only F2 "
                         "as subfield of our fields)" % len(by43),
        },
        "checks": {
            "all_36_rows": len(rows43) == 36,
            "eighteen_f8796093022208_frobenius_classes": len(by43) == 18,
            "partition_equals_f128": part43 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f8796093022208_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out43, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F17592186044416 ----------------
    cls44 = {c: power["2"][power["2"][c]] for c in labels}
    b44 = Q44 * Q44 + 1
    rows44 = []
    for rep in reps:
        cl = cls_f2[rep]
        c44 = cls44[cl]
        t44 = pc[c44]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 4, 11, 22, 44))
        rows44.append({"rep": rep, "class_f2": cl, "class_f17592186044416": c44,
                       "t44": t44,
                       "n_points_f17592186044416": b44 + Q44 * t44,
                       "n_lines_f17592186044416": nl})
    by44 = defaultdict(list)
    for r in rows44:
        by44[r["class_f17592186044416"]].append(r["rep"])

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
    assert all(len({cls44[cls_f2[r]] for r in v}) == 1 for v in components)

    out44 = {
        "q_from": 2,
        "q_to": Q44,
        "n_f2_orbits": 36,
        "rows": rows44,
        "f17592186044416_frobenius_classes": {
            "n": len(by44),
            "sizes": {k: len(v) for k, v in sorted(by44.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by44.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f17592186044416"] for r in rows44).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f17592186044416"] for r in rows44).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F4-isomorphisms (25 classes; persist since F4 subset "
                          "F17592186044416); F2048/F4194304 iso classes not computed "
                          "(F4194304=F4 partition; closure 25)",
            "components": components,
            "each_component_inside_one_f17592186044416_frobenius_class": True,
        },
        "bounds_f17592186044416_classes": {
            "lower": len(by44),
            "upper": len(components),
            "statement": "%d <= N_F17592186044416 <= %d (F17592186044416-Frobenius "
                         "classes; F4 closure 25)" % (len(by44), len(components)),
        },
        "summary": {
            "t44_values": sorted(set(r["t44"] for r in rows44)),
            "min_points": min(r["n_points_f17592186044416"] for r in rows44),
            "max_points": max(r["n_points_f17592186044416"] for r in rows44),
            "n_orbits_with_27_f17592186044416_lines": sum(
                1 for r in rows44 if r["n_lines_f17592186044416"] == 27),
            "orbits_with_27_f17592186044416_lines": sorted(
                r["rep"] for r in rows44 if r["n_lines_f17592186044416"] == 27),
            "lower_bound_f17592186044416_classes": len(by44),
            "upper_bound_f17592186044416_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows44) == 36,
            "seven_f17592186044416_frobenius_classes": len(by44) == 7,
            "closure_25_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f17592186044416_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out44, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F8796093022208 Frobenius classes:", len(by43), out43["f8796093022208_frobenius_classes"]["sizes"])
    print("  partition == F128:", part43 == part128)
    print("  point hist:", out43["point_count_histogram"])
    print("  line hist:", out43["line_count_histogram"])
    print("  t43:", out43["summary"]["t43_values"])
    print("F17592186044416 Frobenius classes:", len(by44), out44["f17592186044416_frobenius_classes"]["sizes"])
    print("  point hist:", out44["point_count_histogram"])
    print("  line hist:", out44["line_count_histogram"])
    print("  t44:", out44["summary"]["t44_values"])
    print("  27 orbits:", out44["summary"]["orbits_with_27_f17592186044416_lines"])
    print("  closure:", len(components))
    return out43, out44


if __name__ == "__main__":
    main()
