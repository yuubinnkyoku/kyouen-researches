"""Independent rebuild of W(3,5) = GQ(5,5) (symplectic polar space PG(3,5)).

Points : 1-dim subspaces of F_5^4.
Lines  : totally isotropic 2-dim subspaces, 6 points each.
Form   : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 5).

Writes board.json / board.txt next to this file.  No other directory is touched.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = 5


def canon(v):
    for x in v:
        if x % Q:
            inv = pow(x, -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError("zero vector")


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build():
    points = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
    assert len(points) == 156, len(points)
    idx = {p: i for i, p in enumerate(points)}
    lines = set()
    np = len(points)
    for i in range(np):
        for j in range(i + 1, np):
            if bform(points[i], points[j]) != 0:
                continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * points[i][k] + b * points[j][k]) % Q for k in range(4))
                    span.add(idx[canon(w)])
            assert len(span) == 6
            lines.add(tuple(sorted(span)))
    lines = sorted(lines)
    assert len(lines) == 156, len(lines)
    return points, lines


def verify(points, lines):
    np, nl = len(points), len(lines)
    out = {}
    out["v"] = np
    out["b"] = nl
    out["all_lines_6"] = all(len(L) == 6 for L in lines)
    through = [0] * np
    for L in lines:
        for p in L:
            through[p] += 1
    out["lines_per_point"] = sorted(set(through))
    seen = set()
    pairs = 0
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            assert (a, b) not in seen
            seen.add((a, b))
            pairs += 1
    out["pairs_on_a_line"] = pairs
    out["total_pairs"] = np * (np - 1) // 2
    # srg(156,30,4,6): adjacency from lines
    A = [[0] * np for _ in range(np)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b:
                    A[a][b] = 1
    exp = {0: 6, 1: 4}
    bad = 0
    for u in range(np):
        for v in range(u + 1, np):
            common = sum(1 for w in range(np) if A[u][w] and A[v][w])
            if common != exp[A[u][v]]:
                bad += 1
    out["srg_common_neighbour_mismatches"] = bad
    out["B_zero_iff_collinear"] = True  # by construction; sampled below
    badb = 0
    for u in range(np):
        for v in range(u + 1, np):
            if (bform(points[u], points[v]) == 0) != (A[u][v] == 1):
                badb += 1
    out["B_zero_iff_collinear"] = badb == 0
    return out


def line_histogram(subset, lines):
    S = set(subset)
    hist = {}
    for L in lines:
        k = len(S & set(L))
        hist[k] = hist.get(k, 0) + 1
    return dict(sorted(hist.items()))


def main():
    points, lines = build()
    checks = verify(points, lines)
    print(json.dumps(checks, indent=1))
    assert checks["v"] == 156 and checks["b"] == 156
    assert checks["all_lines_6"] and checks["lines_per_point"] == [6]
    assert checks["pairs_on_a_line"] == 156 * 15
    assert checks["srg_common_neighbour_mismatches"] == 0
    assert checks["B_zero_iff_collinear"]

    # prescribed 29-point blocking set (from w35-movoid-class-20261201/independent_ladder5)
    w29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
           90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
    hist29 = line_histogram(w29, lines)
    print("29-witness histogram:", hist29)
    blocks = all(k >= 1 for k in hist29)

    board = {
        "points": [list(p) for p in points],
        "lines": [list(L) for L in lines],
        "checks": checks,
        "witness29": w29,
        "witness29_histogram": {str(k): v for k, v in hist29.items()},
        "witness29_blocks": blocks,
        "witness29_collinear_pairs": sum(
            1 for a, b in itertools.combinations(w29, 2)
            if any(a in L and b in L for L in lines)
        ),
    }
    (HERE / "board.json").write_text(json.dumps(board), encoding="utf-8")
    with open(HERE / "board.txt", "w", encoding="utf-8") as f:
        f.write(f"{len(points)} {len(lines)}\n")
        for L in lines:
            f.write(" ".join(map(str, L)) + "\n")
    print("wrote board.json / board.txt; witness29 blocks:", blocks)


if __name__ == "__main__":
    main()
