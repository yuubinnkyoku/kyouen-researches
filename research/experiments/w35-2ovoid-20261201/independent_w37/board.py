"""W(3,7) = GQ(7,7) board construction.

Points: 1-dim subspaces of F_7^4, alternating form
    B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod 7)
Lines: totally isotropic 2-spaces (each with q+1 = 8 points).

Everything is exact integer arithmetic.  No git commands, writes only inside
this directory (caller decides).
"""
import itertools
import json
import os

Q = 7
N = 4


def canon(v):
    """Canonical representative of a 1-dim subspace: first nonzero entry == 1."""
    for c in v:
        c %= Q
        if c:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    return None


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build():
    points = []
    for v in itertools.product(range(Q), repeat=N):
        c = canon(v)
        if c is not None and c not in points:
            points.append(c)
    points.sort()
    idx = {p: i for i, p in enumerate(points)}
    assert len(points) == 400, len(points)

    # totally isotropic 2-spaces = spans of isotropic pairs
    spans = set()
    for i, j in itertools.combinations(range(len(points)), 2):
        if B(points[i], points[j]) == 0:
            s = frozenset([i, j])
            # closure under the line: all points of the span
            u, v = points[i], points[j]
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    span.add(idx[canon(tuple((a * u[k] + b * v[k]) % Q for k in range(N)))])
            assert len(span) == Q + 1
            spans.add(frozenset(span))
    lines = sorted(sorted(s) for s in spans)
    return points, lines


def verify(points, lines):
    assert len(points) == 400
    assert len(lines) == 400
    for L in lines:
        assert len(L) == 8, len(L)
        assert len(set(L)) == 8
    deg = [0] * 400
    for L in lines:
        for p in L:
            deg[p] += 1
    assert set(deg) == {8}, sorted(set(deg))
    # distinct lines, valid isotropic lines
    assert len({frozenset(L) for L in lines}) == 400
    # every pair of distinct points lies on at most one line
    pair = {}
    for li, L in enumerate(lines):
        for a, b in itertools.combinations(L, 2):
            key = (a, b) if a < b else (b, a)
            assert key not in pair, key
            pair[key] = li
    return {
        "points": len(points),
        "lines": len(lines),
        "points_per_line": sorted({len(L) for L in lines}),
        "lines_per_point": sorted(set(deg)),
        "pairs_covered": len(pair),
        "collinear_pairs": len(pair),
    }


if __name__ == "__main__":
    pts, lns = build()
    info = verify(pts, lns)
    print(json.dumps(info, indent=2))
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "board.json"), "w") as f:
        json.dump({"points": pts, "lines": lns}, f)
    print("saved board.json")
