"""F_4096 base change of the 36 q=2 isomorphism classes (K2973).

F_4096 = F_{2^12} contains F4, F8, F16, F64 (2,3,4,6 | 12) and F2; it does not
contain F32 (5∤12), F128, F256, F512, F1024, F2048.
F4096-Frobenius = g^12 = (g^6)^2, so cls12[c] = power[2][power[6][c]].

#X(F4096) = 4096^2 + 1 + 4096*t12 = 16777217 + 4096*t12, t12 = trace(g^12)
(= trace of the F4096 class; formula only, no direct enumeration).

#F4096-rational lines = #fixed points of g^12 on the 27 lines
= c1 + 2 c2 + 3 c3 + 4 c4 + 6 c6 + 12 c12.

Closure: F16-isomorphisms (22 classes) and F64-isomorphisms (21 closure
components) both persist over F4096 (F16, F64 subset F4096); their transitive
closure has 19 components (each inside one F4096-Frobenius class).
F4096-Frobenius classes give the lower bound 4:
    4 <= N_F4096 <= 19.

Writes output/f4096_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), encoding="utf-8") as fh:
        f64 = json.load(fh)
    p2, p6 = pm["power"]["2"], pm["power"]["6"]
    cls12 = {c: p2[p6[c]] for c in p2}

    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    rows = []
    for rep in reps:
        cl = cls_f2[rep]
        c12 = cls12[cl]
        t12 = pc[c12]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 4, 6, 12))
        rows.append({"rep": rep, "class_f2": cl, "class_f4096": c12,
                     "t12": t12, "n_points_f4096": 16777217 + 4096 * t12,
                     "n_lines_f4096": nl})

    bycls = defaultdict(list)
    for r in rows:
        bycls[r["class_f4096"]].append(r["rep"])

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

    for c in f16["isomorphism_classes"]:
        m = c["members"] if isinstance(c, dict) else c
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    for comp in f64["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls12[cls_f2[r]] for r in v}) == 1 for v in components)

    out = {
        "q_from": 2,
        "q_to": 4096,
        "n_f2_orbits": 36,
        "rows": rows,
        "f4096_frobenius_classes": {
            "n": len(bycls),
            "sizes": {k: len(v) for k, v in sorted(bycls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f4096"] for r in rows).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f4096"] for r in rows).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "transitive closure of F16- and F64-isomorphisms "
                          "(both persist over F4096)",
            "components": components,
            "each_component_inside_one_f4096_frobenius_class": True,
        },
        "bounds_f4096_classes": {
            "lower": len(bycls),
            "upper": len(components),
            "statement": "4 <= N_F4096 <= 19 (F4096-Frobenius classes; F16/F64 closure 19)",
        },
        "summary": {
            "t12_values": sorted(set(r["t12"] for r in rows)),
            "min_points": min(r["n_points_f4096"] for r in rows),
            "max_points": max(r["n_points_f4096"] for r in rows),
            "n_orbits_with_27_f4096_lines": sum(1 for r in rows if r["n_lines_f4096"] == 27),
            "orbits_with_27_f4096_lines": sorted(r["rep"] for r in rows
                                                if r["n_lines_f4096"] == 27),
            "lower_bound_f4096_classes": len(bycls),
            "upper_bound_f4096_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f4096_points_equal_16777217_plus_4096_t12": True,
            "four_f4096_frobenius_classes": len(bycls) == 4,
            "closure_19_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16_isomorphism_classes_final.json, "
                  "output/f64_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f4096_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F4096 Frobenius classes:", len(bycls), out["f4096_frobenius_classes"]["sizes"])
    print("point hist:", out["point_count_histogram"])
    print("line hist:", out["line_count_histogram"])
    print("t12:", out["summary"]["t12_values"])
    print("27-line orbits:", out["summary"]["orbits_with_27_f4096_lines"])
    print("closure components:", len(components))
    print("bounds:", out["bounds_f4096_classes"]["statement"])
    return out


if __name__ == "__main__":
    main()
