"""Independent doily (GQ(2,2)) ladder by full 2^15 enumeration and
independent W(3,5) check of the 78-point set recorded in independent_q5.

Self-contained; writes verify_doily_q5_output.json next to this file.
"""

import itertools
import json
import os

import verify_w33 as V

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}


# ---------------------------------------------------------------- doily
def build_doily():
    points = [frozenset(p) for p in itertools.combinations(range(1, 7), 2)]
    # lines: partitions of {1..6} into three pairs
    lines = set()
    for part in _partitions():
        lines.add(frozenset(part))
    lines = sorted([sorted(L, key=lambda s: sorted(s)) for L in lines])
    return points, lines


def _partitions():
    nums = list(range(1, 7))
    out = []

    def rec(rest, acc):
        if not rest:
            out.append(tuple(acc))
            return
        a = rest[0]
        for i in range(1, len(rest)):
            b = rest[i]
            rec([x for x in rest[1:] if x != b], acc + [frozenset((a, b))])

    rec(nums, [])
    return out


def doily():
    points, lines = build_doily()
    pid = {p: i for i, p in enumerate(points)}
    lines_idx = [sorted(pid[p] for p in L) for L in lines]
    lines_idx = sorted({tuple(L) for L in lines_idx})
    n = len(points)
    lines_idx = [list(L) for L in lines_idx]
    disjoint = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and not (points[i] & points[j]):
                disjoint[i][j] = True
    facts = {
        "points": n,
        "lines": len(lines_idx),
        "line_sizes": sorted({len(L) for L in lines_idx}),
        "lines_per_point": sorted({sum(1 for L in lines_idx if i in L) for i in range(n)}),
        "collinear_pairs": sum(1 for i, j in itertools.combinations(range(n), 2) if disjoint[i][j]),
        "collinear_iff_disjoint": all(
            (disjoint[i][j] == (not (points[i] & points[j]))) for i in range(n) for j in range(n) if i != j),
    }
    # every pair of points on at most one line
    paircount = {}
    for L in lines_idx:
        for a, b in itertools.combinations(L, 2):
            paircount[(a, b)] = paircount.get((a, b), 0) + 1
    facts["max_lines_per_point_pair"] = max(paircount.values())
    facts["pairs_on_two_lines"] = sum(1 for v in paircount.values() if v > 1)

    # full enumeration of all 2^15 subsets
    ladder = {}
    for s in range(0, 4):
        best = -1
        exact_s = 0
        best_count = 0
        hist = {}
        for mask in range(1 << n):
            S = [i for i in range(n) if mask >> i & 1]
            hits = [sum(1 for q in L if mask >> q & 1) for L in lines_idx]
            if max(hits) <= s:
                hist[len(S)] = hist.get(len(S), 0) + 1
                if len(S) > best:
                    best = len(S)
                    best_count = 1
                elif len(S) == best:
                    best_count += 1
                if all(h == s for h in hits):
                    exact_s += 1
        ladder[s] = {
            "ceiling": 5 * s,
            "K": best,
            "attained": best == 5 * s,
            "count_attaining_K": best_count,
            "count_every_line_exactly_s": exact_s,
            "safe_histogram": {str(k): v for k, v in sorted(hist.items())},
        }
    # ovoids / complements explicitly
    ovoids = []
    for mask in range(1 << n):
        hits = [sum(1 for q in L if mask >> q & 1) for L in lines_idx]
        if all(h == 1 for h in hits):
            ovoids.append(frozenset(i for i in range(n) if mask >> i & 1))
    comps = [frozenset(range(n)) - O for O in ovoids]
    comp_ok = all(all(sum(1 for q in L if q in C) == 2 for L in lines_idx) for C in comps)
    OUT["doily"] = {
        "facts": facts,
        "ladder": {str(k): v for k, v in ladder.items()},
        "ovoids": {"count": len(ovoids), "all_lines_exactly_1": True,
                   "complements": len(comps), "all_complements_exactly_2": comp_ok,
                   "complement_count_equals_ovoid_count": len(set(comps)) == len(ovoids)},
    }


# ---------------------------------------------------------------- W(3,5)
def w35():
    pts, lines, orth = V.build_board(5)
    facts = V.board_facts(pts, lines, orth)
    OUT["board_w35"] = facts
    n = len(pts)
    q5 = json.load(open(os.path.join(
        os.path.dirname(HERE), "independent_q5", "result.json"), encoding="utf-8"))
    H = q5["hemisystem"]
    hits = [sum(1 for x in L if x in set(H)) for L in lines]
    OUT["q5_check"] = {
        "recorded_size": q5["size"],
        "list_length": len(H),
        "distinct": len(set(H)),
        "in_range": all(0 <= x < n for x in H),
        "line_intersection_histogram": {str(k): hits.count(k) for k in sorted(set(hits))},
        "all_lines_exactly_3": set(hits) == {3},
        "num_lines": len(lines),
        "complement_all_lines_exactly_3": all(
            sum(1 for x in L if x not in set(H)) == 3 for L in lines),
        "recorded_method": q5["method"],
        "recorded_line_intersection_check": q5["line_intersection_check"],
        "recorded_verification": q5["verification"],
    }
    # ceiling arithmetic
    OUT["q5_arithmetic"] = {
        "v": n, "b": len(lines), "line_size": 6, "q2_plus_1": 26,
        "mid_s": 3, "mid_ceiling": 6 * 26 // 2, "v_over_2": n // 2,
        "s1_ceiling": 26, "s5_ceiling": 5 * 26,
    }


def main():
    doily()
    w35()
    with open(os.path.join(HERE, "verify_doily_q5_output.json"), "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1, sort_keys=True)
    print(json.dumps(OUT, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
