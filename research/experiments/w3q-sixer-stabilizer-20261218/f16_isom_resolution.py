"""Resolve the last F16 candidate pair and assemble the final F16-isomorphism
classes (K2962).

K2957 left 23 F16-isomorphism classes and one open candidate pair:
the two classes [66880,66881] and [66882,66891] (4 orbits: F4 classes
{66880,66881} and {66882,66891}).  Round 13: `f16_pair_isom_search.py` found an
explicit F16-isomorphism 66880 -> 66882 (lambda=10, candidate 9 of the
structured search).  Verified homogeneously over all 4369 points.

After merging these two classes: **22 F16-isomorphism classes**.
Then the F16 two-point tangent invariant (22 values, K2956) is a complete
invariant on these 36 classes, while the F16 tangent profile (21 values) is
NOT complete: the only classes sharing a profile value are {73248} and
{73250} (separated by the two-point invariant).

Writes output/f16_isomorphism_classes_final.json.
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f16_base_change_geometry as G16  # noqa: E402
import f16_pair_isom_search as F16S  # noqa: E402

OUT = os.path.join(HERE, "output")


def main():
    with open(os.path.join(OUT, "f16_isomorphism_classes.json"), encoding="utf-8") as fh:
        k2957 = json.load(fh)
    with open(os.path.join(OUT, "f16_base_change_geometry.json"), encoding="utf-8") as fh:
        geo = json.load(fh)
    with open(os.path.join(OUT, "f16_isom_search_66880_66882.json"), encoding="utf-8") as fh:
        srch = json.load(fh)
    rows = {r["rep"]: r for r in geo["rows"]}
    reps = sorted(rows)

    res = srch["result"]
    M, lam = res["M"], res["lambda"]

    # verify the isomorphism homogeneously over all 4369 points of PG(3,16)
    bad = 0
    for p in G16.PTS:
        if G16.Fval(66882, F16S.matvec(M, p)) != G16.MUL[lam][G16.Fval(66880, p)]:
            bad += 1
    invertible = F16S.mat_inv(M) is not None
    xs = [p for p in G16.PTS if G16.Fval(66880, p) == 0]
    images = {G16.norm(F16S.matvec(M, p)) for p in xs}
    bij = len(images) == len(xs) == 369 and all(
        G16.Fval(66882, y) == 0 for y in images)

    # new partition: merge the two classes containing 66880 and 66882
    classes = [sorted(c["members"]) for c in k2957["f16_isomorphism_classes"]]
    ca = next(c for c in classes if 66880 in c)
    cb = next(c for c in classes if 66882 in c)
    assert ca == [66880, 66881] and cb == [66882, 66891]
    if bad == 0 and invertible and bij:
        classes = [c for c in classes if c not in (ca, cb)]
        classes.append(sorted(ca + cb))
    classes.sort(key=lambda c: c[0])
    assert len(classes) == 22
    assert sum(len(c) for c in classes) == 36

    def tpsig(r):
        return tuple(tuple(x) for x in rows[r]["tangent_profile_f16"])

    def twosig(r):
        return tuple(sorted((int(k), v) for k, v in rows[r]["two_point_profile_f16"].items()))

    assert all(len({tpsig(r) for r in c}) == 1 for c in classes)
    assert all(len({twosig(r) for r in c}) == 1 for c in classes)
    prof_groups = defaultdict(list)
    two_groups = defaultdict(list)
    for c in classes:
        prof_groups[tpsig(c[0])].append(c)
        two_groups[twosig(c[0])].append(c)

    prof_split = [sorted([c for c in v]) for v in prof_groups.values() if len(v) > 1]
    two_split = [sorted([c for c in v]) for v in two_groups.values() if len(v) > 1]

    merged = [c for c in classes if len(c) > 1]
    out = {
        "q_from": 2,
        "q_to": 16,
        "n_f2_orbits": 36,
        "n_f16_isomorphism_classes": len(classes),
        "isomorphism_classes": classes,
        "n_merged_groups": len(merged),
        "n_singletons": sum(1 for c in classes if len(c) == 1),
        "merged_groups": merged,
        "n_f16_tangent_profiles": len(prof_groups),
        "n_f16_two_point_values": len(two_groups),
        "tangent_profile_complete": len(prof_groups) == len(classes),
        "two_point_complete": len(two_groups) == len(classes),
        "profile_collision_classes": prof_split,
        "two_point_collision_classes": two_split,
        "isomorphism": {
            "from": 66880,
            "to": 66882,
            "lambda": lam,
            "M": M,
            "c2": res["c2"],
            "r1": res["r1"],
            "r2": res["r2"],
            "Q": res["Q"],
            "candidate_index": res["tested"],
            "homogeneous_bad": bad,
            "invertible": invertible,
            "bijection_on_xf16": bij,
            "verified": (bad == 0 and invertible and bij),
        },
        "checks": {
            "all_36_orbits_covered": sum(len(c) for c in classes) == 36,
            "22_classes_exactly": len(classes) == 22,
            "merged_pair_is_f4_class_union": [66880, 66881, 66882, 66891] in classes,
            "isomorphism_verified": (bad == 0 and invertible and bij),
            "two_point_values_22_complete": len(two_groups) == 22 == len(classes),
            "tangent_profile_21_not_complete": len(prof_groups) == 21,
            "profile_collision_is_73248_73250":
                prof_split == [[[73248], [73250]]],
        },
    }
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F16 classes:", len(classes), "merged groups:", len(merged),
          "singletons:", out["n_singletons"])
    print("profiles:", len(prof_groups), "two-point:", len(two_groups))
    print("profile collision classes:", prof_split)
    print("two-point collision classes:", two_split)
    print("isomorphism verified:", out["isomorphism"]["verified"])
    print("merged:", merged)
    return out


if __name__ == "__main__":
    main()
