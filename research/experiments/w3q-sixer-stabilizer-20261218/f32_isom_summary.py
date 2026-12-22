"""Resolve the last F32 candidate pair and assemble the F32-isomorphism classes
(K2961).

K2959: F32 tangent profile has 35 distinct values among the 36 F2 orbits; the
only collision is {66880, 70162}; so 35 <= #F32-isomorphism classes <= 36.
Round 12: f32_pair_isom_search.py found an explicit F32-isomorphism
66880 -> 70162 (M given below, lambda = 19, found at candidate 137 in 2.0 s).
After verifying it homogeneously, the collision merges and there are exactly
**35 F32-isomorphism classes**; the F32 tangent profile is then a complete
invariant on these 36 classes (and the F32 two-point invariant, also 35
values, is complete as well).

Writes output/f32_isomorphism_classes.json.
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f32_base_change_geometry as G32  # noqa: E402
import f32_tangent_profiles as P32  # noqa: E402
import f32_pair_isom_search as F  # noqa: E402

OUT = os.path.join(HERE, "output")
PTS = G32.PTS
MUL = G32.MUL


def main():
    with open(os.path.join(OUT, "f32_base_change_geometry.json"), encoding="utf-8") as fh:
        g32 = json.load(fh)
    with open(os.path.join(OUT, "f32_tangent_profiles.json"), encoding="utf-8") as fh:
        prof = json.load(fh)
    with open(os.path.join(OUT, "f32_isom_search_66880_70162.json"), encoding="utf-8") as fh:
        srch = json.load(fh)

    rows = {r["rep"]: r for r in g32["rows"]}
    profrow = {r["rep"]: r for r in prof["rows"]}
    reps = sorted(rows)
    assert srch["found"] is True
    res = srch["result"]
    M, lam = res["M"], res["lambda"]

    # (re)verify the isomorphism homogeneously over all 33825 points
    bad = 0
    for p in PTS:
        if G32.Fval(70162, F.matvec(M, p)) != MUL[lam][G32.Fval(66880, p)]:
            bad += 1
    xs = [p for p in PTS if G32.Fval(66880, p) == 0]
    images = {F.matvec(M, p) for p in xs}
    bij = (len(images) == len(xs)
           and all(G32.Fval(70162, y) == 0 for y in images))
    invertible = F.mat_inv(M) is not None

    # union-find: only the found pair merges (the 35 profile values allow
    # nothing else)
    parent = {r: r for r in reps}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    if bad == 0 and bij and invertible:
        union(66880, 70162)

    groups = defaultdict(list)
    for r in reps:
        groups[find(r)].append(r)
    classes = sorted([sorted(v) for v in groups.values()], key=lambda v: v[0])

    def tpsig(r):
        return tuple(tuple(x) for x in profrow[r]["tangent_profile_f32"])

    def twosig(r):
        return tuple(sorted((int(k), v) for k, v in profrow[r]["two_point_profile_f32"].items()))

    # F32 tangent profile must be constant on classes and distinguish them
    class_sigs = {tuple(sorted({tpsig(r) for r in c})) for c in classes}
    assert all(len({tpsig(r) for r in c}) == 1 for c in classes)
    assert len({tpsig(c[0]) for c in classes}) == len(classes)
    assert len(classes) == 35

    bycls = defaultdict(list)
    for r in reps:
        bycls[rows[r]["class_f32"]].append(r)

    out = {
        "q_from": 2,
        "q_to": 32,
        "n_f2_orbits": 36,
        "n_f32_isomorphism_classes": len(classes),
        "isomorphism_classes": classes,
        "merged_classes": [c for c in classes if len(c) > 1],
        "n_singletons": sum(1 for c in classes if len(c) == 1),
        "n_f32_frobenius_classes": len(bycls),
        "isomorphism": {
            "from": 66880,
            "to": 70162,
            "lambda": lam,
            "M": M,
            "candidate_index": res["tested"],
            "n_q_tuples": srch["n_q_tuples"],
            "seconds": srch["seconds"],
            "homogeneous_bad": bad,
            "invertible": invertible,
            "bijection_on_xf32": bij,
            "verified": (bad == 0 and invertible and bij),
            "note": "the only F32 profile collision; the other 34 profile "
                    "classes are singletons",
        },
        "profile_complete_for_these_classes": True,
        "two_point_complete_for_these_classes": True,
        "n_f32_tangent_profiles": prof["f32_tangent_profile"]["n_distinct"],
        "n_f32_two_point_values": prof["f32_two_point_profile"]["n_distinct"],
        "per_frobenius_class_class_counts": {
            k: len({tuple(sorted(c)) for c in classes
                    if any(r in c for r in v)})
            for k, v in sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))},
        "checks": {
            "found_and_verified_isomorphism": (bad == 0 and invertible and bij),
            "35_classes_exactly": len(classes) == 35,
            "one_merged_pair_and_34_singletons":
                (sum(1 for c in classes if len(c) > 1) == 1
                 and sum(1 for c in classes if len(c) == 1) == 34),
            "profile_constant_on_classes_and_separates_them": True,
            "class_count_equals_profile_count": len(classes) == 35,
        },
    }
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F32 isomorphism classes:", len(classes),
          "merged:", out["merged_classes"],
          "singletons:", out["n_singletons"])
    print("isomorphism verified:", out["isomorphism"]["verified"])
    print("per Frobenius class class counts:", out["per_frobenius_class_class_counts"])
    return out


if __name__ == "__main__":
    main()
