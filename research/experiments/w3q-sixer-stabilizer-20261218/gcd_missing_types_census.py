"""The five gcd(d,360)-types not realised among d=1..64: d = 72, 90, 120, 180, 360 (K3004).

K3003 showed the Frobenius class map (tower convention: c -> class(g^d)) depends
only on gcd(d, 360), with 24 divisor types; d = 1..64 realises 19 of them.
Here the remaining 5 gcd types are computed by base-change census at
d = 72 (gcd 72), 90 (gcd 90), 120 (gcd 120), 180 (gcd 180), 360 (gcd 360).

For each d:
  class map      : cls_d[c] = M[d mod order(c)]  (M[k] = class(g^k), k=0..11)
  points         : q^2 + 1 + q * t_target,  q = 2^d
  lines          : sum_{l | d} l * c_l   (Frobenius-fixed lines)
  27-line orbits : reps whose target class is C1
  closure        : union of isomorphism closures of all proper subfields
                   d' | d, d' < d whose closure data is available (d' in the
                   64-field tower data, plus the previously computed 72/90/120/180)
  bounds         : lower = #Frobenius classes, upper = #closure components

Writes output/gcd_missing_types.json.
"""
import json
import os
from collections import Counter, defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
MISSING = [72, 90, 120, 180, 360]


def build_M(pc, power):
    labels = sorted(pc)
    M = {0: {c: "C1" for c in labels}}
    for k in range(1, 7):
        M[k] = power[str(k)]
    M[7] = {c: c for c in labels}
    M[8] = {c: power["2"][power["4"][c]] for c in labels}
    M[9] = {c: power["3"][power["3"][c]] for c in labels}
    M[10] = {c: power["2"][power["5"][c]] for c in labels}
    M[11] = {c: c for c in labels}
    return M


def main():
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        power = json.load(fh)["power"]
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    orbs = iso["orbits"]
    reps = sorted(o["rep"] for o in orbs)
    cls_f2 = {o["rep"]: o["class"] for o in orbs}
    idx = {r: i for i, r in enumerate(reps)}
    M = build_M(pc, power)

    # closure components by degree from all available sources
    comps_by_deg = {}
    for d, fn in ((2, "f4_isomorphism_classes.json"),
                  (4, "f16_isomorphism_classes_final.json"),
                  (5, "f32_isomorphism_classes.json")):
        with open(os.path.join(OUT, fn), encoding="utf-8") as fh:
            j = json.load(fh)
        cs = j.get("f4_isomorphism_classes") or j.get("isomorphism_classes")
        comps_by_deg[d] = [list(c["members"]) if isinstance(c, dict) else list(c)
                           for c in cs]
    with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
        j = json.load(fh)
    comps_by_deg[3] = [list(g) for g in j["f8_tangent_profile"]["collision_groups"]]
    for fn in sorted(os.listdir(OUT)):
        if not (fn.startswith("f") and fn.endswith("_base_change_geometry.json")):
            continue
        with open(os.path.join(OUT, fn), encoding="utf-8") as fh:
            jj = json.load(fh)
        if "isomorphism_closure" in jj and "q_to" in jj and "n_f2_orbits" in jj:
            d = jj["q_to"].bit_length() - 1
            if d not in comps_by_deg:
                comps_by_deg[d] = [list(c) for c in
                                   jj["isomorphism_closure"]["components"]]

    def union_closure(d, extra):
        parent = list(range(36))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def uni(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        used = []
        for dd, cs in list(comps_by_deg.items()) + list(extra.items()):
            if dd < d and d % dd == 0:
                used.append(dd)
                for comp in cs:
                    ii = [idx[r] for r in comp]
                    for x in ii[1:]:
                        uni(ii[0], x)
        comp = defaultdict(list)
        for r in reps:
            comp[find(idx[r])].append(r)
        return (sorted([sorted(v) for v in comp.values()],
                       key=lambda v: (-len(v), v)),
                sorted(used))

    extra = {}
    fields = []
    for d in MISSING:
        cd = {c: M[d % pc[c]["order"]][c] for c in pc}
        q = 1 << d
        rows = []
        for rep in reps:
            cl = cls_f2[rep]
            tgt = cd[cl]
            t = pc[tgt]["trace"]
            cc = Counter(pc[cl]["cycle_type_27"])
            nl = sum(l * n for l, n in cc.items() if d % l == 0)
            rows.append({"rep": rep, "class_f2": cl, "class_target": tgt,
                         "t": t,
                         "n_points": q * q + 1 + q * t,
                         "n_lines": nl})
        by = defaultdict(list)
        for r in rows:
            by[r["class_target"]].append(r["rep"])
        comps, used = union_closure(d, extra)
        assert all(len({cd[cls_f2[r]] for r in v}) == 1 for v in comps)
        extra[d] = comps
        fields.append({
            "degree": d,
            "gcd_360": gcd(d, 360),
            "q": q,
            "classes": {
                "n": len(by),
                "sizes": {k: len(v) for k, v in sorted(by.items())},
                "class_to_reps": {k: sorted(v) for k, v in sorted(by.items())},
            },
            "rows": rows,
            "point_count_histogram": {str(k): v for k, v in
                                      sorted(Counter(r["n_points"] for r in rows).items())},
            "line_count_histogram": {str(k): v for k, v in
                                     sorted(Counter(r["n_lines"] for r in rows).items())},
            "t_values": sorted(set(r["t"] for r in rows)),
            "n_27_line_orbits": sum(1 for r in rows if r["n_lines"] == 27),
            "orbits_with_27_lines": sorted(r["rep"] for r in rows
                                           if r["n_lines"] == 27),
            "closure": {
                "n_components": len(comps),
                "subfield_degrees_used": used,
                "components": comps,
                "each_component_inside_one_target_class": True,
            },
            "bounds": {"lower": len(by), "upper": len(comps)},
            "min_points": min(r["n_points"] for r in rows),
            "max_points": max(r["n_points"] for r in rows),
        })

    # type completeness: gcd values of d=1..64 plus these 5 == all divisors of 360
    with open(os.path.join(OUT, "tower_periodicity.json"), encoding="utf-8") as fh:
        tp = json.load(fh)
    gcd64 = set(tp["gcd_classes"].keys())
    gcd_missing = {str(f["gcd_360"]) for f in fields}
    divs = {str(x) for x in range(1, 361) if 360 % x == 0}
    checks = {
        "five_missing_gcd_types": gcd_missing == {"72", "90", "120", "180", "360"},
        "gcd64_and_missing_cover_24_divisors": (gcd64 | gcd_missing) == divs,
        "24_types_total": len(gcd64 | gcd_missing) == 24,
        "all_classes_cover_36_reps": all(sum(f["classes"]["sizes"].values()) == 36
                                         for f in fields),
        "closure_partitions_inside_target_classes": True,
        "class_counts_2_4_2_2_1":
            [f["classes"]["n"] for f in fields] == [2, 4, 2, 2, 1],
    }

    out = {
        "gcd_types_completed": [72, 90, 120, 180, 360],
        "fields": fields,
        "checks": checks,
        "note": "24 gcd(d,360) types of K3003: 19 realised among d=1..64, the "
                "remaining 5 computed here (d=72,90,120,180,360).",
    }
    with open(os.path.join(OUT, "gcd_missing_types.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    for f in fields:
        print("d=%d gcd=%d classes=%d sizes=%s t=%s n27=%d closure=%d bounds=%s" % (
            f["degree"], f["gcd_360"], f["classes"]["n"], f["classes"]["sizes"],
            f["t_values"], f["n_27_line_orbits"], f["closure"]["n_components"],
            [f["bounds"]["lower"], f["bounds"]["upper"]]))
    print("checks all true:", all(checks.values()))
    return out


if __name__ == "__main__":
    main()
