"""Find a spread of W(3,7) (50 pairwise disjoint lines covering all 400 points)
by randomised backtracking, and write the line indices to spread.txt."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import board as B

HERE = Path(__file__).resolve().parent


def find_spread(n, lines, rng_seed=1):
    # exact cover: cover all points with lines
    point_lines = B.point_lines(n, lines)
    line_pts = [tuple(L) for L in lines]
    covered = [False] * n
    chosen = []

    def free(L):
        return all(not covered[p] for p in line_pts[L])

    def rec(remaining):
        if remaining == 0:
            return True
        # pick uncovered point with fewest free lines through it
        best_p, best_c = -1, 10 ** 9
        for p in range(n):
            if covered[p]:
                continue
            cand = [L for L in point_lines[p] if free(L)]
            if len(cand) < best_c:
                best_c, best_p = len(cand), p
                if best_c == 0:
                    return False
        for L in point_lines[best_p]:
            if not free(L):
                continue
            for p in line_pts[L]:
                covered[p] = True
            chosen.append(L)
            if rec(remaining - 1):
                return True
            chosen.pop()
            for p in line_pts[L]:
                covered[p] = False
        return False

    if rec(n // (len(lines[0]))):
        return list(chosen)
    return None


def main():
    n, lines, _ = B.load_board(HERE / "w37_board.txt")
    sp = find_spread(n, lines)
    if sp is None:
        print("no spread found")
        return 1
    pts = set()
    for L in sp:
        for p in lines[L]:
            assert p not in pts, "spread lines overlap"
            pts.add(p)
    assert len(pts) == n and len(sp) == 50
    (HERE / "spread.txt").write_text("\n".join(str(L) for L in sp) + "\n")
    print("spread lines:", len(sp), "points covered:", len(pts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
