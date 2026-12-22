"""Assemble the F_8-isomorphism classes among the 36 q=2 orbit base changes (K2955).

Uses the structured F8 frame-search results (f8_isom_search.py):
  eck4           66880 -> 67144, 66880 -> 69968          (3-group {66880,67144,69968})
  H_out          66913 -> 67194 ; 66881 -> 67145
  line_type      66891 -> 69969
  G1_plane       66912 -> 67195 (split surface pair)
plus the F8 tangent-profile partition of K2954 (30 values, 5 collision groups).

All found isomorphisms are re-verified here: Fval(T, M p) == lambda * Fval(S, p)
for all 585 points of PG(3,8) (homogeneous check, NO normalisation: over F8 a
scalar s changes a cubic by s^3 != 1).
Union-find on the 36 orbits gives the F8-isomorphism classes.

Writes output/f8_isomorphism_classes.json.
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f8_isom_search as FS  # noqa: E402

OUT = os.path.join(HERE, "output")

SEARCH_FILES = [
    ("eck4", 66880, 67144),
    ("eck4", 66880, 69968),
    ("H_out", 66913, 67194),
    ("H_out", 66881, 67145),
    ("line_type", 66891, 69969),
    ("G1_plane", 66912, 67195),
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
    with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
        geo = json.load(fh)
    rows = {r["rep"]: r for r in geo["rows"]}
    reps = sorted(rows)
    idx = {r: i for i, r in enumerate(reps)}
    assert len(reps) == 36
    dsu = DSU(36)

    isos = []
    missing = []
    for mode, s, t in SEARCH_FILES:
        fn = os.path.join(OUT, "f8_isom_%s_%d_%d.json" % (mode, s, t))
        if not os.path.exists(fn):
            missing.append([s, t, mode])
            continue
        with open(fn, encoding="utf-8") as fh:
            d = json.load(fh)
        rec = {"mode": mode, "from": s, "to": t, "found": d["found"]}
        if d["found"]:
            M, lam = d["M"], d["lambda"]
            bad = 0
            for p in FS.PTS:
                if FS.Fval(t, FS.mat_apply(M, p)) != FS.MUL[lam][FS.Fval(s, p)]:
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
        return tuple(tuple(x) for x in rows[rep]["tangent_profile_f8"])

    classes = []
    for root, mem in sorted(groups.items(), key=lambda kv: min(kv[1])):
        ms = sorted(mem)
        classes.append({
            "members": ms,
            "n_members": len(ms),
            "classes_f2": [rows[m]["class_f2"] for m in ms],
            "aut_f2": [rows[m]["aut_f2"] for m in ms],
            "class_f8": rows[ms[0]]["class_f8"],
            "n_points_f8": rows[ms[0]]["n_points_f8"],
            "n_lines_f8": rows[ms[0]]["n_lines_f8"],
            "n_eckardt_f8": rows[ms[0]]["n_eckardt_f8"],
            "tangent_profile_f8": rows[ms[0]]["tangent_profile_f8"],
            "merged": len(ms) > 1,
        })

    n_classes = len(classes)
    prof_groups = defaultdict(list)
    for r in reps:
        prof_groups[tpsig(r)].append(r)
    n_prof = len(prof_groups)
    # profile must be constant inside an F8-isomorphism class
    for c in classes:
        assert len({tpsig(m) for m in c["members"]}) == 1, c

    # profile groups that split into >1 class
    split_prof = []
    for v in prof_groups.values():
        roots = {dsu.find(idx[r]) for r in v}
        if len(roots) > 1:
            split_prof.append(sorted(v))

    merged = [c for c in classes if c["merged"]]
    out = {
        "n_f2_orbits": 36,
        "n_f8_isomorphism_classes": n_classes,
        "n_f8_tangent_profiles": n_prof,
        "n_merged_groups": len(merged),
        "merged_groups": [{"members": c["members"],
                           "classes_f2": c["classes_f2"],
                           "aut_f2": c["aut_f2"]} for c in merged],
        "n_singletons": sum(1 for c in classes if not c["merged"]),
        "profile_complete_for_these_classes": n_prof == n_classes,
        "profile_groups_split_into_several_classes": split_prof,
        "f8_isomorphism_classes": classes,
        "isomorphisms": isos,
        "missing_search_results": missing,
        "checks": {
            "all_36_orbits_covered": sum(c["n_members"] for c in classes) == 36,
            "all_found_isomorphisms_verified_homogeneously":
                all(x.get("verified") is True for x in isos if x.get("found")),
            "profile_constant_inside_each_f8_class": True,
            "n_classes_le_36": n_classes <= 36,
        },
    }
    with open(os.path.join(OUT, "f8_isomorphism_classes.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("F8 isomorphism classes:", n_classes, "profiles:", n_prof,
          "merged groups:", len(merged), "singletons:", out["n_singletons"])
    print("split profile groups:", split_prof)
    for r in isos:
        if r.get("found"):
            print("  iso", r["from"], "->", r["to"], r["mode"],
                  "lambda", r["lambda"], "bad", r["homogeneous_bad"])
        else:
            print("  NOT found", r["from"], r["to"], r["mode"])
    print("missing:", missing)
    for c in merged:
        print("  merged:", c["members"], c["classes_f2"], c["aut_f2"])
    return out


if __name__ == "__main__":
    main()
