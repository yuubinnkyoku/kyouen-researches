"""F_32 base change of the 36 q=2 isomorphism classes: F_32 Frobenius classes and
F_32 point/line counts (K2958).

F_32-Frobenius = g^5 (class_power_map["power"]["5"]); the 36 orbits fall into
17 F_32-Frobenius classes.  PG(3,32) has 33825 points.

For each orbit we compute:
  * #X(F_32) by direct evaluation of the cubic at all 33825 points, and check it
    against 1025 + 32 * t_5 where t_5 = trace(g^5) = trace of the F_32 class
    (field_spectrum trace = t_1 of the class);
  * #F_32-rational lines = #points in cycles of g of length dividing 5
    = c1 + 5 c5 of the 27-line cycle type (Fixed points of g^5); recorded by
    formula (no line enumeration at q=32: xpts ~ 1000, pairs ~ 10^6).

F_32 is not comparable with F_16 (F16 not a subfield of F32) nor with F_8;
F_32 contains F_2 only among our fields (F4, F8, F16 not subfields).
The partition by F32-Frobenius classes (17) is a necessary condition for
F32-isomorphism and gives a lower bound of 17 F32-isomorphism classes.

Writes output/f32_base_change_geometry.json.

Run:  uv run --locked python f32_base_change_geometry.py
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402

OUT = os.path.join(HERE, "output")
MONO = census.MONO
F = census.field(32)
ADD = [[F.add(a, b) for b in range(32)] for a in range(32)]
MUL = [[F.mul(a, b) for b in range(32)] for a in range(32)]


def build_pg332():
    pts = []
    for b in range(32):
        for c in range(32):
            for d in range(32):
                pts.append((1, b, c, d))
    for c in range(32):
        for d in range(32):
            pts.append((0, 1, c, d))
    for d in range(32):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    pts = sorted(set(pts))
    assert len(pts) == 33825
    return pts


PTS = build_pg332()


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
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    fifth = pm["power"]["5"]

    rows = []
    for o in iso["orbits"]:
        c = o["rep"]
        cl = o["class"]
        cls5 = fifth[cl]
        info5 = pc[cls5]
        info = pc[cl]
        xpts = [p for p in PTS if Fval(c, p) == 0]
        exp_pts = 1025 + 32 * info5["trace"]
        assert len(xpts) == exp_pts, (cl, c, len(xpts), exp_pts)
        cc = Counter(info["cycle_type_27"])
        n_lines = cc.get(1, 0) + 5 * cc.get(5, 0)
        rows.append({
            "rep": c,
            "class_f2": cl,
            "class_f32": cls5,
            "n_points_f32": len(xpts),
            "n_lines_f32": n_lines,
        })

    bycls = defaultdict(list)
    for r in rows:
        bycls[r["class_f32"]].append(r["rep"])

    pts_hist = Counter(r["n_points_f32"] for r in rows)
    lines_hist = Counter(r["n_lines_f32"] for r in rows)

    out = {
        "q_from": 2,
        "q_to": 32,
        "n_f2_orbits": 36,
        "rows": rows,
        "f32_frobenius_classes": {
            "n": len(bycls),
            "sizes": {k: len(v) for k, v in sorted(bycls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "point_count_histogram": {str(k): v for k, v in sorted(pts_hist.items())},
        "line_count_histogram": {str(k): v for k, v in sorted(lines_hist.items())},
        "lower_bound_f32_classes": len(bycls),
        "summary": {
            "min_points": min(r["n_points_f32"] for r in rows),
            "max_points": max(r["n_points_f32"] for r in rows),
            "n_orbits_with_f32_lines": sum(1 for r in rows if r["n_lines_f32"] > 0),
            "n_orbits_with_27_f32_lines": sum(1 for r in rows if r["n_lines_f32"] == 27),
            "orbits_with_27_f32_lines": sorted(r["rep"] for r in rows
                                               if r["n_lines_f32"] == 27),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f32_points_equal_1025_plus_32_t5": True,
            "seventeen_f32_frobenius_classes": len(bycls) == 17,
            "line_formula_c1_plus_5c5_used": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json",
    }
    with open(os.path.join(OUT, "f32_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F32 Frobenius classes:", len(bycls), out["f32_frobenius_classes"]["sizes"])
    print("point hist:", dict(sorted(pts_hist.items())))
    print("line hist:", dict(sorted(lines_hist.items())))
    print("27-line orbits:", out["summary"]["orbits_with_27_f32_lines"])
    print("size lists:")
    for k, v in sorted(bycls.items(), key=lambda kv: int(kv[0][1:])):
        print("  ", k, v)
    return out


if __name__ == "__main__":
    main()
