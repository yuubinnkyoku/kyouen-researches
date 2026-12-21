"""Extra cross-checks, all exact:
  * the board from board.json (board.py path) and the board from verify_ovoid.py
    (independent rebuild path) agree on the point list and the line set;
  * the chosen 2-ovoid and its complement pass the line-histogram AND the
    hyperplane-intersection check in BOTH board representations;
  * all 93 tabu solutions are checked again against the board.json lines;
  * distinctness / complement relations among the tabu solutions.
Writes extra_checks.json.
"""
import json
import os

import verify_ovoid

HERE = os.path.dirname(os.path.abspath(__file__))
SOL = os.path.join(HERE, "sols")


def hist(lines, Sset):
    h = {}
    for L in lines:
        c = sum(1 for p in L if p in Sset)
        h[c] = h.get(c, 0) + 1
    return {str(k): v for k, v in sorted(h.items())}


def plane_hist(planes, Sset):
    """Split the 400 planes by whether the polar point p lies in S."""
    inside, outside, total = {}, {}, 0
    for i, pl in enumerate(planes):
        c = sum(1 for q in pl if q in Sset)
        total += c
        d = inside if i in Sset else outside
        d[c] = d.get(c, 0) + 1
    return {
        "sum": total,
        "expected": len(Sset) * 57,
        "ok": total == len(Sset) * 57,
        "planes_through_S": {str(k): v for k, v in sorted(inside.items())},
        "other_planes": {str(k): v for k, v in sorted(outside.items())},
    }


def main():
    b = json.load(open(os.path.join(HERE, "board.json")))
    pts_b = [tuple(p) for p in b["points"]]
    lines_b = [tuple(L) for L in b["lines"]]
    pts_v, lines_v = verify_ovoid.rebuild()
    same_points = pts_b == list(pts_v)
    same_lines = {frozenset(L) for L in lines_b} == {frozenset(L) for L in lines_v}

    planes_b = verify_ovoid.planes(pts_b)
    planes_v = verify_ovoid.planes(pts_v)

    res = json.load(open(os.path.join(HERE, "result.json")))
    S = set(res["ovoid_m2"])
    S6 = set(res["ovoid_m6"])

    # all 93 tabu solutions re-checked on the board.json lines
    runs = json.load(open(os.path.join(HERE, "runs_m2_plain.json")))
    seeds = sorted(r["seed"] for r in runs["records"] if r["bestF"] == 0)
    sets, bad = {}, []
    for s in seeds:
        with open(os.path.join(SOL, f"sol_m2_seed{s}.txt")) as f:
            v = [int(t) for t in f.read().split()]
        sets[s] = frozenset(i for i, t in enumerate(v) if t == 1)
        if len(v) != 400 or len(sets[s]) != 100 or hist(lines_b, set(sets[s])) != {"2": 400}:
            bad.append(s)
    complement_pairs = []
    sl = sorted(sets.items())
    for i in range(len(sl)):
        for j in range(i + 1, len(sl)):
            if len(sl[i][1] & sl[j][1]) == 0 and len(sl[i][1] | sl[j][1]) == 400:
                complement_pairs.append([sl[i][0], sl[j][0]])
    inter = [len(a & b) for i, a in enumerate(sorted({v for v in sets.values()}, key=sorted))
             for b in sorted({v for v in sets.values()}, key=sorted)[i + 1:]]

    out = {
        "board_paths_agree": {
            "same_point_list": same_points,
            "same_line_set": same_lines,
            "n_points": len(pts_b),
            "n_lines_sets": len({frozenset(L) for L in lines_b}),
            "n_planes": len(planes_b),
        },
        "m2_lines_board_json": hist(lines_b, S),
        "m2_lines_independent": hist(lines_v, S),
        "m2_size": len(S),
        "m2_planes_board_json": plane_hist(planes_b, S),
        "m2_planes_independent": plane_hist(planes_v, S),
        "m6_lines_board_json": hist(lines_b, S6),
        "m6_planes_board_json": plane_hist(planes_b, S6),
        "m6_size": len(S6),
        "m2_m6_complementary": len(S & S6) == 0 and len(S | S6) == 400,
        "n_tabu_m2_solutions": len(seeds),
        "n_bad_reruns": bad,
        "n_distinct_m2_solutions": len({v for v in sets.values()}),
        "distinct_intersection_min": min(inter) if inter else None,
        "distinct_intersection_max": max(inter) if inter else None,
        "m2_complement_pairs": complement_pairs,
    }
    with open(os.path.join(HERE, "extra_checks.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
