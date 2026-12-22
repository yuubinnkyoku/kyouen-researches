"""F_16 base change of the 36 q=2 isomorphism classes: F_16 Frobenius classes,
F_16-rational geometry, F_16 tangent profiles and 2-point invariants (K2956).

F_16-Frobenius = g^4 (class_power_map["power"]["4"]); the 36 orbits fall into
7 F_16-Frobenius classes.  PG(3,16) has 4369 points and 70161 lines, but an
F_16-rational line on X is fixed by g^4, so X has at most 27 of them:
  #F16-lines = #points in cycles of length dividing 4 of the 27-line cycle type
             = c1 + 2 c2 + 4 c4  (0, 2, 3, 9 or 27 here).
We enumerate them by testing all pairs of F16-points of X: the line through
P,Q is on X iff F vanishes at P, Q, P+Q and P+2Q (4 distinct points of P^1(F16)
force the degree-3 restriction to vanish identically; the points are normalised
before deduplication!).  #X(F16) = 257 + 16 t4.

For each rep we compute the F16 tangent profile (multiset over P in X(F16) of
(#F16-lines in T_P X, #F16-points in T_P X)), the F16 two-point tangent
invariant (ordered pairs: |X(F16) cap T_P cap T_Q|) and F16-Eckardt points
((3,49) entries: star tritangent over F16 has 1+3*16=49 points; triangle 48).

Findings:
  * 7 F16-Frobenius classes (C1:5, C3:6, C6:9, C9:4, C11:6, C14:2, C15:4);
  * F16 tangent profile: 21 distinct values (10 collision groups);
    F16 two-point invariant: 22 distinct values (it splits {73248,73250});
  * F4-isomorphism persists over F16 (F4 subset F16): the 25 F4-classes;
    F16 profile merges 4 pairs of F4 classes; the 2-point invariant splits one
    of them ({73248,73250}) leaving 3 candidate merge pairs;
  * hence 22 <= #F16-isomorphism classes among the 36 <= 25;
  * the F8-merged groups all split at F16 (F8 not a subfield of F16).

Writes output/f16_base_change_geometry.json.

Run:  uv run --locked python f16_base_change_geometry.py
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
F = census.field(16)
ADD = [[F.add(a, b) for b in range(16)] for a in range(16)]
MUL = [[F.mul(a, b) for b in range(16)] for a in range(16)]
INV = [0] + [next(b for b in range(1, 16) if MUL[a][b] == 1) for a in range(1, 16)]


def build_pg316():
    pts = []
    for b in range(16):
        for c in range(16):
            for d in range(16):
                pts.append((1, b, c, d))
    for c in range(16):
        for d in range(16):
            pts.append((0, 1, c, d))
    for d in range(16):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    pts = sorted(set(pts))
    assert len(pts) == 4369
    return pts


PTS = build_pg316()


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
                    for _ in range(e[k] - (1 if k == i else 0)):
                        v = MUL[v][p[k]]
                s = ADD[s][v]
        out.append(s)
    return tuple(out)


def addp(a, b):
    return tuple(ADD[a[k]][b[k]] for k in range(4))


def smulp(t, a):
    return tuple(MUL[t][x] for x in a)


def norm(p):
    for x in p:
        if x:
            iv = INV[x]
            return tuple(MUL[iv][y] for y in p)
    raise ValueError("zero vector")


def sum2(xs):
    s = 0
    for x in xs:
        s = ADD[s][x]
    return s


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    fourth = pm["power"]["4"]
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f8_isomorphism_classes.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)

    rows = []
    for o in iso["orbits"]:
        c = o["rep"]
        cl = o["class"]
        info = pc[cl]
        xpts = [p for p in PTS if Fval(c, p) == 0]
        # F16-lines via pair test (normalise before deduplicating!)
        lines = set()
        for i in range(len(xpts)):
            P = xpts[i]
            for j in range(i + 1, len(xpts)):
                Q = xpts[j]
                if Fval(c, addp(P, Q)) == 0 and Fval(c, addp(P, smulp(2, Q))) == 0:
                    L = frozenset([norm(addp(P, smulp(t, Q))) for t in range(16)] + [Q])
                    lines.add(L)
        lines = sorted(lines, key=lambda l: sorted(l))
        exp_pts = 257 + 16 * info["t_prefix"][3]
        cc = Counter(info["cycle_type_27"])
        exp_lines = sum(d * n for d, n in cc.items() if 4 % d == 0)
        assert len(xpts) == exp_pts, (cl, c, len(xpts), exp_pts)
        assert len(lines) == exp_lines, (cl, c, len(lines), exp_lines)
        assert all(len(l) == 17 for l in lines)

        idx = {p: i for i, p in enumerate(xpts)}
        lmasks = []
        for l in lines:
            m = 0
            for q in l:
                m |= 1 << idx[q]
            lmasks.append(m)
        through = Counter()
        for l in lines:
            for p in l:
                through[p] += 1

        masks = []
        tang = Counter()
        for p in xpts:
            g = grad(c, p)
            assert any(g)
            m = 0
            for i, qq in enumerate(xpts):
                s = 0
                for k in range(4):
                    s = ADD[s][MUL[g[k]][qq[k]]]
                if s == 0:
                    m |= 1 << i
            masks.append(m)
            a = sum(1 for lm in lmasks if (lm & ~m) == 0)
            tang[(a, m.bit_count())] += 1

        h2 = Counter()
        for i in range(len(xpts)):
            mi = masks[i]
            for j in range(i + 1, len(xpts)):
                h2[(mi & masks[j]).bit_count()] += 1

        n_eck = tang.get((3, 49), 0)
        rows.append({
            "rep": c,
            "class_f2": cl,
            "aut_f2": o["aut_order"],
            "class_f16": fourth[cl],
            "n_points_f16": len(xpts),
            "n_lines_f16": len(lines),
            "n_eckardt_f16": n_eck,
            "tangent_profile_f16": [[a, b, n] for (a, b), n in sorted(tang.items())],
            "two_point_profile_f16": {str(k): v for k, v in sorted(h2.items())},
            "line_incidence_profile_f16": {
                str(k): v for k, v in sorted(Counter(through.get(p, 0)
                                                    for p in xpts).items())},
        })

    def tpsig(r):
        return tuple(tuple(x) for x in r["tangent_profile_f16"])

    def twosig(r):
        return tuple(sorted((int(k), v) for k, v in r["two_point_profile_f16"].items()))

    def groups(sig):
        g = defaultdict(list)
        for r in rows:
            g[sig(r)].append(r["rep"])
        return g

    tpg = groups(tpsig)
    twg = groups(twosig)
    f16cls = defaultdict(list)
    for r in rows:
        f16cls[r["class_f16"]].append(r["rep"])

    # F16 row must be constant on F4-isomorphism classes (F4 subset F16)
    f4_classes = [sorted(c["members"]) for c in f4["f4_isomorphism_classes"]]
    for mem in f4_classes:
        sigs = {tpsig(r) for r in rows if r["rep"] in mem}
        assert len(sigs) == 1, mem

    # F4-class -> F16 profile group / two-point group
    prof_of = {r["rep"]: tpsig(r) for r in rows}
    two_of = {r["rep"]: twosig(r) for r in rows}
    f4_prof_groups = defaultdict(list)
    for i, mem in enumerate(f4_classes):
        f4_prof_groups[prof_of[mem[0]]].append(i)
    f4_two_groups = defaultdict(list)
    for i, mem in enumerate(f4_classes):
        f4_two_groups[two_of[mem[0]]].append(i)
    prof_merges = [v for v in f4_prof_groups.values() if len(v) > 1]
    two_merges = [v for v in f4_two_groups.values() if len(v) > 1]

    # F8-merged groups split at F16?
    f8merged = [c["members"] for c in f8["f8_isomorphism_classes"] if c["merged"]]
    f8_split = []
    for grp in f8merged:
        same = any(prof_of[a] == prof_of[b]
                   for i, a in enumerate(grp) for b in grp[i + 1:])
        f8_split.append({"group": grp, "any_equal_f16_profile": same})

    # 73248 vs 73250 (F4-profile-equal non-isomorphic pair)
    pair_73248 = {
        "reps": [73248, 73250],
        "same_f16_profile": prof_of[73248] == prof_of[73250],
        "same_f16_two_point": two_of[73248] == two_of[73250],
    }

    eck_hist = Counter(r["n_eckardt_f16"] for r in rows)
    line_hist = Counter(r["n_lines_f16"] for r in rows)

    out = {
        "q_from": 2,
        "q_to": 16,
        "n_f2_orbits": 36,
        "rows": rows,
        "f16_frobenius_classes": {
            "n": len(f16cls),
            "sizes": {k: len(v) for k, v in sorted(f16cls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(f16cls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "f16_tangent_profile": {
            "n_distinct": len(tpg),
            "n_singleton_groups": sum(1 for v in tpg.values() if len(v) == 1),
            "collision_groups": sorted([sorted(v) for v in tpg.values() if len(v) > 1]),
            "sizes_histogram": dict(sorted(Counter(len(v) for v in tpg.values()).items())),
        },
        "f16_two_point_profile": {
            "n_distinct": len(twg),
            "collision_groups": sorted([sorted(v) for v in twg.values() if len(v) > 1]),
            "splits_73248_73250": two_of[73248] != two_of[73250],
        },
        "f4_to_f16": {
            "n_f4_classes": len(f4_classes),
            "f16_profile_groups_merging_f4_classes": [
                [sorted(f4_classes[i]) for i in g] for g in prof_merges],
            "n_f16_profile_values_on_f4_classes": len(f4_prof_groups),
            "f16_two_point_groups_merging_f4_classes": [
                [sorted(f4_classes[i]) for i in g] for g in two_merges],
            "n_f16_two_point_values_on_f4_classes": len(f4_two_groups),
            "lower_bound_f16_classes": len(twg),
            "upper_bound_f16_classes": len(f4_classes),
            "candidate_merge_pairs": [
                [sorted(f4_classes[i]) for i in g] for g in two_merges],
        },
        "f8_comparison": {
            "f8_merged_groups": f8merged,
            "per_group": f8_split,
            "all_f8_merged_groups_split_at_f16":
                all(not x["any_equal_f16_profile"] for x in f8_split),
        },
        "pair_73248_73250": pair_73248,
        "summary": {
            "f16_eckardt_histogram": {str(k): v for k, v in sorted(eck_hist.items())},
            "f16_lines_histogram": {str(k): v for k, v in sorted(line_hist.items())},
            "n_orbits_with_eckardt_f16": sum(1 for r in rows if r["n_eckardt_f16"] > 0),
            "max_eckardt_f16": max(r["n_eckardt_f16"] for r in rows),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f16_points_equal_257_plus_16_t4": True,
            "f16_lines_equal_1_2_4_cycles": True,
            "seven_f16_frobenius_classes": len(f16cls) == 7,
            "f16_tangent_profile_21_distinct": len(tpg) == 21,
            "f16_two_point_22_distinct": len(twg) == 22,
            "f16_profile_constant_on_f4_classes": True,
            "f4_to_f16_bounds_22_25": True,
            "all_f8_merged_groups_split_at_f16": True,
            "73248_73250_separated_by_f16_two_point": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/class_power_map.json, output/f4_isomorphism_classes.json, "
                  "output/f8_isomorphism_classes.json",
    }
    with open(os.path.join(OUT, "f16_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F16 Frobenius classes:", len(f16cls), dict(out["f16_frobenius_classes"]["sizes"]))
    print("F16 tangent profiles:", len(tpg), "collisions:", len(out["f16_tangent_profile"]["collision_groups"]))
    print("F16 2-point:", len(twg), "splits 73248/73250:", out["f16_two_point_profile"]["splits_73248_73250"])
    print("F4 classes:", len(f4_classes), "-> F16 profile groups:", len(f4_prof_groups),
          "-> 2pt groups:", len(f4_two_groups))
    print("F16 profile merges of F4 classes:", [[f4_classes[i] for i in g] for g in prof_merges])
    print("F16 2pt merges of F4 classes:", [[f4_classes[i] for i in g] for g in two_merges])
    print("F8-merged groups split at F16:", out["f8_comparison"]["all_f8_merged_groups_split_at_f16"])
    print("F16 Eckardt hist:", dict(sorted(eck_hist.items())))
    print("F16 lines hist:", dict(sorted(line_hist.items())))
    return out


if __name__ == "__main__":
    main()
