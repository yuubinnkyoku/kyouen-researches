"""F_2305843009213693952 and F_4611686018427387904 base changes of the 36 q=2 classes (K3001).

F2305843009213693952 = F_{2^61} (61 prime: only F2 among our fields is a subfield).
  Frob = g^61.  61 mod d in {0,1,5,7} for the class orders
  (d=9 -> 7; d=8 -> 5; d=3,4,5,6,10,12 -> 1).
  k=7 -> class(g) (g^7~g); k=5 -> power[5]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t61; #F-lines = c1.
  Claim: partition equals the F128 partition.

F4611686018427387904 = F_{2^62} contains F4 (2|62) and F2147483648 (31|62).
  Frob = g^62 = (g^31)^2; class(g^31)=class(g) (K2984) -> cls62=power[2].
  #X = q^2+1+q*t62; #F-lines = c1+2c2+31c31+62c62.
  Closure: F4-isomorphism classes (25) persist -> upper 25; lower = Frob classes.
  Claim: partition equals F16384 partition (F4 group).

Writes output/f2305843009213693952_base_change_geometry.json,
       output/f4611686018427387904_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q61 = 2305843009213693952
Q62 = 4611686018427387904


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

    # ---------------- F2305843009213693952 ----------------
    cls61 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 61 % d
        if k == 0:
            cls61[c] = "C1"
        elif k == 7:
            cls61[c] = c
        else:
            cls61[c] = power[str(k)][c]
    b61 = Q61 * Q61 + 1
    rows61 = []
    for rep in reps:
        cl = cls_f2[rep]
        c61 = cls61[cl]
        t61 = pc[c61]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 61 * cc.get(61, 0)
        rows61.append({"rep": rep, "class_f2": cl, "class_f2305843009213693952": c61,
                       "t61": t61,
                       "n_points_f2305843009213693952": b61 + Q61 * t61,
                       "n_lines_f2305843009213693952": nl})
    by61 = defaultdict(list)
    for r in rows61:
        by61[r["class_f2305843009213693952"]].append(r["rep"])
    part61 = sorted(sorted(v) for v in by61.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out61 = {
        "q_from": 2,
        "q_to": Q61,
        "n_f2_orbits": 36,
        "rows": rows61,
        "f2305843009213693952_frobenius_classes": {
            "n": len(by61),
            "sizes": {k: len(v) for k, v in sorted(by61.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by61.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part61 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f2305843009213693952"] for r in rows61).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f2305843009213693952"] for r in rows61).items())},
        "summary": {
            "t61_values": sorted(set(r["t61"] for r in rows61)),
            "min_points": min(r["n_points_f2305843009213693952"] for r in rows61),
            "max_points": max(r["n_points_f2305843009213693952"] for r in rows61),
            "n_orbits_with_27_f2305843009213693952_lines": sum(
                1 for r in rows61 if r["n_lines_f2305843009213693952"] == 27),
            "orbits_with_27_f2305843009213693952_lines": sorted(
                r["rep"] for r in rows61 if r["n_lines_f2305843009213693952"] == 27),
            "lower_bound_f2305843009213693952_classes": len(by61),
            "upper_bound_f2305843009213693952_classes": 36,
        },
        "bounds_f2305843009213693952_classes": {
            "lower": len(by61),
            "upper": 36,
            "statement": "%d <= N_F2305843009213693952 <= 36 (F2305843009213693952-Frobenius "
                         "classes; trivial upper bound — F2305843009213693952 has only F2 "
                         "as subfield of our fields)" % len(by61),
        },
        "checks": {
            "all_36_rows": len(rows61) == 36,
            "eighteen_f2305843009213693952_frobenius_classes": len(by61) == 18,
            "partition_equals_f128": part61 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f2305843009213693952_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out61, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F4611686018427387904 ----------------
    cls62 = {c: power["2"][c] for c in labels}
    b62 = Q62 * Q62 + 1
    rows62 = []
    for rep in reps:
        cl = cls_f2[rep]
        c62 = cls62[cl]
        t62 = pc[c62]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 31, 62))
        rows62.append({"rep": rep, "class_f2": cl, "class_f4611686018427387904": c62,
                       "t62": t62,
                       "n_points_f4611686018427387904": b62 + Q62 * t62,
                       "n_lines_f4611686018427387904": nl})
    by62 = defaultdict(list)
    for r in rows62:
        by62[r["class_f4611686018427387904"]].append(r["rep"])
    part62 = sorted(sorted(v) for v in by62.values())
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
    assert all(len({cls62[cls_f2[r]] for r in v}) == 1 for v in components)

    out62 = {
        "q_from": 2,
        "q_to": Q62,
        "n_f2_orbits": 36,
        "rows": rows62,
        "f4611686018427387904_frobenius_classes": {
            "n": len(by62),
            "sizes": {k: len(v) for k, v in sorted(by62.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by62.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f16384": part62 == part16384,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f4611686018427387904"] for r in rows62).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f4611686018427387904"] for r in rows62).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F4-isomorphisms (25 classes; persist since F4 subset "
                          "F4611686018427387904); F2147483648 iso classes not stored",
            "components": components,
            "each_component_inside_one_f4611686018427387904_frobenius_class": True,
        },
        "bounds_f4611686018427387904_classes": {
            "lower": len(by62),
            "upper": len(components),
            "statement": "%d <= N_F4611686018427387904 <= %d (F4611686018427387904-Frobenius "
                         "classes; F4 closure 25)" % (len(by62), len(components)),
        },
        "summary": {
            "t62_values": sorted(set(r["t62"] for r in rows62)),
            "min_points": min(r["n_points_f4611686018427387904"] for r in rows62),
            "max_points": max(r["n_points_f4611686018427387904"] for r in rows62),
            "n_orbits_with_27_f4611686018427387904_lines": sum(
                1 for r in rows62 if r["n_lines_f4611686018427387904"] == 27),
            "orbits_with_27_f4611686018427387904_lines": sorted(
                r["rep"] for r in rows62 if r["n_lines_f4611686018427387904"] == 27),
            "lower_bound_f4611686018427387904_classes": len(by62),
            "upper_bound_f4611686018427387904_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows62) == 36,
            "ten_f4611686018427387904_frobenius_classes": len(by62) == 10,
            "partition_equals_f16384": part62 == part16384,
            "closure_25_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16384_base_change_geometry.json, "
                  "output/f4_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f4611686018427387904_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out62, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F2305843009213693952 Frobenius classes:", len(by61), out61["f2305843009213693952_frobenius_classes"]["sizes"])
    print("  partition == F128:", part61 == part128)
    print("  point hist:", out61["point_count_histogram"])
    print("  line hist:", out61["line_count_histogram"])
    print("  t61:", out61["summary"]["t61_values"])
    print("F4611686018427387904 Frobenius classes:", len(by62), out62["f4611686018427387904_frobenius_classes"]["sizes"])
    print("  partition == F16384:", part62 == part16384)
    print("  point hist:", out62["point_count_histogram"])
    print("  line hist:", out62["line_count_histogram"])
    print("  t62:", out62["summary"]["t62_values"])
    print("  27 orbits:", out62["summary"]["orbits_with_27_f4611686018427387904_lines"])
    print("  closure:", len(components))
    return out61, out62


if __name__ == "__main__":
    main()
