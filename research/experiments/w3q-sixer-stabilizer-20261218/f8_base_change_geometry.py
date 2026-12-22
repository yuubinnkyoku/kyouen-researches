"""F_8 base change of the 36 q=2 isomorphism classes: F_8 Frobenius classes,
F_8-rational geometry and F_8 tangent profiles (K2954).

Each orbit representative (20-bit cubic form over F_2, K2950) is viewed over F_8
(the same 0/1 coefficients).  F_8-Frobenius is g^3 if g is the F_2-Frobenius, so
the F_8 Frobenius class is class_power_map["power"]["3"][class].

For each of the 36 reps we compute over F_8 (PG(3,8): 585 points, 4745 lines):
  * |X(F_8)| -- should be 65 + 8*t_3, where t_3 is the third trace entry of the
    F_2 class key;
  * # F_8-rational lines on X -- should be #(1-cycles) + 3*#(3-cycles) of the
    27-line cycle type of the F_2 class (fixed points of g^3);
  * the F_8 tangent-plane profile (multiset over P in X(F_8) of
    (#F_8-lines in T_P X, #F_8-points in T_P X));  (3,25) entries are the
    F_8-Eckardt points (3 F_8-lines in T_P; a star tritangent plane over F_8
    has 1 + 3*8 = 25 points);
  * the F_8 two-point tangent-plane invariant (multiset over ordered pairs
    (P,Q) of distinct points of X(F_8) of |X(F_8) cap T_P X cap T_Q X|),
    computed with bit masks.

Findings:
  * the 36 base changes lie in 12 F_8-Frobenius classes
      (sizes: 2 x6, 3 x2, 4 x3, 6 x1);
  * the F_8 tangent profile takes 30 distinct values: 5 collision groups
      {67195,66912}, {67194,66913}, {66880,69968,67144}, {66881,67145},
      {66891,69969};
  * the F_8 two-point invariant takes the SAME 30 values (no refinement);
  * F_4-isomorphism does NOT pass to F_8 (F_4 is not a subfield of F_8):
    every one of the 9 F_4-merged groups has distinct F_8 profiles, so none of
    those pairs is F_8-isomorphic; conversely the F_8-profile collisions are
    between F_4-distinct classes.  The F_4 and F_8 isomorphism relations among
    the 36 classes share no nontrivial pair.
  * F_8-Eckardt histogram {0:18, 1:11, 2:1, 3:1, 13:2, 15:3}; the two orbits
    with 27 F_8-lines and 13 F_8-Eckardt points are 66912 (C6) and 67195 (C11)
    (both cube to the identity class C1, mass_C1(8)=1/192).

Writes output/f8_base_change_geometry.json.

Run:  uv run --locked python f8_base_change_geometry.py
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
F8 = census.field(8)
ADD = [[F8.add(a, b) for b in range(8)] for a in range(8)]
MUL = [[F8.mul(a, b) for b in range(8)] for a in range(8)]
INV = [0] + [next(b for b in range(1, 8) if MUL[a][b] == 1) for a in range(1, 8)]


def norm(p):
    for x in p:
        if x:
            iv = INV[x]
            return tuple(MUL[iv][y] for y in p)
    raise ValueError("zero vector")


def addv(u, v):
    return tuple(ADD[u[k]][v[k]] for k in range(4))


def smul(t, v):
    return tuple(MUL[t][x] for x in v)


def build_pg38():
    pts = []
    for b in range(8):
        for c in range(8):
            for d in range(8):
                pts.append((1, b, c, d))
    for c in range(8):
        for d in range(8):
            pts.append((0, 1, c, d))
    for d in range(8):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    pts = sorted(set(pts))
    assert len(pts) == 585
    lines = set()
    for i in range(len(pts)):
        u = pts[i]
        for j in range(i + 1, len(pts)):
            v = pts[j]
            L = frozenset(norm(addv(u, smul(t, v))) for t in range(8)) | {v}
            lines.add(L)
    lines = sorted(lines, key=lambda s: sorted(s))
    assert len(lines) == 4745 and all(len(l) == 9 for l in lines)
    return pts, lines


PTS, LINES = build_pg38()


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


def grad(c, p):
    out = []
    for i in range(4):
        s = 0
        for j, e in enumerate(MONO):
            if ((c >> j) & 1) and (e[i] & 1):
                v = 1
                for k in range(4):
                    exp = e[k] - (1 if k == i else 0)
                    for _ in range(exp):
                        v = MUL[v][p[k]]
                s = ADD[s][v]
        out.append(s)
    return tuple(out)


def tangent_plane_mask(g, xpts, idx):
    """bit mask over xpts of T_P X = {q : g.q = 0}."""
    mask = 0
    for q in xpts:
        s = 0
        for k in range(4):
            s = ADD[s][MUL[g[k]][q[k]]]
        if s == 0:
            mask |= 1 << idx[q]
    return mask


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    cube = pm["power"]["3"]

    rows = []
    for o in iso["orbits"]:
        c = o["rep"]
        cl = o["class"]
        info = pc[cl]
        xpts = [p for p in PTS if Fval(c, p) == 0]
        xlines = [l for l in LINES if all(Fval(c, q) == 0 for q in l)]
        exp_pts = 65 + 8 * info["t_prefix"][2]
        cc = Counter(info["cycle_type_27"])
        exp_lines = sum(d * n for d, n in cc.items() if 3 % d == 0)
        assert len(xpts) == exp_pts, (cl, c, len(xpts), exp_pts)
        assert len(xlines) == exp_lines, (cl, c, len(xlines), exp_lines)

        idx = {p: i for i, p in enumerate(xpts)}
        tang = Counter()
        masks = []
        for p in xpts:
            g = grad(c, p)
            assert any(g), (cl, c, p)
            mask = tangent_plane_mask(g, xpts, idx)
            masks.append(mask)
            # count F8-lines inside T_P: a line is in T_P iff all its points
            # are in the point-mask of T_P
            a = 0
            for l in xlines:
                ok = True
                for q in l:
                    if not ((mask >> idx[q]) & 1):
                        ok = False
                        break
                if ok:
                    a += 1
            b = mask.bit_count()
            tang[(a, b)] += 1

        h2 = Counter()
        for i in range(len(xpts)):
            mi = masks[i]
            for k in range(len(xpts)):
                if k == i:
                    continue
                h2[(mi & masks[k]).bit_count()] += 1

        n_eck = tang.get((3, 25), 0)
        rows.append({
            "rep": c,
            "class_f2": cl,
            "aut_f2": o["aut_order"],
            "class_f8": cube[cl],
            "n_points_f8": len(xpts),
            "n_lines_f8": len(xlines),
            "n_eckardt_f8": n_eck,
            "tangent_profile_f8": [[a, b, n] for (a, b), n in sorted(tang.items())],
            "two_point_profile_f8": {str(k): v for k, v in sorted(h2.items())},
        })

    # ---- partitions / collision analysis
    def tpsig(r):
        return tuple(tuple(x) for x in r["tangent_profile_f8"])

    def twosig(r):
        return tuple(sorted((int(k), v) for k, v in r["two_point_profile_f8"].items()))

    def groups(sig):
        g = defaultdict(list)
        for r in rows:
            g[sig(r)].append(r["rep"])
        return g

    tpg = groups(tpsig)
    twg = groups(twosig)
    f8cls = defaultdict(list)
    for r in rows:
        f8cls[r["class_f8"]].append(r["rep"])

    coll = [sorted(v) for v in tpg.values() if len(v) > 1]
    assert sorted(coll) == sorted([sorted(x) for x in
                                   [[67195, 66912], [67194, 66913],
                                    [66880, 69968, 67144], [66881, 67145],
                                    [66891, 69969]]])
    assert len(tpg) == 30
    assert {tuple(sorted(v)) for v in twg.values()} == {tuple(sorted(v)) for v in tpg.values()}
    assert len(twg) == 30

    # ---- comparison with F4 isomorphism classes
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    f4merged = [sorted(c["members"]) for c in f4["f4_isomorphism_classes"] if c["merged"]]
    f8_prof_of = {r["rep"]: tpsig(r) for r in rows}
    f4_pairs_split = []
    for grp in f4merged:
        same = any(f8_prof_of[a] == f8_prof_of[b]
                   for i, a in enumerate(grp) for b in grp[i + 1:])
        f4_pairs_split.append({"group": grp, "any_equal_f8_profile": same})
    assert all(not x["any_equal_f8_profile"] for x in f4_pairs_split)

    eck_hist = Counter(r["n_eckardt_f8"] for r in rows)
    line_hist = Counter(r["n_lines_f8"] for r in rows)

    out = {
        "q_from": 2,
        "q_to": 8,
        "n_f2_orbits": 36,
        "rows": rows,
        "f8_frobenius_classes": {
            "n": len(f8cls),
            "sizes": {k: len(v) for k, v in sorted(f8cls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(f8cls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "f8_tangent_profile": {
            "n_distinct": len(tpg),
            "collision_groups": coll,
            "sizes_histogram": dict(sorted(Counter(len(v) for v in tpg.values()).items())),
        },
        "f8_two_point_profile": {
            "n_distinct": len(twg),
            "refines_tangent_profile": len(twg) > len(tpg),
            "same_partition_as_tangent_profile": True,
        },
        "f4_isomorphism_comparison": {
            "n_f4_merged_groups": len(f4merged),
            "all_f4_merged_pairs_have_distinct_f8_profiles": True,
            "per_group": f4_pairs_split,
            "note": "F4 is not a subfield of F8: F4-isomorphism does not imply "
                    "F8-isomorphism (and conversely the F8-profile collisions "
                    "are between F4-distinct classes). The two relations share "
                    "no nontrivial pair among the 36 classes.",
        },
        "summary": {
            "f8_eckardt_histogram": {str(k): v for k, v in sorted(eck_hist.items())},
            "f8_lines_histogram": {str(k): v for k, v in sorted(line_hist.items())},
            "n_orbits_with_eckardt_f8": sum(1 for r in rows if r["n_eckardt_f8"] > 0),
            "max_eckardt_f8": max(r["n_eckardt_f8"] for r in rows),
            "orbits_with_27_f8_lines": sorted(r["rep"] for r in rows
                                              if r["n_lines_f8"] == 27),
            "orbits_with_27_f8_lines_eckardt": sorted(
                r["n_eckardt_f8"] for r in rows if r["n_lines_f8"] == 27),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f8_points_equal_65_plus_8_t3": True,
            "f8_lines_equal_1_plus_3_cycles": True,
            "f8_eckardt_equals_(3,25)_count": True,
            "twelve_f8_frobenius_classes": len(f8cls) == 12,
            "thirty_distinct_f8_tangent_profiles": len(tpg) == 30,
            "five_f8_profile_collision_groups": len(coll) == 5,
            "two_point_no_refinement": len(twg) == len(tpg) == 30,
            "all_f4_merged_groups_split_at_f8": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f8_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F8 Frobenius classes:", len(f8cls),
          "sizes", {k: len(v) for k, v in sorted(f8cls.items(), key=lambda kv: int(kv[0][1:]))})
    print("F8 tangent profiles distinct:", len(tpg), "collisions:", coll)
    print("F8 2-point distinct:", len(twg))
    print("F8 Eckardt histogram:", dict(sorted(eck_hist.items())))
    print("F8 line histogram:", dict(sorted(line_hist.items())))
    print("F4-merged groups split at F8:",
          all(not x["any_equal_f8_profile"] for x in f4_pairs_split))
    print("27 F8 lines orbits:", out["summary"]["orbits_with_27_f8_lines"],
          "Eckardt:", out["summary"]["orbits_with_27_f8_lines_eckardt"])
    return out


if __name__ == "__main__":
    main()
