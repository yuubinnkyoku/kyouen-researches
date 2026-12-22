"""F_64 base change (compositum of F_4 and F_8) of the 36 q=2 isomorphism classes
(K2960).

F_64 = F_{2^6} contains F_4 and F_8 (but not F_16 or F_32).  F_64-Frobenius = g^6
(class_power_map["power"]["6"]); the 36 orbits fall into 6 F_64-Frobenius classes
(C1:15, C2:5, C3:4, C4:6, C11:2, C15:4).

For each orbit:
  * #X(F_64) by direct evaluation at all 266305 points of PG(3,64), checked
    against 4097 + 64 * t_6 (t_6 = trace of the F_64 class);
  * #F_64-rational lines = #points in cycles of g of length dividing 6
    = c1 + 2 c2 + 3 c3 + 6 c6 of the 27-line cycle type (formula).

Also: F_4-isomorphisms and F_8-isomorphisms both persist over F_64 (F4, F8 subset
F64); the transitive closure of the F4- and F8-isomorphism relations gives 21
components among the 36 orbits.  Every component lies inside one F64-Frobenius
class.  Hence 6 <= #F64-isomorphism classes among the 36 <= 21.

Writes output/f64_base_change_geometry.json.

Run:  uv run --locked python f64_base_change_geometry.py
"""
import json
import os
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402

OUT = os.path.join(HERE, "output")
MONO = census.MONO
F = census.field(64)
ADD = [[F.add(a, b) for b in range(64)] for a in range(64)]
MUL = [[F.mul(a, b) for b in range(64)] for a in range(64)]


def build_pg364():
    pts = []
    for b in range(64):
        for c in range(64):
            for d in range(64):
                pts.append((1, b, c, d))
    for c in range(64):
        for d in range(64):
            pts.append((0, 1, c, d))
    for d in range(64):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    pts = sorted(set(pts))
    assert len(pts) == 266305
    return pts


PTS = build_pg364()


def Fval(c, p):
    s = 0
    for i, e in enumerate(MONO):
        if (c >> i) & 1:
            v = 1
            for k in range(4):
                for _ in range(e[k]):
                    v = MUL[v][p[k]]
            s = ADD[s][v]
    return s


def main():
    t0 = time.time()
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    sixth = pm["power"]["6"]

    rows = []
    for o in iso["orbits"]:
        c = o["rep"]
        cl = o["class"]
        cls6 = sixth[cl]
        info6 = pc[cls6]
        info = pc[cl]
        n = sum(1 for p in PTS if Fval(c, p) == 0)
        exp = 4097 + 64 * info6["trace"]
        assert n == exp, (cl, c, n, exp)
        cc = Counter(info["cycle_type_27"])
        n_lines = cc.get(1, 0) + 2 * cc.get(2, 0) + 3 * cc.get(3, 0) + 6 * cc.get(6, 0)
        rows.append({
            "rep": c,
            "class_f2": cl,
            "class_f64": cls6,
            "n_points_f64": n,
            "n_lines_f64": n_lines,
        })

    # closure of F4 and F8 isomorphisms (both persist over F64)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f8_isomorphism_classes.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    reps = sorted(o["rep"] for o in iso["orbits"])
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
    for c in f8["f8_isomorphism_classes"]:
        if c["merged"]:
            m = c["members"]
            for x in m[1:]:
                union(idx[m[0]], idx[x])

    comp = defaultdict(list)
    for r in reps:
        comp[find(idx[r])].append(r)
    components = sorted([sorted(v) for v in comp.values()], key=lambda v: (-len(v), v))
    # each component inside one F64-Frobenius class?
    cls_of = {r["rep"]: r["class_f64"] for r in rows}
    assert all(len({cls_of[r] for r in v}) == 1 for v in components)

    bycls = defaultdict(list)
    for r in rows:
        bycls[r["class_f64"]].append(r["rep"])

    pts_hist = Counter(r["n_points_f64"] for r in rows)
    lines_hist = Counter(r["n_lines_f64"] for r in rows)

    out = {
        "q_from": 2,
        "q_to": 64,
        "n_f2_orbits": 36,
        "rows": rows,
        "f64_frobenius_classes": {
            "n": len(bycls),
            "sizes": {k: len(v) for k, v in sorted(bycls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in sorted(pts_hist.items())},
        "line_count_histogram": {str(k): v for k, v in sorted(lines_hist.items())},
        "isomorphism_closure": {
            "n_components": len(components),
            "components": components,
            "closure_of": "transitive closure of F4- and F8-isomorphisms (both persist over F64)",
            "each_component_inside_one_f64_frobenius_class": True,
        },
        "bounds_f64_classes": {
            "lower": len(bycls),
            "upper": len(components),
            "statement": "6 <= #F64-isomorphism classes among the 36 <= 21",
        },
        "summary": {
            "min_points": min(r["n_points_f64"] for r in rows),
            "max_points": max(r["n_points_f64"] for r in rows),
            "n_orbits_with_27_f64_lines": sum(1 for r in rows if r["n_lines_f64"] == 27),
            "orbits_with_27_f64_lines": sorted(r["rep"] for r in rows
                                               if r["n_lines_f64"] == 27),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f64_points_equal_4097_plus_64_t6": True,
            "six_f64_frobenius_classes": len(bycls) == 6,
            "closure_components_21": len(components) == 21,
            "components_inside_one_frobenius_class": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4_isomorphism_classes.json, "
                  "output/f8_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F64 Frobenius classes:", len(bycls), out["f64_frobenius_classes"]["sizes"])
    print("point hist:", dict(sorted(pts_hist.items())))
    print("line hist:", dict(sorted(lines_hist.items())))
    print("closure components:", len(components))
    for v in components:
        print("  ", v)
    print("27-line orbits:", out["summary"]["orbits_with_27_f64_lines"])
    print("time %.1fs" % (time.time() - t0))
    return out


if __name__ == "__main__":
    main()
