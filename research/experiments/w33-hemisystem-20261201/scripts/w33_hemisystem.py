"""Exact-'t' solver: point sets meeting every line of a GQ in exactly t points.

For W(3,3) this decides the s = 2 ceiling: a set of 20 points meeting every line
in exactly 2 points (a hemisystem).  The same code run with t = 1 and t = 3
re-decides the ovoid question from both sides (a t=1 set would be an ovoid of 10
points, a t=3 set of 30 points would have a blocking complement of 10 points).

The solver is a depth-first search with unit propagation on the line counts:
  * a line with count > t fails;
  * a line with count + (unknown points) < t fails;
  * a line with count == t forces its unknown points to 0;
  * a line with count + (unknown points) == t forces its unknown points to 1.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

P = 3


def build_sp4():
    def vadd(a, b):
        return tuple((x + y) % P for x, y in zip(a, b))

    def smul(c, a):
        return tuple((c * x) % P for x in a)

    def B(u, v):
        return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P

    def canon(v):
        for x in v:
            if x % P:
                inv = pow(x, -1, P)
                return tuple((inv * y) % P for y in v)
        raise ValueError

    vecs = [
        (a, b, c, d)
        for a in range(P)
        for b in range(P)
        for c in range(P)
        for d in range(P)
        if (a, b, c, d) != (0, 0, 0, 0)
    ]
    points = sorted({canon(v) for v in vecs})
    pidx = {p: k for k, p in enumerate(points)}
    lines = set()
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            if B(points[i], points[j]) != 0:
                continue
            lines.add(
                frozenset(
                    canon(vadd(smul(a, points[i]), smul(b, points[j])))
                    for a in range(P)
                    for b in range(P)
                    if (a, b) != (0, 0)
                )
            )
    line_idx = [frozenset(pidx[p] for p in L) for L in lines]
    return points, sorted(line_idx, key=sorted)


def solve_exact_t(npoints: int, lines: list[frozenset[int]], t: int, limit: int = 10000):
    """All point sets meeting every line in exactly t points."""
    nlines = len(lines)
    lines = [tuple(sorted(L)) for L in lines]
    through: list[list[int]] = [[] for _ in range(npoints)]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)

    solutions: list[tuple[int, ...]] = []
    nodes = 0

    def propagate(state: list[int], cnt: list[int]) -> bool:
        changed = True
        while changed:
            changed = False
            for li, L in enumerate(lines):
                c = cnt[li]
                unknown = [p for p in L if state[p] < 0]
                if c > t or c + len(unknown) < t:
                    return False
                if c == t and unknown:
                    for p in unknown:
                        state[p] = 0
                    changed = True
                elif c + len(unknown) == t and unknown:
                    for p in unknown:
                        state[p] = 1
                        for lj in through[p]:
                            cnt[lj] += 1
                    changed = True
        return True

    def rec(state: list[int], cnt: list[int]) -> None:
        nonlocal nodes
        nodes += 1
        if not propagate(state, cnt):
            return
        # check consistency of forced assignments (they are applied in place)
        for li, L in enumerate(lines):
            if cnt[li] > t:
                return
            if cnt[li] + sum(1 for p in L if state[p] < 0) < t:
                return
        # pick the most constrained unsatisfied line
        best = None
        bestfree = None
        for li, L in enumerate(lines):
            if cnt[li] == t:
                continue
            free = [p for p in L if state[p] < 0]
            if not free:
                return
            if bestfree is None or len(free) < len(bestfree):
                best, bestfree = li, free
        if best is None:
            solutions.append(tuple(p for p in range(npoints) if state[p] == 1))
            return
        need = t - cnt[best]
        import itertools

        for combo in itertools.combinations(bestfree, need):
            new_state = state[:]
            new_cnt = cnt[:]
            for p in combo:
                new_state[p] = 1
                for lj in through[p]:
                    new_cnt[lj] += 1
            rec(new_state, new_cnt)
            if len(solutions) >= limit:
                return

    rec([-1] * npoints, [0] * nlines)
    return solutions, nodes


def main() -> None:
    points, lines = build_sp4()
    print("board: points", len(points), "lines", len(lines),
          "line size", sorted({len(L) for L in lines}))
    result = {
        "board": {
            "points": len(points),
            "lines": len(lines),
            "line_size": sorted({len(L) for L in lines}),
        },
        "exact_t": {},
    }
    for t in (1, 2, 3):
        sols, nodes = solve_exact_t(len(points), lines, t)
        result["exact_t"][str(t)] = {
            "count": len(sols),
            "expected_size": len(points) * t // 4 if t * len(points) % 4 == 0 else None,
            "solutions": [list(s) for s in sols],
            "nodes": nodes,
        }
        sizes = {len(s) for s in sols}
        print(f"t={t}: {len(sols)} solutions, sizes {sizes}, nodes {nodes}")

    hemis = result["exact_t"]["2"]["solutions"]
    if hemis:
        S = set(hemis[0])
        hist = {k: 0 for k in range(5)}
        for L in lines:
            hist[len(S & set(L))] += 1
        result["hemisystem_check"] = {
            "first_hemisystem_size": len(S),
            "line_intersection_histogram": hist,
        }
        print("hemisystem size", len(S), "line histogram", hist)

    (OUT / "w33_hemisystem.json").write_text(
        json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("wrote", OUT / "w33_hemisystem.json")


if __name__ == "__main__":
    main()
