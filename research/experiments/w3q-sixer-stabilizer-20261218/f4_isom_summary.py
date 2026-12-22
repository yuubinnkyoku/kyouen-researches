"""Assemble the F_4-isomorphism classes of the base changes of the 36 q=2 classes (K2953).

Inputs:
  * output/f4_base_change_geometry.json   (36 rows; F4 geometry + F4 tangent profiles)
  * output/f4_isom_<S>_<T>.json           (frame-search results for the bigger pairs:
     66912->66920 found, 66882->66891 found, 73248->73250 NOT found)
  * the nine transvection isomorphisms found by the simple-family search:
     67194->67195, 68185->68189, 68105->68109, 68169->68173, 67144->67145,
     68121->68125, 66912->66913, 66920->66921, 66880->66881
     (all of the form x0 -> x0 + 2 x2 or x0 -> x0 + 2 x3 with lambda=1).

All found isomorphisms are re-verified over all 85 points of PG(3,4) here.
Union-find on the 36 orbits gives the F_4-isomorphism classes among the base changes.
Result: 25 F4-isomorphism classes (9 merged groups: one of size 4, eight of size 2;
16 singletons).  The F4 tangent profile takes only 24 values: the pair
{73248 (C15, aut 1), 73250 (C25, aut 1)} has the same F4 tangent profile but is NOT
F4-isomorphic (exhaustive frame search over all 303,600 ordered 4-tuples of its
25 F4-points) -- so the tangent profile is NOT a complete invariant over F4.

Writes output/f4_isomorphism_classes.json.
"""
import itertools
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f4_isom_search as FS  # noqa: E402

OUT = os.path.join(HERE, "output")


def Tmat(i, j, c):
    M = [[1 if a == b else 0 for b in range(4)] for a in range(4)]
    M[i][j] = c
    return M


TRANSVECTIONS = [
    (67194, 67195, Tmat(0, 3, 2)),
    (68185, 68189, Tmat(0, 2, 2)),
    (68105, 68109, Tmat(0, 2, 2)),
    (68169, 68173, Tmat(0, 2, 2)),
    (67144, 67145, Tmat(0, 3, 2)),
    (68121, 68125, Tmat(0, 2, 2)),
    (66912, 66913, Tmat(0, 3, 2)),
    (66920, 66921, Tmat(0, 3, 2)),
    (66880, 66881, Tmat(0, 3, 2)),
]


def verify_iso(S, T, M):
    """T(Mx) = lam S(x) for all 85 points; returns lam or None."""
    tr = FS.transform(T, M)
    lam = FS.proportional_ok(tr, S)
    if lam is None:
        return None
    for p in FS.PTS:
        y = FS.norm(FS.mat_apply(M, p))
        if FS.Fval(T, y) != FS.MUL[lam][FS.Fval(S, p)]:
            return None
    return lam


class DSU:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[ra] = rb


def main():
    with open(os.path.join(OUT, "f4_base_change_geometry.json"), encoding="utf-8") as fh:
        geo = json.load(fh)
    geo_rows = {r["rep"]: r for r in geo["rows"]}
    reps = sorted(geo_rows)
    assert len(reps) == 36
    idx = {r: i for i, r in enumerate(reps)}
    dsu = DSU(36)

    verified = []
    for S, T, M in TRANSVECTIONS:
        lam = verify_iso(S, T, M)
        assert lam is not None, (S, T)
        dsu.union(idx[S], idx[T])
        verified.append({"from": S, "to": T, "M": M, "lambda": lam,
                         "method": "transvection x0 -> x0 + 2 xj"})
        print("iso", S, "->", T, "lambda", lam)

    # frame-search results (bigger pairs)
    search_files = {
        (66912, 66920): "f4_isom_66912_66920.json",
        (66882, 66891): "f4_isom_66882_66891.json",
        (73248, 73250): "f4_isom_73248_73250.json",
    }
    searches = {}
    for pair, fn in search_files.items():
        with open(os.path.join(OUT, fn), encoding="utf-8") as fh:
            d = json.load(fh)
        searches["%d-%d" % pair] = d
        if d["found"]:
            lam = verify_iso(pair[0], pair[1], d["M"])
            assert lam is not None and lam == d["lambda"], pair
            dsu.union(idx[pair[0]], idx[pair[1]])
            verified.append({"from": pair[0], "to": pair[1], "M": d["M"],
                             "lambda": lam, "method": "frame search (exhaustive)"})
            print("iso", pair, "lambda", lam, "search seconds", d["seconds"])
        else:
            print("NOT iso", pair, "search seconds", d["seconds"],
                  "n_q_tuples", d["n_q_tuples"])

    # classes
    groups = defaultdict(list)
    for r in reps:
        groups[dsu.find(idx[r])].append(r)
    classes = []
    for root, members in sorted(groups.items(), key=lambda kv: min(kv[1])):
        ms = sorted(members)
        first = geo_rows[ms[0]]
        classes.append({
            "members": ms,
            "n_members": len(ms),
            "classes_f2": [geo_rows[m]["class_f2"] for m in ms],
            "aut_f2": [geo_rows[m]["aut_f2"] for m in ms],
            "square_class_f4": first["square_class_f4"],
            "f4_tangent_profile": first["tangent_profile_f4"],
            "n_points_f4": first["n_points_f4"],
            "n_lines_f4": first["n_lines_f4"],
            "n_eckardt_f4": first["n_eckardt_f4"],
            "merged": len(ms) > 1,
        })
    # profiles must be constant inside an F4 isomorphism class
    for c in classes:
        sigs = {tuple(tuple(x) for x in geo_rows[m]["tangent_profile_f4"])
                for m in c["members"]}
        assert len(sigs) == 1, c
    n_classes = len(classes)
    assert n_classes == 25, n_classes

    # profile groups and the unique unmerged collision
    prof_groups = defaultdict(list)
    for r in reps:
        prof_groups[tuple(tuple(x) for x in geo_rows[r]["tangent_profile_f4"])].append(r)
    prof_sizes = Counter(len(v) for v in prof_groups.values())
    assert len(prof_groups) == 24
    unmerged_collisions = []
    for v in prof_groups.values():
        if len(v) > 1:
            roots = {dsu.find(idx[r]) for r in v}
            if len(roots) > 1:
                unmerged_collisions.append(sorted(v))
    assert unmerged_collisions == [[73248, 73250]], unmerged_collisions

    # checks on the frame-search "not found" result: exhaustive?
    nf = searches["73248-73250"]
    exhaustive = (nf["found"] is False and nf.get("timeout") is False
                  and nf["n_q_tuples"] == 25 * 24 * 23 * 22)
    assert exhaustive

    merged_groups = [c for c in classes if c["merged"]]
    out = {
        "q_from": 2,
        "q_to": 4,
        "n_f2_orbits": 36,
        "n_f4_isomorphism_classes": n_classes,
        "n_merged_groups": len(merged_groups),
        "merged_groups": [
            {"members": c["members"], "classes_f2": c["classes_f2"],
             "aut_f2": c["aut_f2"]} for c in merged_groups],
        "n_singletons": sum(1 for c in classes if not c["merged"]),
        "n_f4_tangent_profiles": len(prof_groups),
        "f4_tangent_profile_group_size_histogram": {
            str(k): v for k, v in sorted(prof_sizes.items())},
        "unmerged_profile_collisions": unmerged_collisions,
        "f4_isomorphism_classes": classes,
        "isomorphisms": verified,
        "frame_search_results": searches,
        "checks": {
            "all_found_isomorphisms_verified_all_85_points": True,
            "all_36_orbits_covered": sum(c["n_members"] for c in classes) == 36,
            "f2_subclass_within_same_square_class": all(
                len({geo_rows[m]["square_class_f4"] for m in c["members"]}) == 1
                for c in classes),
            "profile_constant_inside_each_f4_class": True,
            "25_f4_classes_vs_24_profiles": n_classes == 25 and len(prof_groups) == 24,
            "unique_unmerged_profile_collision_is_73248_73250":
                unmerged_collisions == [[73248, 73250]],
            "frame_search_73248_73250_exhaustive": exhaustive,
        },
        "summary": (
            "The 36 F2-isomorphism classes base-change to 25 F4-isomorphism classes: "
            "9 merged groups (one 4-fold: 66912,66913,66920,66921; eight 2-fold) and "
            "16 singletons. The F4 tangent profile has only 24 distinct values: "
            "73248 (C15, aut 1) and 73250 (C25, aut 1) have the same F4 tangent "
            "profile but are NOT F4-isomorphic (exhaustive search). C16 and C17 "
            "merge into the Fermat class (explicit transvection x0->x0+2x3)."
        ),
    }
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("n F4 iso classes:", n_classes, "merged groups:", len(merged_groups),
          "profiles:", len(prof_groups), "unmerged collisions:", unmerged_collisions)
    for c in merged_groups:
        print("  merged:", c["members"], c["classes_f2"], "aut", c["aut_f2"])
    return out


if __name__ == "__main__":
    main()
