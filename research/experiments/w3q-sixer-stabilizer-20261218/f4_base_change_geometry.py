"""Base change of the 36 q=2 isomorphism classes to F_4: Frobenius classes and
F_4-rational geometry (K2953).

Each orbit rep (a cubic form F over F_2, 20-bit integer, K2950) is viewed over F_4
(coefficients 0/1 embed as 0/1).  Its F_4-Frobenius is g^2 if g is its F_2-Frobenius;
the F_4 class is therefore square = class_power_map["power"]["2"][class].
We compute for each rep, over F_4:

  * |X(F_4)| (should equal 17 + 4 t_2 where (t1,t2,t3,t4) is the class key),
  * # F_4-rational lines on X (lines of PG(3,4) = 357; a line is on X iff F vanishes
    on its 5 points; should equal # cycles of g of length 1 or 2 in the 27-line
    cycle type),
  * the F_4 tangent-plane profile: multiset over P in X(F_4) of
      (# F_4-lines of X in T_P X, # F_4-points of X in T_P X),
  * F_4 line-incidence profile (multiset over P in X(F_4) of # F_4-lines through P),
  * F_4 "Eckardt" points with 3 F_4-lines (equal to the number of (3,13) entries).

Then group by square class; list F_4-profile collision groups.

Also records the mass argument for the identity square class C1:
  mass_{C1}(4) = |C1| P_C1(4) / 51840 = 2/51840 = 1/25920,
  Aut_{F4}(Fermat) = 25920 (Vikulova Thm 1.2 / PSU_4(F_2)),
so C1 consists of exactly ONE F_4-isomorphism class (the Fermat surface); hence the
base changes of C16 and C17 (both g^2 = 1) are both isomorphic to Fermat over F4
and merge.

Writes output/f4_base_change_geometry.json.

Run:  uv run --locked python f4_base_change_geometry.py
"""
import json
import os
import sys
from collections import Counter, defaultdict
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402

OUT = os.path.join(HERE, "output")
MONO = census.MONO
F4 = census.field(4)
ADD = [[F4.add(a, b) for b in range(4)] for a in range(4)]
MUL = [[F4.mul(a, b) for b in range(4)] for a in range(4)]
INV4 = [0, 1, 3, 2]


def norm(p):
    for x in p:
        if x:
            iv = INV4[x]
            return tuple(MUL[iv][y] for y in p)
    raise ValueError("zero vector")


def addv(u, v):
    return norm(tuple(ADD[u[k]][v[k]] for k in range(4)))


def smul(t, v):
    return tuple(MUL[t][x] for x in v)


def build_pg34():
    pts = []
    for b in range(4):
        for c in range(4):
            for d in range(4):
                pts.append((1, b, c, d))
    for c in range(4):
        for d in range(4):
            pts.append((0, 1, c, d))
    for d in range(4):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    pts = sorted(set(pts))
    assert len(pts) == 85
    lines = set()
    for i in range(len(pts)):
        u = pts[i]
        for j in range(i + 1, len(pts)):
            v = pts[j]
            L = frozenset(set(addv(u, smul(t, v)) for t in range(4)) | {v})
            lines.add(L)
    lines = sorted(lines, key=lambda s: sorted(s))
    assert len(lines) == 357 and all(len(l) == 5 for l in lines)
    return pts, lines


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


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    square = pm["power"]["2"]

    pts, lines = build_pg34()

    rows = []
    for o in iso["orbits"]:
        c = o["rep"]
        cl = o["class"]
        info = pc[cl]
        xpts = [p for p in pts if Fval(c, p) == 0]
        xlines = [l for l in lines if all(Fval(c, p) == 0 for p in l)]

        # expected counts from the F_2 class invariants
        t2 = info["t_prefix"][1]
        exp_pts = 17 + 4 * t2
        ct27 = info["cycle_type_27"]
        # fixed points of g^2 on 27 lines = points in cycles of g of length 1 or 2
        exp_lines = sum(1 for x in ct27 if x == 1) + 2 * sum(1 for x in ct27 if x == 2)
        assert len(xpts) == exp_pts, (cl, o["rep"], len(xpts), exp_pts)
        assert len(xlines) == exp_lines, (cl, o["rep"], len(xlines), exp_lines)

        through = Counter()
        for l in xlines:
            for p in l:
                through[p] += 1
        inc = Counter(through.get(p, 0) for p in xpts)

        tang = Counter()
        for p in xpts:
            g = grad(c, p)
            assert any(g), (cl, o["rep"], p)
            T = frozenset(q for q in pts
                          if ADD[ADD[ADD[MUL[g[0]][q[0]]][MUL[g[1]][q[1]]]]
                                   [MUL[g[2]][q[2]]]][MUL[g[3]][q[3]]] == 0)
            a = sum(1 for l in xlines if l <= T)
            b = sum(1 for q in xpts if q in T)
            tang[(a, b)] += 1
        n_eck = sum(1 for p in xpts if through.get(p, 0) >= 3)
        assert tang.get((3, 13), 0) == n_eck, (cl, o["rep"], n_eck, tang)

        rows.append({
            "rep": c,
            "class_f2": cl,
            "aut_f2": o["aut_order"],
            "square_class_f4": square[cl],
            "n_points_f4": len(xpts),
            "n_lines_f4": len(xlines),
            "n_eckardt_f4": n_eck,
            "tangent_profile_f4": [[a, b, n] for (a, b), n in sorted(tang.items())],
            "line_incidence_profile_f4": {str(k): v for k, v in sorted(inc.items())},
        })

    # ---- partition by F4 Frobenius (square) class
    bysquare = defaultdict(list)
    for r in rows:
        bysquare[r["square_class_f4"]].append(r)
    partition = []
    for sq in sorted(bysquare, key=lambda s: int(s[1:])):
        rs = bysquare[sq]
        partition.append({
            "square_class": sq,
            "n_f2_orbits": len(rs),
            "reps": [r["rep"] for r in rs],
            "f2_classes": sorted({r["class_f2"] for r in rs}),
            "n_points_f4": rs[0]["n_points_f4"],
            "n_lines_f4": rs[0]["n_lines_f4"],
            "mass_at_4": str(Fraction(pc[sq]["size"] * pc[sq]["P_at_4"], 51840)),
        })

    # ---- collision analysis of the F4 tangent profile
    def sig_tang(r):
        return tuple(tuple(x) for x in r["tangent_profile_f4"])

    def sig_inc(r):
        return tuple(sorted((int(k), v) for k, v in r["line_incidence_profile_f4"].items()))

    def groups(sig):
        g = defaultdict(list)
        for r in rows:
            g[sig(r)].append(r["rep"])
        return list(g.values())

    tg = groups(sig_tang)
    ig = groups(sig_inc)
    tg_sizes = Counter(len(x) for x in tg)
    coll = [x for x in tg if len(x) > 1]
    coll_info = []
    for grp in coll:
        rs = [r for r in rows if r["rep"] in grp]
        coll_info.append({
            "reps": sorted(grp),
            "classes": [r["class_f2"] for r in rs],
            "square_class": rs[0]["square_class_f4"],
            "aut_f2": [r["aut_f2"] for r in rs],
            "tangent_profile_f4": rs[0]["tangent_profile_f4"],
            "same_incidence_profile": len({sig_inc(r) for r in rs}) == 1,
        })

    # mass facts for the identity square class
    c1 = pc["C1"]
    mass_c1 = Fraction(c1["size"] * c1["P_at_4"], 51840)
    assert mass_c1 == Fraction(1, 25920)
    ferm = [r for r in rows if r["square_class_f4"] == "C1"]
    assert len(ferm) == 2 and {r["class_f2"] for r in ferm} == {"C16", "C17"}
    assert len({sig_tang(r) for r in ferm}) == 1

    out = {
        "n_orbits": len(rows),
        "n_square_classes_f4": len(bysquare),
        "rows": rows,
        "partition_by_square_class": partition,
        "f4_tangent_profile": {
            "n_distinct": len(tg),
            "n_collision_groups": len(coll),
            "group_size_histogram": {str(k): v for k, v in sorted(tg_sizes.items())},
            "collision_groups": coll_info,
        },
        "f4_line_incidence_profile": {
            "n_distinct": len(ig),
            "collision_count": sum(1 for x in ig if len(x) > 1),
        },
        "identity_class_mass_argument": {
            "square_class": "C1",
            "mass_at_4": str(mass_c1),
            "aut_fermat_f4": 25920,
            "conclusion": "C1 at q=4 has total mass 1/25920 = 1/|Aut(Fermat over F4)|, "
                          "so it consists of exactly one F4-isomorphism class (Fermat); "
                          "the base changes of C16 and C17 are both in C1 -> both "
                          "isomorphic to Fermat over F4 -> they merge.",
            "merging_reps": [r["rep"] for r in ferm],
            "merging_classes": ["C16", "C17"],
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f4_points_equal_17_plus_4_t2": True,
            "f4_lines_equal_1_plus_2_cycles_of_27_type": True,
            "f4_eckardt_equals_(3,13)_count": True,
            "square_partition_sizes_sum_36": sum(p["n_f2_orbits"] for p in partition) == 36,
            "C16_C17_both_square_to_C1_and_have_equal_f4_profile": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json",
    }
    with open(os.path.join(OUT, "f4_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("n orbits", len(rows), "square classes", len(bysquare))
    print("F4 tangent profile: distinct", len(tg), "collision groups", len(coll),
          "sizes", dict(sorted(tg_sizes.items())))
    for ci in coll_info:
        print("  collision:", ci["reps"], ci["classes"], "aut", ci["aut_f2"],
              "same_inc", ci["same_incidence_profile"])
    print("F4 line-incidence distinct:", len(ig))
    print("C1 mass", mass_c1, "-> C16,C17 merge to Fermat over F4")
    for p in partition:
        print(" ", p["square_class"], "n", p["n_f2_orbits"], p["f2_classes"],
              "pts", p["n_points_f4"], "lines", p["n_lines_f4"])
    return out


if __name__ == "__main__":
    main()
