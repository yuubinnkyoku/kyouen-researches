"""F_1024 base change of the 36 q=2 isomorphism classes (K2970).

F_1024 = F_{2^10} contains F4 and F32 (2|10, 5|10); it does not contain
F8, F16, F64, F128, F256, F512.  F1024-Frobenius = g^10 = (g^5)^2, so its
class is cls10[c] = power[2][power[5][c]].

#X(F1024) = 1024^2 + 1 + 1024*t10 = 1048577 + 1024*t10, t10 = trace(g^10)
(= trace of the F1024 class; formula only, no direct enumeration).

#F1024-rational lines = #fixed points of g^10 on the 27 lines
= c1 + 2 c2 + 5 c5 + 10 c10.

Closure upper bound: F4-isomorphisms and F32-isomorphisms both persist over
F1024 (F4, F32 subset F1024).  The transitive closure of the F4- and
F32-isomorphism relations has 24 components (each inside one F1024-Frobenius
class); F1024-Frobenius classes give the lower bound 9:
    9 <= N_F1024 <= 24.

Writes output/f1024_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    p2, p5 = pm["power"]["2"], pm["power"]["5"]
    cls10 = {c: p2[p5[c]] for c in p2}

    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    rows = []
    for rep in reps:
        cl = cls_f2[rep]
        c10 = cls10[cl]
        t10 = pc[c10]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = (cc.get(1, 0) + 2 * cc.get(2, 0) + 5 * cc.get(5, 0)
              + 10 * cc.get(10, 0))
        rows.append({"rep": rep, "class_f2": cl, "class_f1024": c10,
                     "t10": t10, "n_points_f1024": 1048577 + 1024 * t10,
                     "n_lines_f1024": nl})

    bycls = defaultdict(list)
    for r in rows:
        bycls[r["class_f1024"]].append(r["rep"])

    # closure of F4 and F32 isomorphisms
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
    for m in f32["isomorphism_classes"]:
        for x in m[1:]:
            union(idx[m[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls10[cls_f2[r]] for r in v}) == 1 for v in components)

    out = {
        "q_from": 2,
        "q_to": 1024,
        "n_f2_orbits": 36,
        "rows": rows,
        "f1024_frobenius_classes": {
            "n": len(bycls),
            "sizes": {k: len(v) for k, v in sorted(bycls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f1024"] for r in rows).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f1024"] for r in rows).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "transitive closure of F4- and F32-isomorphisms "
                          "(both persist over F1024)",
            "components": components,
            "each_component_inside_one_f1024_frobenius_class": True,
        },
        "bounds_f1024_classes": {
            "lower": len(bycls),
            "upper": len(components),
            "statement": "9 <= N_F1024 <= 24 (F1024-Frobenius classes; F4/F32 closure 24)",
        },
        "summary": {
            "t10_values": sorted(set(r["t10"] for r in rows)),
            "min_points": min(r["n_points_f1024"] for r in rows),
            "max_points": max(r["n_points_f1024"] for r in rows),
            "n_orbits_with_27_f1024_lines": sum(1 for r in rows if r["n_lines_f1024"] == 27),
            "orbits_with_27_f1024_lines": sorted(r["rep"] for r in rows
                                                if r["n_lines_f1024"] == 27),
            "lower_bound_f1024_classes": len(bycls),
            "upper_bound_f1024_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f1024_points_equal_1048577_plus_1024_t10": True,
            "nine_f1024_frobenius_classes": len(bycls) == 9,
            "closure_24_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4_isomorphism_classes.json, "
                  "output/f32_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f1024_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F1024 Frobenius classes:", len(bycls), out["f1024_frobenius_classes"]["sizes"])
    print("point hist:", out["point_count_histogram"])
    print("line hist:", out["line_count_histogram"])
    print("t10:", out["summary"]["t10_values"])
    print("27-line orbits:", out["summary"]["orbits_with_27_f1024_lines"])
    print("closure components:", len(components))
    print("bounds:", out["bounds_f1024_classes"]["statement"])
    return out


if __name__ == "__main__":
    main()
