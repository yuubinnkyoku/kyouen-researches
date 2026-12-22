"""F_8388608 and F_16777216 base changes of the 36 q=2 isomorphism classes (K2980).

F8388608 = F_{2^23} (23 prime: only F2 among our fields is a subfield).
  F8388608-Frobenius = g^23.  23 mod d in {0,1,2,3,5,7,11} for the orders.
  k=7 -> class(g) (g^7~g, K2972); k=11 -> class(g) (g^11~g, K2972);
  k=5 -> power[5]; k=3 -> power[3]; k=2 -> power[2]; k=1 -> c; k=0 -> C1.
  #X(F8388608) = 8388608^2+1+8388608*t23 = 70368744177665+8388608*t23.
  #F8388608-lines = c1 (no order divisible by 23).
  Claim: partition equals the F128 partition (== F2 class partition).
  Also g^23 class = g class for all 25 classes (identity map).

F16777216 = F_{2^24} contains F4,F8,F16,F64,F256,F4096.
  F16777216-Frobenius = g^24.  For most orders d (d | 24: 1,2,3,4,6,8,12) the
  remainder 24 mod d is 0 -> class C1; for d=5,10 -> power[4]; d=9 -> power[6].
  #X(F16777216) = 16777216^2+1+16777216*t24 = 281474976710657+16777216*t24.
  #F16777216-lines = c1+2c2+3c3+4c4+6c6+8c8+12c12+24c24.
  Closure: F16- and F64-isomorphisms (F4096 closure, 19 components) persist
  -> upper 19; lower = Frob classes.

Writes output/f8388608_base_change_geometry.json,
       output/f16777216_base_change_geometry.json.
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
    with open(os.path.join(OUT, "f4096_base_change_geometry.json"), encoding="utf-8") as fh:
        f4096 = json.load(fh)
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), encoding="utf-8") as fh:
        f128 = json.load(fh)
    power = pm["power"]
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)

    # ---------------- F8388608 ----------------
    cls23 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 23 % d
        if k == 0:
            cls23[c] = "C1"
        elif k in (7, 11):
            cls23[c] = c          # g^7 ~ g, g^11 ~ g
        else:
            cls23[c] = power[str(k)][c]
    rows23 = []
    for rep in reps:
        cl = cls_f2[rep]
        c23 = cls23[cl]
        t23 = pc[c23]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 23 * cc.get(23, 0)
        rows23.append({"rep": rep, "class_f2": cl, "class_f8388608": c23,
                       "t23": t23,
                       "n_points_f8388608": 70368744177665 + 8388608 * t23,
                       "n_lines_f8388608": nl})
    by23 = defaultdict(list)
    for r in rows23:
        by23[r["class_f8388608"]].append(r["rep"])
    part23 = sorted(sorted(v) for v in by23.values())
    part128 = sorted(sorted(v) for v in
                     f128["f128_frobenius_classes"]["class_to_reps"].values())

    out23 = {
        "q_from": 2,
        "q_to": 8388608,
        "n_f2_orbits": 36,
        "rows": rows23,
        "f8388608_frobenius_classes": {
            "n": len(by23),
            "sizes": {k: len(v) for k, v in sorted(by23.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by23.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "partition_equals_f128": part23 == part128,
        "g23_class_identity_map": all(cls23[c] == c for c in labels),
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f8388608"] for r in rows23).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f8388608"] for r in rows23).items())},
        "summary": {
            "t23_values": sorted(set(r["t23"] for r in rows23)),
            "min_points": min(r["n_points_f8388608"] for r in rows23),
            "max_points": max(r["n_points_f8388608"] for r in rows23),
            "n_orbits_with_27_f8388608_lines": sum(
                1 for r in rows23 if r["n_lines_f8388608"] == 27),
            "orbits_with_27_f8388608_lines": sorted(
                r["rep"] for r in rows23 if r["n_lines_f8388608"] == 27),
            "lower_bound_f8388608_classes": len(by23),
            "upper_bound_f8388608_classes": 36,
        },
        "bounds_f8388608_classes": {
            "lower": len(by23),
            "upper": 36,
            "statement": "%d <= N_F8388608 <= 36 (F8388608-Frobenius classes; trivial "
                         "upper bound — F8388608 has only F2 as subfield of our fields)"
                         % len(by23),
        },
        "checks": {
            "all_36_rows": len(rows23) == 36,
            "eighteen_f8388608_frobenius_classes": len(by23) == 18,
            "partition_equals_f128": part23 == part128,
            "g23_identity_map": all(cls23[c] == c for c in labels),
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f128_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f8388608_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out23, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------------- F16777216 ----------------
    cls24 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 24 % d
        cls24[c] = "C1" if k == 0 else power[str(k)][c]
    rows24 = []
    for rep in reps:
        cl = cls_f2[rep]
        c24 = cls24[cl]
        t24 = pc[c24]["trace"]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = sum(d * cc.get(d, 0) for d in (1, 2, 3, 4, 6, 8, 12, 24))
        rows24.append({"rep": rep, "class_f2": cl, "class_f16777216": c24,
                       "t24": t24,
                       "n_points_f16777216": 281474976710657 + 16777216 * t24,
                       "n_lines_f16777216": nl})
    by24 = defaultdict(list)
    for r in rows24:
        by24[r["class_f16777216"]].append(r["rep"])

    comps = [set(x) for x in f4096["isomorphism_closure"]["components"]]
    assert len(comps) == 19
    assert all(len({cls24[cls_f2[r]] for r in v}) == 1 for v in comps)
    components = sorted([sorted(v) for v in comps], key=lambda v: (-len(v), v))

    out24 = {
        "q_from": 2,
        "q_to": 16777216,
        "n_f2_orbits": 36,
        "rows": rows24,
        "f16777216_frobenius_classes": {
            "n": len(by24),
            "sizes": {k: len(v) for k, v in sorted(by24.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(by24.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f16777216"] for r in rows24).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f16777216"] for r in rows24).items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "closure_of": "F16- and F64-isomorphisms (= F4096 closure, 19 components); "
                          "F256 also subset but its iso classes are not computed",
            "components": components,
            "each_component_inside_one_f16777216_frobenius_class": True,
        },
        "bounds_f16777216_classes": {
            "lower": len(by24),
            "upper": len(components),
            "statement": "%d <= N_F16777216 <= %d (F16777216-Frobenius classes; "
                         "F4096 closure = F16/F64 closure)" % (len(by24), len(components)),
        },
        "summary": {
            "t24_values": sorted(set(r["t24"] for r in rows24)),
            "min_points": min(r["n_points_f16777216"] for r in rows24),
            "max_points": max(r["n_points_f16777216"] for r in rows24),
            "n_orbits_with_27_f16777216_lines": sum(
                1 for r in rows24 if r["n_lines_f16777216"] == 27),
            "orbits_with_27_f16777216_lines": sorted(
                r["rep"] for r in rows24 if r["n_lines_f16777216"] == 27),
            "lower_bound_f16777216_classes": len(by24),
            "upper_bound_f16777216_classes": len(components),
        },
        "checks": {
            "all_36_rows": len(rows24) == 36,
            "three_f16777216_frobenius_classes": len(by24) == 3,
            "closure_19_components_inside_frobenius_classes": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4096_base_change_geometry.json",
    }
    with open(os.path.join(OUT, "f16777216_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out24, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F8388608 Frobenius classes:", len(by23), out23["f8388608_frobenius_classes"]["sizes"])
    print("  partition == F128:", part23 == part128,
          " g23 identity map:", out23["g23_class_identity_map"])
    print("  point hist:", out23["point_count_histogram"])
    print("  line hist:", out23["line_count_histogram"])
    print("  t23:", out23["summary"]["t23_values"])
    print("F16777216 Frobenius classes:", len(by24), out24["f16777216_frobenius_classes"]["sizes"])
    print("  point hist:", out24["point_count_histogram"])
    print("  line hist:", out24["line_count_histogram"])
    print("  t24:", out24["summary"]["t24_values"])
    print("  27 orbits:", out24["summary"]["orbits_with_27_f16777216_lines"])
    print("  closure:", len(components))
    return out23, out24


if __name__ == "__main__":
    main()
