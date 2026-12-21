"""INDEPENDENT verification, part 1 (Q1, Q2, Q3-hypothesis) for W(3,5).

Fresh code; reads only the board txt (156 156 / 156 lines of 6 ids).
Nothing from any other agent's script is imported or copied.

Q1  build one spread by greedy exact cover (MRV), check disjointness + cover,
    and check that between any two spread classes the collinearity relation is
    a perfect matching (bijection, degree exactly 1).
Q2  exhaustive enumeration of ALL spreads (exact covers of the 156 points by
    lines); exact total, and per-line number of spreads containing that line.
    Two independent search orders are run and must agree (count + multiset).
Q3  hypothesis: every line lies in some spread.

Writes spreads.json next to this file.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOARD = (HERE.parent.parent / "w35-close-k1-tau-20261201" / "independent_tau"
         / "board.txt")
V, B, Q = 156, 156, 5


def load_board(path=BOARD):
    txt = path.read_text(encoding="utf-8").split()
    v, b = int(txt[0]), int(txt[1])
    assert (v, b) == (V, B), (v, b)
    nums = list(map(int, txt[2:]))
    assert len(nums) == 6 * B, len(nums)
    lines = [tuple(sorted(nums[6 * i:6 * i + 6])) for i in range(B)]
    return lines


def basics(lines):
    out = {}
    assert all(len(set(L)) == 6 for L in lines)
    out["all_lines_have_6_distinct_points"] = True
    per_pt = [0] * V
    for L in lines:
        for p in L:
            per_pt[p] += 1
    out["lines_per_point_values"] = sorted(set(per_pt))
    out["points_covered"] = sum(1 for c in per_pt if c)
    pairs = set()
    for L in lines:
        for i in range(6):
            for j in range(i + 1, 6):
                pr = (L[i], L[j])
                assert pr not in pairs, ("two lines share a pair", pr)
                pairs.add(pr)
    out["pairs_on_lines"] = len(pairs)
    assert out["lines_per_point_values"] == [6] and out["points_covered"] == V
    assert len(pairs) == B * 15 == 2340
    pt_lines = [[] for _ in range(V)]
    for li, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(li)
    # adjacency
    adj = [set() for _ in range(V)]
    for L in lines:
        for p in L:
            adj[p].update(x for x in L if x != p)
    out["degree_values"] = sorted({len(a) for a in adj})
    out["srg_ok"] = None
    bad = 0
    for u in range(V):
        au = adj[u]
        for w in range(u + 1, V):
            common = len(au & adj[w])
            want = 4 if w in au else 6
            if common != want:
                bad += 1
    out["srg_ok"] = (bad == 0)
    out["srg_bad_pairs"] = bad
    return pt_lines, adj, out


def greedy_spread(lines, pt_lines):
    """Greedy exact cover: always extend the uncovered point with the fewest
    still-available lines (MRV); take the first such line."""
    covered = set()
    chosen = []
    while len(covered) < V:
        best = None
        for p in range(V):
            if p in covered:
                continue
            avail = [li for li in pt_lines[p]
                     if all(q not in covered for q in lines[li])]
            if best is None or len(avail) < len(best[1]):
                best = (p, avail)
                if len(avail) == 1:
                    break
        p, avail = best
        if not avail:
            raise RuntimeError("greedy stuck at point %d" % p)
        li = min(avail)
        chosen.append(li)
        covered.update(lines[li])
    return chosen


def enumerate_spreads(lines, pt_lines, order="mrv"):
    """Exhaustive: all exact covers of the 156 points by 156 lines."""
    masks = [sum(1 << p for p in L) for L in lines]
    full = (1 << V) - 1
    per_line = [0] * B
    total = 0
    spreads = []
    t0 = time.time()

    def dfs(covered, chosen):
        nonlocal total
        if covered == full:
            total += 1
            spreads.append(tuple(chosen))
            for li in chosen:
                per_line[li] += 1
            return
        # choose uncovered point with fewest available lines
        best_p, best_avail = -1, None
        for p in range(V):
            if (covered >> p) & 1:
                continue
            if order == "lex":
                avail = [li for li in pt_lines[p] if not (masks[li] & covered)]
                best_p, best_avail = p, avail
                break
            avail = []
            for li in pt_lines[p]:
                if not (masks[li] & covered):
                    avail.append(li)
                    if best_avail is not None and len(avail) >= len(best_avail):
                        break
            if best_avail is None or len(avail) < len(best_avail):
                best_p, best_avail = p, avail
                if len(avail) <= 1:
                    break
        if not best_avail:
            return
        for li in best_avail:
            chosen.append(li)
            dfs(covered | masks[li], chosen)
            chosen.pop()

    dfs(0, [])
    return total, per_line, spreads, time.time() - t0


def main():
    res = {"board": str(BOARD)}
    lines = load_board()
    pt_lines, adj, base = basics(lines)
    res["basics"] = base
    print("basics:", json.dumps(base))

    # ---------------- Q1 ----------------
    sp = greedy_spread(lines, pt_lines)
    cov = [0] * V
    for li in sp:
        for p in lines[li]:
            cov[p] += 1
    q1 = {
        "num_lines": len(sp),
        "all_points_covered_once": all(c == 1 for c in cov),
        "pairwise_disjoint": all(c <= 1 for c in cov),
        "points_covered": sum(1 for c in cov if c),
        "spread_lines": sorted(sp),
    }
    # Q1(b) perfect matchings between classes
    classes = [set(lines[li]) for li in sp]
    bad_pairs = 0
    degrees_seen = set()
    for i in range(len(classes)):
        for j in range(len(classes)):
            if i == j:
                continue
            img = {}
            deg_i = set()
            for p in classes[i]:
                nb = [q for q in classes[j] if q in adj[p]]
                deg_i.add(len(nb))
                if len(nb) == 1:
                    img[p] = nb[0]
            degrees_seen.update(deg_i)
            ok = (deg_i == {1}) and (len(set(img.values())) == len(classes[j]))
            if not ok:
                bad_pairs += 1
    q1["pairwise_degrees_seen"] = sorted(degrees_seen)
    q1["bad_class_pairs"] = bad_pairs
    q1["relation_between_classes_is_perfect_matching"] = (bad_pairs == 0)
    res["q1_spread_structure"] = q1
    print("Q1:", json.dumps(q1)[:300])

    # ---------------- Q2 ----------------
    total, per_line, spreads, dt = enumerate_spreads(lines, pt_lines, "mrv")
    print("Q2 enumeration (MRV): total=%d  %.2fs" % (total, dt))
    total2, per_line2, _, dt2 = enumerate_spreads(lines, pt_lines, "lex")
    print("Q2 enumeration (lex): total=%d  %.2fs" % (total2, dt2))
    assert total == total2, (total, total2)
    assert per_line == per_line2
    assert len(set(spreads)) == total, "duplicate spread in enumeration"
    q2 = {
        "total_spreads": total,
        "cross_check_lex_total": total2,
        "distinct_spreads_found": len(set(spreads)),
        "spreads_per_line_values": sorted(set(per_line)),
        "spreads_per_line_min": min(per_line),
        "spreads_per_line_max": max(per_line),
        "per_line_counts": per_line,
        "sum_per_line": sum(per_line),
        "sum_per_line_over_26": sum(per_line) / 26,
        "seconds_mrv": round(dt, 3),
        "seconds_lex": round(dt2, 3),
        "all_26_line_subsets_are_spreads": all(
            len(set(S)) == 26 and len({p for li in S for p in lines[li]}) == V
            for S in spreads),
    }
    assert q2["sum_per_line"] == 26 * total
    res["q2_spread_enumeration"] = q2
    print("Q2:", {k: v for k, v in q2.items() if k != "per_line_counts"})

    # ---------------- Q3 hypothesis ----------------
    holes = [li for li, c in enumerate(per_line) if c == 0]
    res["q3_every_line_in_some_spread"] = {
        "lines_with_zero_spreads": holes,
        "num_lines_with_zero_spreads": len(holes),
        "every_line_in_some_spread": len(holes) == 0,
        "min_spreads_per_line": min(per_line),
    }
    print("Q3:", res["q3_every_line_in_some_spread"])

    (HERE / "spreads.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("wrote spreads.json")


if __name__ == "__main__":
    main()
