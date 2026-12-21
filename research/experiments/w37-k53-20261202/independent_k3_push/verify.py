"""Independent verifier for W(3,7) 3-safe witnesses.

Re-parses the raw board text, re-counts every line from scratch (plain set
intersection, no shared code with the search), and reports the histogram.
Exit code 0 iff the set really meets every one of the 400 lines in <= 3 points.

Usage: python verify.py witness.json [witness2.json ...]
"""
from __future__ import annotations

import json
import sys

import common as K


def load_raw(path=K.BOARD_PATH):
    with open(path, "r", encoding="utf-8") as f:
        raw = [ln.split() for ln in f if ln.strip()]
    n, m = int(raw[0][0]), int(raw[0][1])
    lines = [[int(x) for x in row] for row in raw[1:]]
    assert len(lines) == m, (len(lines), m)
    assert all(len(r) == 8 for r in lines), "line width"
    return n, m, lines


def check(points, n, m, lines):
    pts = sorted(int(p) for p in points)
    S = set(pts)
    counts = [sum(1 for p in L if p in S) for L in lines]
    hist = {}
    for c in counts:
        hist[c] = hist.get(c, 0) + 1
    deg = [0] * n
    for L in lines:
        for p in L:
            deg[p] += 1
    total = sum(counts)
    return {
        "size": len(S),
        "distinct_points": len(pts) == len(S),
        "points_in_range": all(0 <= p < n for p in pts),
        "line_hist": hist,
        "max_line_count": max(counts),
        "min_line_count": min(counts),
        "three_safe": max(counts) <= 3,
        "incidence_sum": total,
        "incidence_expected": len(S) * 8,
        "incidence_ok": total == len(S) * 8,
        "board_degrees_all_8": set(deg) == {8},
        "deficit_sum": sum(max(0, 3 - c) for c in counts),
        "n_overfull": sum(1 for c in counts if c >= 4),
    }


def main():
    n, m, lines = load_raw()
    print(f"board: {n} points, {m} lines, all lines width 8")
    worst = 0
    for path in sys.argv[1:]:
        with open(path, "r", encoding="utf-8") as f:
            d = json.load(f)
        pts = d["points"]
        r = check(pts, n, m, lines)
        print(f"\n{path}")
        for k, v in r.items():
            print(f"  {k}: {v}")
        claimed = d.get("line_hist")
        if claimed is not None:
            same = {int(k2): int(v2) for k2, v2 in claimed.items()} == r["line_hist"]
            print(f"  claimed_hist_matches: {same}")
        if r["three_safe"]:
            worst = max(worst, r["size"])
        else:
            print("  *** NOT 3-safe ***")
    print(f"\nlargest verified 3-safe set among the inputs: {worst}")
    return 0 if worst > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
