"""Construct a 27-point blocking set of W(3,5) with the concurrent-double-lines pattern.

Pattern (forced by the pair-counting identity when a 27-set exists):
  * all six doubled lines are concurrent at a point x* not in C;
  * C = (2 points from each line through x*, x* excluded) union (15 pairwise
    non-collinear points off the union U of the six lines).
All 156 lines are then met: 6 doubled, 60 single through the 12 on-U points,
90 single through the 15 off-U points (disjoint), 6+60+90 = 156.

This script searches for such a completion and verifies the result from scratch.
"""
from __future__ import annotations

import itertools
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
board = json.loads((HERE / "board.json").read_text(encoding="utf-8"))
lines = [tuple(L) for L in board["lines"]]
NP = 156


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    # point 0 as x* (Sp(4,5) is transitive on points)
    xstar = 0
    through = [li for li, L in enumerate(lines) if xstar in L]
    assert len(through) == 6, through
    U = set()
    for li in through:
        U.update(lines[li])
    U.discard(xstar)
    assert len(U) == 30
    coll = [set() for _ in range(NP)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b:
                    coll[a].add(b)

    for trial in range(200000):
        chosen = []
        for li in through:
            cand = [p for p in lines[li] if p != xstar]
            chosen += rng.sample(cand, 2)
        C = set(chosen)
        assert len(C) == 12
        forbidden = set(C)
        for p in C:
            forbidden |= coll[p]
        # candidate off-U points, not collinear with any on-U point
        avail = [p for p in range(NP) if p not in forbidden and p not in U]
        # greedy / randomized independent set of size 15 among avail
        order = avail[:]
        rng.shuffle(order)
        independent = []
        blocked = set()
        for p in order:
            if p in blocked:
                continue
            independent.append(p)
            if len(independent) == 15:
                break
            blocked |= coll[p]
        if len(independent) < 15:
            continue
        S = sorted(C | set(independent))
        hist = {}
        for L in lines:
            k = len(set(S) & set(L))
            hist[k] = hist.get(k, 0) + 1
        if set(hist) == {1, 2} and hist.get(2) == 6 and hist.get(1) == 150:
            pairs = sum(1 for a, b in itertools.combinations(S, 2) if b in coll[a])
            out = {
                "found": True, "trial": trial, "xstar": xstar,
                "onU_pairs": sorted(C), "offU": sorted(independent),
                "blocking_set": S, "line_histogram": {str(k): v for k, v in sorted(hist.items())},
                "collinear_pairs": pairs,
                "doubled_lines": through,
            }
            (HERE / "witness27.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
            print(json.dumps({k: v for k, v in out.items() if k != "blocking_set"}, indent=1))
            print("S =", S)
            return 0
    print("no pattern found in trials")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
