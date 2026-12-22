"""F_2199023255552 and F_4398046511104 base changes of the 36 q=2 classes (K2990).

F2199023255552 = F_{2^41} (41 prime: only F2 among our fields is a subfield).
  F2199023255552-Frobenius = g^41.  41 mod d in {0,1,2,5} for the class orders.
  k=5 -> power[5]; k=2 -> power[2]; k=1 -> c; k=0 -> C1.
  #X = q^2+1+q*t41; #F-lines = c1 (no order divisible by 41).
  Claim: partition equals the F128 partition.

F4398046511104 = F_{2^42} contains F4,F8,F64,F128,F16384,F2097152.
  42 mod d in {0,2,6}; k=6 -> power[6]; k=2 -> power[2]; k=0 -> C1.
  #X = q^2+1+q*t42; #F-lines = c1+2c2+3c3+6c6+7c7+14c14+21c21+42c42.
  Closure: union of F16384 (25), F2097152 (30), F64 (21) closures = 21 comps
  -> 6 <= N_F4398046511104 <= 21.

Writes output/f2199023255552_base_change_geometry.json,
       output/f4398046511104_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")
Q41 = 2199023255552
Q42 = 4398046511104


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
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F2199023255552 ----------------
    cls41 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 41 % d
        cls41[c] = "C1" if k == 0 else power[str(k)][c]
    b41 = Q41 * Q41 + 1
    rows41 = []
    for rep in reps:
        cl = cls_f2[rep]
        c41 = cls41[cl]
        t41 = pc[c41]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 41 * cc.get(41, 0)
        rows41.append({"rep": rep, "class_f2": cl, "class_f2199023255552": c41,
                       "t41": t41,
                       "n_points_f2199023255552": b41 + Q41 * t41,
                       "n_lines_f2199023255552": nl})
    by41 = defaultdict(list)
    for r in rows41:
        by41[r["class_f2199023255552"]].append(r["rep"])
    part41 = sorted(sorted(v) for v in by41.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out41 = {
        "q_from": 2,
        "q_to": Q41,
        "n_f2_orbits": 36,
        "rows": rows41,
        "f2199023255552_frobenius_classes": {
            "n": len(by41),
            "sizes": {k: len(v) for k, v in sorted(by41.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by41.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part41 == part128,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f2199023255552"] for r in rows41).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f2199023255552"] for r in rows41).items())},
        "summary": {
            "t41_values": sorted(set(r["t41"] for r in rows41)),
            "min_points": min(r["n_points_f2199023255552"] for r in rows41),
            "max_points": max(r["n_points_f2199023255552"] for r in rows41),
            "n_orbits_with_27_f2199023255552_lines": sum(
                1 for r in rows41 if r["n_lines_f2199023255552"] == 27),
            "orbits_with_27_f2199023255552_lines": sorted(
                r["rep"] for r in rows41 if r["n_lines_f2199023255552"] == 27),
            "lower_bound_f2199023255552_classes": len(by41),
            "upper_bound_f2199023255552_classes": 36,
        },
        "bounds_f2199023255552_classes": {
            "lower": len(by41),
            "upper": 36,
            "statement": "%d <= N_F2199023255552 <= 36 (F2199023255552-Frobenius "
                         "classes; trivial upper bound — F2199023255552 has only F2 "
                         "as subfield of our fields)" % len(by41),
        },
        "checks": {
            "all_36_rows": len(rows41) == 36,
            "eighteen_f2199023255552_frobenius_classes": len(by41) == 18,
            "partition_equals_f128": part41 == part128,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f2199023255552_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out41, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F4398046511104 ----------------
    cls42 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 42 % d
        cls42[c] = "C1" if k == 0 else power[str(k)][c]
    b42 = Q42 * Q42 + 1
    rows42 = []
    for rep in reps:
        cl = cls_f2[rep]
        c42 = cls42[cl]
        t42 = pc[c42]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 6, 7, 14, 21, 42))
        rows42.append({"rep": rep, "class_f2": cl, "class_f4398046511104": c42,
                       "t42": t42,
                       "n_points_f4398046511104": b42 + Q42 * t42,
                       "n_lines_f4398046511104": nl})
    by42 = defaultdict(list)
    for r in rows42:
        by42[r["class_f4398046511104"]].append(r["rep"])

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

    for fn in ("f16384_base_change_geometry.json",
               "f2097152_base_change_geometry.json",
               "f64_base_change_geometry.json"):
        with open(os.path.join(OUT, fn), encoding="utf-8") as fh:
            d = json.load(fh)
        for comp in d["isomorphism_closure"]["components"]:
            for x in comp[1:]:
                union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls42[cls_f2[r]] for r in v}) == 1 for v in components)

    out42 = {
        "q_from": 2,
        "q_to": Q42,
        "n_f2_orbits": 36,
        "rows": rows42,
        "f4398046511104_frobenius_classes": {
            "n": len(by42),
            "sizes": {k: len(v) for k, v in sorted(by42.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by42.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f4398046511104"] for r in rows42).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f4398046511104"] for r in rows42).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "transitive closure of F16384-, F2097152-, F64-isomorphisms "
                          "(all persist; F4/F8/F128 also subset)",
            "components": components,
            "each_component_inside_one_f4398046511104_frobenius_class": True,
        },
        "bounds_f4398046511104_classes": {
            "lower": len(by42),
            "upper": len(components),
            "statement": "%d <= N_F4398046511104 <= %d (F4398046511104-Frobenius "
                         "classes; F16384/F2097152/F64 closure)"
                         % (len(by42), len(components)),
        },
        "summary": {
            "t42_values": sorted(set(r["t42"] for r in rows42)),
            "min_points": min(r["n_points_f4398046511104"] for r in rows42),
            "max_points": max(r["n_points_f4398046511104"] for r in rows42),
            "n_orbits_with_27_f4398046511104_lines": sum(
                1 for r in rows42 if r["n_lines_f4398046511104"] == 27),
            "orbits_with_27_f4398046511104_lines": sorted(
                r["rep"] for r in rows42 if r["n_lines_f4398046511104"] == 27),
            "lower_bound_f4398046511104_classes": len(by42),
            "upper_bound_f4398046511104_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows42) == 36,
            "six_f4398046511104_frobenius_classes": len(by42) == 6,
            "closure_21_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16384_base_change_geometry.json, "
                  "output/f2097152_base_change_geometry.json, "
                  "output/f64_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f4398046511104_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out42, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F2199023255552 Frobenius classes:", len(by41), out41["f2199023255552_frobenius_classes"]["sizes"])
    print("  partition == F128:", part41 == part128)
    print("  point hist:", out41["point_count_histogram"])
    print("  line hist:", out41["line_count_histogram"])
    print("  t41:", out41["summary"]["t41_values"])
    print("F4398046511104 Frobenius classes:", len(by42), out42["f4398046511104_frobenius_classes"]["sizes"])
    print("  point hist:", out42["point_count_histogram"])
    print("  line hist:", out42["line_count_histogram"])
    print("  t42:", out42["summary"]["t42_values"])
    print("  27 orbits:", out42["summary"]["orbits_with_27_f4398046511104_lines"])
    print("  closure:", len(components))
    return out41, out42


if __name__ == "__main__":
    main()
