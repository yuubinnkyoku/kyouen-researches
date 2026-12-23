"""F_140737488355328 and F_281474976710656 base changes of the 36 q=2 classes (K2993).

F140737488355328 = F_{2^47} (47 prime: only F2 among our fields is a subfield).
  Frob = g^47.  47 mod d in {0,1,2,3,5,7,11} for the class orders
  (d=12 -> 11; d=8,10 -> 7; d=6 -> 5; d=3 -> 2; d=4 -> 3; d=5 -> 2).
  k=11,7 -> class(g) (g^11~g, g^7~g); k=5 -> power[5]; k=3 -> power[3];
  k=2 -> power[2]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t47; #F-lines = c1.
  Claim: partition equals the F128 partition.

F281474976710656 = F_{2^48} contains F4,F8,F16,F64,F256,F4096,F65536,F16777216.
  Frob = g^48.  48 mod d in {0,3,8} for class orders (d=10 -> 8; d=5,9 -> 3;
  d=1,2,3,4,6,8,12 -> 0).
  k=8 -> class(g^8)=power[2][power[4][c]]; k=3 -> power[3]; k=0 -> C1.
  #X = q^2+1+q*t48; #F-lines = c1+2c2+3c3+4c4+6c6+8c8+12c12+16c16+24c24+48c48.
  Closure: union of F16-, F64-, F4096-, F16777216-isomorphism closures
  = 19 components (= F4096 closure) -> 3 <= N_F281474976710656 <= 19.

Writes output/f140737488355328_base_change_geometry.json,
       output/f281474976710656_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q47 = 140737488355328
Q48 = 281474976710656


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
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), encoding="utf-8") as fh:
        f64 = json.load(fh)
    with open(os.path.join(OUT, "f4096_base_change_geometry.json"), encoding="utf-8") as fh:
        f4096 = json.load(fh)
    with open(os.path.join(OUT, "f16777216_base_change_geometry.json"), encoding="utf-8") as fh:
        f16777216 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F140737488355328 ----------------
    cls47 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 47 % d
        if k == 0:
            cls47[c] = "C1"
        elif k in (7, 11):
            cls47[c] = c
        else:
            cls47[c] = power[str(k)][c]
    b47 = Q47 * Q47 + 1
    rows47 = []
    for rep in reps:
        cl = cls_f2[rep]
        c47 = cls47[cl]
        t47 = pc[c47]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 47 * cc.get(47, 0)
        rows47.append({"rep": rep, "class_f2": cl, "class_f140737488355328": c47,
                       "t47": t47,
                       "n_points_f140737488355328": b47 + Q47 * t47,
                       "n_lines_f140737488355328": nl})
    by47 = defaultdict(list)
    for r in rows47:
        by47[r["class_f140737488355328"]].append(r["rep"])
    part47 = sorted(sorted(v) for v in by47.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out47 = {
        "q_from": 2,
        "q_to": Q47,
        "n_f2_orbits": 36,
        "rows": rows47,
        "f140737488355328_frobenius_classes": {
            "n": len(by47),
            "sizes": {k: len(v) for k, v in sorted(by47.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by47.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part47 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f140737488355328"] for r in rows47).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f140737488355328"] for r in rows47).items())},
        "summary": {
            "t47_values": sorted(set(r["t47"] for r in rows47)),
            "min_points": min(r["n_points_f140737488355328"] for r in rows47),
            "max_points": max(r["n_points_f140737488355328"] for r in rows47),
            "n_orbits_with_27_f140737488355328_lines": sum(
                1 for r in rows47 if r["n_lines_f140737488355328"] == 27),
            "orbits_with_27_f140737488355328_lines": sorted(
                r["rep"] for r in rows47 if r["n_lines_f140737488355328"] == 27),
            "lower_bound_f140737488355328_classes": len(by47),
            "upper_bound_f140737488355328_classes": 36,
        },
        "bounds_f140737488355328_classes": {
            "lower": len(by47),
            "upper": 36,
            "statement": "%d <= N_F140737488355328 <= 36 (F140737488355328-Frobenius "
                         "classes; trivial upper bound — F140737488355328 has only F2 "
                         "as subfield of our fields)" % len(by47),
        },
        "checks": {
            "all_36_rows": len(rows47) == 36,
            "eighteen_f140737488355328_frobenius_classes": len(by47) == 18,
            "partition_equals_f128": part47 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f140737488355328_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out47, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F281474976710656 ----------------
    cls8 = {c: power["2"][power["4"][c]] for c in labels}
    cls48 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 48 % d
        if k == 0:
            cls48[c] = "C1"
        elif k == 8:
            cls48[c] = cls8[c]
        else:
            cls48[c] = power[str(k)][c]
    b48 = Q48 * Q48 + 1
    rows48 = []
    for rep in reps:
        cl = cls_f2[rep]
        c48 = cls48[cl]
        t48 = pc[c48]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 4, 6, 8, 12, 16, 24, 48))
        rows48.append({"rep": rep, "class_f2": cl, "class_f281474976710656": c48,
                       "t48": t48,
                       "n_points_f281474976710656": b48 + Q48 * t48,
                       "n_lines_f281474976710656": nl})
    by48 = defaultdict(list)
    for r in rows48:
        by48[r["class_f281474976710656"]].append(r["rep"])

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
    for d in (f64, f4096, f16777216):
        for comp in d["isomorphism_closure"]["components"]:
            for x in comp[1:]:
                union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls48[cls_f2[r]] for r in v}) == 1 for v in components)

    out48 = {
        "q_from": 2,
        "q_to": Q48,
        "n_f2_orbits": 36,
        "rows": rows48,
        "f281474976710656_frobenius_classes": {
            "n": len(by48),
            "sizes": {k: len(v) for k, v in sorted(by48.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by48.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f281474976710656"] for r in rows48).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f281474976710656"] for r in rows48).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "union of F16-, F64-, F4096-, F16777216-isomorphism "
                          "closures (= F4096 closure 19); F256/F65536 iso not stored",
            "components": components,
            "each_component_inside_one_f281474976710656_frobenius_class": True,
        },
        "bounds_f281474976710656_classes": {
            "lower": len(by48),
            "upper": len(components),
            "statement": "%d <= N_F281474976710656 <= %d (F281474976710656-Frobenius "
                         "classes; F4096 closure 19)" % (len(by48), len(components)),
        },
        "summary": {
            "t48_values": sorted(set(r["t48"] for r in rows48)),
            "min_points": min(r["n_points_f281474976710656"] for r in rows48),
            "max_points": max(r["n_points_f281474976710656"] for r in rows48),
            "n_orbits_with_27_f281474976710656_lines": sum(
                1 for r in rows48 if r["n_lines_f281474976710656"] == 27),
            "orbits_with_27_f281474976710656_lines": sorted(
                r["rep"] for r in rows48 if r["n_lines_f281474976710656"] == 27),
            "lower_bound_f281474976710656_classes": len(by48),
            "upper_bound_f281474976710656_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows48) == 36,
            "three_f281474976710656_frobenius_classes": len(by48) == 3,
            "closure_19_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16_isomorphism_classes_final.json, "
                  "output/f64_base_change_geometry.json, output/f4096_base_change_geometry.json, "
                  "output/f16777216_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f281474976710656_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out48, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F140737488355328 Frobenius classes:", len(by47), out47["f140737488355328_frobenius_classes"]["sizes"])
    print("  partition == F128:", part47 == part128)
    print("  point hist:", out47["point_count_histogram"])
    print("  line hist:", out47["line_count_histogram"])
    print("  t47:", out47["summary"]["t47_values"])
    print("F281474976710656 Frobenius classes:", len(by48), out48["f281474976710656_frobenius_classes"]["sizes"])
    print("  point hist:", out48["point_count_histogram"])
    print("  line hist:", out48["line_count_histogram"])
    print("  t48:", out48["summary"]["t48_values"])
    print("  27 orbits:", out48["summary"]["orbits_with_27_f281474976710656_lines"])
    print("  closure:", len(components))
    return out47, out48


if __name__ == "__main__":
    main()
