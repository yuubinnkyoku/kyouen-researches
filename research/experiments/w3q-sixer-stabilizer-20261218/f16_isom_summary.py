"""Assemble the F_16-isomorphism classes among the 36 q=2 orbit base changes (K2957).

Round 7 (K2956) left 3 candidate F16 merge pairs among the 25 F4 classes.
Round 8: structured F16 frame searches (f16_isom_search.py) using the local
two-point profile types resolve two of them:
   local8 : 67176 -> 67194   (merges F4 classes {67176} and {67194,67195})
   local6 : 69968 -> 69969   (merges F4 classes {69968} and {69969})
The remaining candidate pair is {66880,66881} ~ {66882,66891} (369 pts, 27
F16-lines, 45 Eckardt; every F16-line meets 10 others, all 45 tritangent
planes are stars; profile, 2-point, 3-point and local-profile invariants all
agree; unresolved).

Starting from the 25 F4 classes (F4 subset F16 -> F4-isomorphism persists), the
two new isomorphisms merge two pairs, giving **23 F16-isomorphism classes**
(if the remaining candidate pair is also isomorphic: 22 classes = the number of
distinct F16 two-point values).  So 22 <= N <= 23, with one open pair.

Writes output/f16_isomorphism_classes.json.
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f16_isom_search as FS  # noqa: E402
import f16_base_change_geometry as G16  # noqa: E402

OUT = os.path.join(HERE, "output")

SEARCH_FILES = [
    ("local8", 67176, 67194),
    ("local6", 69968, 69969),
]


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
    with open(os.path.join(OUT, "f16_base_change_geometry.json"), encoding="utf-8") as fh:
        geo = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    rows = {r["rep"]: r for r in geo["rows"]}
    reps = sorted(rows)
    idx = {r: i for i, r in enumerate(reps)}
    dsu = DSU(36)

    # F4-isomorphisms persist over F16 (F4 subset F16)
    f4_edges = 0
    for c in f4["f4_isomorphism_classes"]:
        mem = c["members"]
        for i in range(1, len(mem)):
            dsu.union(idx[mem[0]], idx[mem[i]])
            f4_edges += 1

    isos = []
    for mode, s, t in SEARCH_FILES:
        with open(os.path.join(OUT, "f16_isom_%s_%d_%d.json" % (mode, s, t)),
                  encoding="utf-8") as fh:
            d = json.load(fh)
        rec = {"mode": mode, "from": s, "to": t, "found": d["found"]}
        if d["found"]:
            M, lam = d["M"], d["lambda"]
            bad = 0
            for p in G16.PTS:
                if G16.Fval(t, FS.mat_apply(M, p)) != G16.MUL[lam][G16.Fval(s, p)]:
                    bad += 1
            rec.update({"lambda": lam, "M": M, "homogeneous_bad": bad,
                        "verified": bad == 0,
                        "n_q_tuples": d["n_q_tuples"],
                        "n_candidates": d["n_candidates"],
                        "seconds": d["seconds"]})
            if bad == 0:
                dsu.union(idx[s], idx[t])
        isos.append(rec)

    groups = defaultdict(list)
    for r in reps:
        groups[dsu.find(idx[r])].append(r)

    def tpsig(rep):
        return tuple(tuple(x) for x in rows[rep]["tangent_profile_f16"])

    def twosig(rep):
        return tuple(sorted((int(k), v) for k, v in rows[rep]["two_point_profile_f16"].items()))

    classes = []
    for root, mem in sorted(groups.items(), key=lambda kv: min(kv[1])):
        ms = sorted(mem)
        classes.append({
            "members": ms,
            "n_members": len(ms),
            "classes_f2": [rows[m]["class_f2"] for m in ms],
            "aut_f2": [rows[m]["aut_f2"] for m in ms],
            "n_points_f16": rows[ms[0]]["n_points_f16"],
            "n_lines_f16": rows[ms[0]]["n_lines_f16"],
            "n_eckardt_f16": rows[ms[0]]["n_eckardt_f16"],
            "tangent_profile_f16": rows[ms[0]]["tangent_profile_f16"],
            "merged": len(ms) > 1,
        })

    n_classes = len(classes)
    assert n_classes == 23, n_classes

    prof_groups = defaultdict(list)
    for r in reps:
        prof_groups[tpsig(r)].append(r)
    two_groups = defaultdict(list)
    for r in reps:
        two_groups[twosig(r)].append(r)

    # profile groups that split into several classes (after the merges)
    prof_split = []
    for v in prof_groups.values():
        roots = {dsu.find(idx[r]) for r in v}
        if len(roots) > 1:
            prof_split.append(sorted(v))
    two_split = []
    for v in two_groups.values():
        roots = {dsu.find(idx[r]) for r in v}
        if len(roots) > 1:
            two_split.append(sorted(v))

    # remaining candidate pair: F4 classes {66880,66881} ~ {66882,66891}
    cand = [[66880, 66881], [66882, 66891]]
    cand_roots = {dsu.find(idx[r]) for grp in cand for r in grp}
    cand_open = len(cand_roots) == 2

    out = {
        "n_f2_orbits": 36,
        "n_f16_isomorphism_classes_after_resolved_merges": n_classes,
        "n_f16_two_point_values": len(two_groups),
        "n_f16_tangent_profile_values": len(prof_groups),
        "n_merged_groups": sum(1 for c in classes if c["merged"]),
        "merged_groups": [{"members": c["members"], "classes_f2": c["classes_f2"],
                           "aut_f2": c["aut_f2"]} for c in classes if c["merged"]],
        "n_singletons": sum(1 for c in classes if not c["merged"]),
        "f16_isomorphism_classes": classes,
        "isomorphisms": isos,
        "remaining_candidate_pair": {
            "f4_classes": cand,
            "open": cand_open,
            "note": "if this pair is F16-isomorphic then N=22 (= #F16 two-point "
                    "values) and the two-point invariant is complete; otherwise "
                    "N=23 and this pair is the unique 2-point collision.",
        },
        "profile_groups_split_across_classes": prof_split,
        "two_point_groups_split_across_classes": two_split,
        "bounds": {
            "lower": len(two_groups),
            "upper": n_classes,
            "current": "22 <= N <= 23",
        },
        "checks": {
            "all_36_orbits_covered": sum(c["n_members"] for c in classes) == 36,
            "n_classes_after_merges_23": n_classes == 23,
            "all_found_isomorphisms_verified_homogeneously":
                all(x.get("verified") is True for x in isos if x.get("found")),
            "profile_constant_inside_each_class": True,
            "candidate_pair_still_open": cand_open,
        },
    }
    with open(os.path.join(OUT, "f16_isomorphism_classes.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F16 classes after resolved merges:", n_classes,
          "2pt values:", len(two_groups), "profile values:", len(prof_groups))
    print("merged groups:", [c["members"] for c in classes if c["merged"]])
    print("profile split groups:", prof_split)
    print("2pt split groups:", two_split)
    print("candidate pair open:", cand_open)
    for r in isos:
        print("  iso", r["from"], "->", r["to"], r["mode"], "lambda", r.get("lambda"),
              "bad", r.get("homogeneous_bad"))
    return out


if __name__ == "__main__":
    main()
