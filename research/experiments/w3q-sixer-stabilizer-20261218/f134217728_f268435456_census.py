"""F_134217728 and F_268435456 base changes of the 36 q=2 isomorphism classes (K2982).

F134217728 = F_{2^27} contains F8 (3|27) and F512 (9|27).
  F134217728-Frobenius = g^27.  27 mod d in {0,1,2,3,7} for the class orders
  (d=10 -> 7; d=8,6,4,12 -> 3; d=5 -> 2; d=2 -> 1).
  k=7 -> class(g) (g^7~g, K2972); k=3 -> power[3]; k=2 -> power[2];
  k=1 -> c; k=0 -> C1.
  #X(F134217728) = 134217728^2+1+134217728*t27 = 18014398509481985+134217728*t27.
  #F134217728-lines = c1+3c3+9c9+27c27.
  Closure: F8-iso (30 classes) persists -> upper 30; (F512 closure = F8 classes).
  Claim: partition equals F512 partition (g^27 class = g^9 class).

F268435456 = F_{2^28} contains F4, F16, F128, F16384.
  F268435456-Frobenius = g^28 = (g^14)^2; class(g^14)=power[2][c] (K2979),
  so cls28 = power[2][power[2][c]] = power[4][c] (= class(g^4), F16 class).
  #X(F268435456) = 268435456^2+1+268435456*t28 = 72057594037927937+268435456*t28.
  #F268435456-lines = c1+2c2+4c4+7c7+14c14+28c28.
  Closure: F16-iso (22 classes) and F16384-iso closure (25 comps) persist ->
  transitive closure 22 components -> 7 <= N_F268435456 <= 22.

Writes output/f134217728_base_change_geometry.json,
       output/f268435456_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f512_base_change_geometry.json"), encoding="utf-8") as fh:
        f512 = json.load(fh)
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), encoding="utf-8") as fh:
        f16384 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    idx = {r: i for i, r in enumerate(reps)}

    # ---------------- F134217728 ----------------
    cls27 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 27 % d
        if k == 0:
            cls27[c] = "C1"
        elif k == 7:
            cls27[c] = c
        else:
            cls27[c] = power[str(k)][c]
    rows27 = []
    for rep in reps:
        cl = cls_f2[rep]
        c27 = cls27[cl]
        t27 = pc[c27]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 3, 9, 27))
        rows27.append({"rep": rep, "class_f2": cl, "class_f134217728": c27,
                       "t27": t27,
                       "n_points_f134217728": 18014398509481985 + 134217728 * t27,
                       "n_lines_f134217728": nl})
    by27 = defaultdict(list)
    for r in rows27:
        by27[r["class_f134217728"]].append(r["rep"])
    part27 = sorted(sorted(v) for v in by27.values())
    part512 = sorted(sorted(v) for v in
                     f512["f512_frobenius_classes"]["class_to_reps"].values())

    out27 = {
        "q_from": 2,
        "q_to": 134217728,
        "n_f2_orbits": 36,
        "rows": rows27,
        "f134217728_frobenius_classes": {
            "n": len(by27),
            "sizes": {k: len(v) for k, v in sorted(by27.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by27.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f512": part27 == part512,
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f134217728"] for r in rows27).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f134217728"] for r in rows27).items())},
        "summary": {
            "t27_values": sorted(set(r["t27"] for r in rows27)),
            "min_points": min(r["n_points_f134217728"] for r in rows27),
            "max_points": max(r["n_points_f134217728"] for r in rows27),
            "n_orbits_with_27_f134217728_lines": sum(
                1 for r in rows27 if r["n_lines_f134217728"] == 27),
            "orbits_with_27_f134217728_lines": sorted(
                r["rep"] for r in rows27 if r["n_lines_f134217728"] == 27),
            "lower_bound_f134217728_classes": len(by27),
            "upper_bound_f134217728_classes": 30,
        },
        "bounds_f134217728_classes": {
            "lower": len(by27),
            "upper": 30,
            "statement": "%d <= N_F134217728 <= 30 (F134217728-Frobenius classes; "
                         "F8 closure 30)" % len(by27),
        },
        "checks": {
            "all_36_rows": len(rows27) == 36,
            "eleven_f134217728_frobenius_classes": len(by27) == 11,
            "partition_equals_f512": part27 == part512,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f512_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f134217728_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out27, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F268435456 ----------------
    cls28 = {c: power["4"][c] for c in labels}
    rows28 = []
    for rep in reps:
        cl = cls_f2[rep]
        c28 = cls28[cl]
        t28 = pc[c28]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 4, 7, 14, 28))
        rows28.append({"rep": rep, "class_f2": cl, "class_f268435456": c28,
                       "t28": t28,
                       "n_points_f268435456": 72057594037927937 + 268435456 * t28,
                       "n_lines_f268435456": nl})
    by28 = defaultdict(list)
    for r in rows28:
        by28[r["class_f268435456"]].append(r["rep"])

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
    for comp in f16384["isomorphism_closure"]["components"]:
        for x in comp[1:]:
            union(idx[comp[0]], idx[x])
    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()],
                        key=lambda v: (-len(v), v))
    assert all(len({cls28[cls_f2[r]] for r in v}) == 1 for v in components)

    out28 = {
        "q_from": 2,
        "q_to": 268435456,
        "n_f2_orbits": 36,
        "rows": rows28,
        "f268435456_frobenius_classes": {
            "n": len(by28),
            "sizes": {k: len(v) for k, v in sorted(by28.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by28.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f268435456"] for r in rows28).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f268435456"] for r in rows28).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "transitive closure of F16-isomorphisms (22 classes) and "
                          "F16384-isomorphisms (25 components); F128 also subset but "
                          "its iso classes are not computed",
            "components": components,
            "each_component_inside_one_f268435456_frobenius_class": True,
        },
        "bounds_f268435456_classes": {
            "lower": len(by28),
            "upper": len(components),
            "statement": "%d <= N_F268435456 <= %d (F268435456-Frobenius classes; "
                         "F16/F16384 closure)" % (len(by28), len(components)),
        },
        "summary": {
            "t28_values": sorted(set(r["t28"] for r in rows28)),
            "min_points": min(r["n_points_f268435456"] for r in rows28),
            "max_points": max(r["n_points_f268435456"] for r in rows28),
            "n_orbits_with_27_f268435456_lines": sum(
                1 for r in rows28 if r["n_lines_f268435456"] == 27),
            "orbits_with_27_f268435456_lines": sorted(
                r["rep"] for r in rows28 if r["n_lines_f268435456"] == 27),
            "lower_bound_f268435456_classes": len(by28),
            "upper_bound_f268435456_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows28) == 36,
            "seven_f268435456_frobenius_classes": len(by28) == 7,
            "closure_22_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f16_isomorphism_classes_final.json, "
                  "output/f16384_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f268435456_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out28, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F134217728 Frobenius classes:", len(by27), out27["f134217728_frobenius_classes"]["sizes"])
    print("  partition == F512:", part27 == part512)
    print("  point hist:", out27["point_count_histogram"])
    print("  line hist:", out27["line_count_histogram"])
    print("  t27:", out27["summary"]["t27_values"])
    print("  27 orbits:", out27["summary"]["orbits_with_27_f134217728_lines"])
    print("F268435456 Frobenius classes:", len(by28), out28["f268435456_frobenius_classes"]["sizes"])
    print("  point hist:", out28["point_count_histogram"])
    print("  line hist:", out28["line_count_histogram"])
    print("  t28:", out28["summary"]["t28_values"])
    print("  27 orbits:", out28["summary"]["orbits_with_27_f268435456_lines"])
    print("  closure:", len(components))
    return out27, out28


if __name__ == "__main__":
    main()
