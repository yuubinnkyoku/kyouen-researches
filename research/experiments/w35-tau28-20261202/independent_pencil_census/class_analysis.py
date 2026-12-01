r"""Characterise the two classes of 29-point sets found by the pencil census.

Class A: line histogram {1:145, 2:5, 3:5, 4:1}, E = 26 collinear pairs, multiplicity 1.
Class B: line histogram {1:150, 4:6},       E = 36 collinear pairs, multiplicity 6.

For class B we check whether the six 4-fold lines are concurrent, whether the concurrency
point is in the set, and what the six producing collinear pairs look like.
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from pencil_geometry import Board, bits, mask_of  # noqa: E402


def main():
    bd = Board()
    data = json.loads((HERE / "census_sets.json").read_text(encoding="utf-8"))
    recs = data["sets"]
    cls = collections.defaultdict(list)
    for r in recs:
        h = tuple(sorted((int(k), v) for k, v in r["line_histogram"].items()))
        cls[h].append(r)
    print("classes:")
    for h, rs in cls.items():
        print("  ", h, "count", len(rs), "E", rs[0]["E_collinear_pairs"],
              "mult", rs[0]["multiplicity_triples"])

    heavy_hist = (1, 150), (4, 6)
    B = cls.get(((1, 150), (4, 6)), [])
    out = {"classes": []}
    for h, rs in sorted(cls.items(), key=lambda kv: -len(kv[1])):
        out["classes"].append({
            "line_histogram": {str(k): v for k, v in h},
            "n_sets": len(rs),
            "E": rs[0]["E_collinear_pairs"],
            "multiplicity": rs[0]["multiplicity_triples"],
        })

    if B:
        conc = collections.Counter()
        point_in = collections.Counter()
        outside_union = collections.Counter()
        pair_shapes = collections.Counter()
        pair_common_point = collections.Counter()
        n_heavy_lines = collections.Counter()
        centre_is_concurrency = collections.Counter()
        partner_lines = collections.Counter()
        per_concurrency_point = collections.Counter()
        for r in B:
            S = mask_of(r["points"])
            heavy = [m for m in bd.line_masks if (S & m).bit_count() == 4]
            n_heavy_lines[len(heavy)] += 1
            inter = (1 << 156) - 1
            for m in heavy:
                inter &= m
            conc[inter.bit_count()] += 1
            if inter.bit_count() == 1:
                p = bits(inter)[0]
                point_in[bool((S >> p) & 1)] += 1
                per_concurrency_point[p] += 1
            union = 0
            for m in heavy:
                union |= m
            outside_union[(S & ~union).bit_count()] += 1
            ps = [(q // 156, q % 156) for q in r["pairs"]]
            deg = collections.Counter()
            for x, y in ps:
                deg[x] += 1
                deg[y] += 1
            pair_shapes[(len(ps), tuple(sorted(deg.values())))] += 1
            pair_common_point[max(deg.values())] += 1
            centre = max(deg, key=lambda v: deg[v])
            centre_is_concurrency[centre == p] += 1
            partners = 0
            for x, y in ps:
                z = y if x == centre else x
                partners |= 1 << z
            partner_lines[
                sum(1 for m in bd.lines_through[centre] if m & partners)
            ] += 1
        print("class B: heavy-line concurrency sizes:", dict(conc))
        print("class B: concurrency point in S:", dict(point_in))
        print("class B: |S outside union of heavy lines|:", dict(outside_union))
        print("class B: pair shapes (n_pairs, pair degrees):", dict(pair_shapes))
        print("class B: pair-star centre == concurrency point:", dict(centre_is_concurrency))
        print("class B: #lines through the star centre meeting the 6 partners:",
              dict(partner_lines))
        print("class B: distinct concurrency points:", len(per_concurrency_point),
              "sets per point:", sorted(set(per_concurrency_point.values())))
        out["class_B"] = {
            "n_sets": len(B),
            "heavy_lines_per_set": dict(n_heavy_lines),
            "common_intersection_size_of_heavy_lines": {str(k): v for k, v in conc.items()},
            "concurrency_point_in_set": {str(k): v for k, v in point_in.items()},
            "n_points_of_S_outside_union_of_heavy_lines": {
                str(k): v for k, v in outside_union.items()
            },
            "pair_shape_histogram": {str(k): v for k, v in pair_shapes.items()},
            "pair_star_centre_equals_concurrency_point": {
                str(k): v for k, v in centre_is_concurrency.items()
            },
            "n_lines_through_star_centre_meeting_the_6_partners": {
                str(k): v for k, v in partner_lines.items()
            },
            "n_distinct_concurrency_points": len(per_concurrency_point),
            "sets_per_concurrency_point": sorted(set(per_concurrency_point.values())),
            "concurrency_point_distribution": {
                str(k): v for k, v in sorted(per_concurrency_point.items())
            },
        }

    # which class holds the sibling run's 29-witness?
    W = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
         90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
    wm = mask_of(W)
    for r in recs:
        if mask_of(r["points"]) == wm:
            print("sibling witness29 class:", r["line_histogram"], "E", r["E_collinear_pairs"],
                  "multiplicity", r["multiplicity_triples"], "pairs", r["n_pairs"])
            out["sibling_witness29"] = {
                "line_histogram": r["line_histogram"],
                "E": r["E_collinear_pairs"],
                "multiplicity": r["multiplicity_triples"],
                "n_pairs": r["n_pairs"],
                "pairs": r["pairs"],
            }
            break
    (HERE / "class_analysis.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("wrote class_analysis.json")


if __name__ == "__main__":
    main()
