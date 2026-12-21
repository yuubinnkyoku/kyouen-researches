"""W(3,7) = GQ(7,7) board: points = 1-dim subspaces of F_7^4,
lines = totally isotropic 2-spaces for B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 7).

Exact integer arithmetic only.  Writes board.json next to this file.

Point indexing: normalise each vector so its first non-zero coordinate is 1,
then sort the 400 normalised 4-tuples lexicographically; index = position.
Line indexing: the 400 frozensets of point indices, each sorted ascending,
then the list of lines sorted lexicographically.
"""
import itertools
import json
import os

Q = 7
DIM = 4


def canon(v):
    """Canonical representative of a 1-dim subspace over F_7."""
    for c in v:
        c %= Q
        if c:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    return None


def bilin(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build():
    # ---- points ----
    pts = set()
    for v in itertools.product(range(Q), repeat=DIM):
        c = canon(v)
        if c is not None:
            pts.add(c)
    points = sorted(pts)
    assert len(points) == 400, len(points)
    idx = {p: i for i, p in enumerate(points)}

    # ---- lines: totally isotropic 2-spaces ----
    seen = set()
    for i, j in itertools.combinations(range(400), 2):
        u, v = points[i], points[j]
        if bilin(u, v) != 0:
            continue
        span = set()
        for a in range(Q):
            for b in range(Q):
                if a == 0 and b == 0:
                    continue
                w = canon(tuple((a * u[k] + b * v[k]) % Q for k in range(DIM)))
                span.add(idx[w])
        assert len(span) == Q + 1, len(span)
        # total isotropy of all pairs in the span
        sl = sorted(span)
        for a, b in itertools.combinations(sl, 2):
            assert bilin(points[a], points[b]) == 0, (a, b)
        seen.add(frozenset(span))
    lines = sorted(sorted(s) for s in seen)
    return points, lines


def verify(points, lines):
    assert len(points) == 400
    assert len(lines) == 400
    assert len({frozenset(L) for L in lines}) == 400
    for L in lines:
        assert len(L) == 8 and len(set(L)) == 8
    deg = [0] * 400
    for L in lines:
        for p in L:
            deg[p] += 1
    assert deg == [8] * 400, sorted(set(deg))
    pair = {}
    for li, L in enumerate(lines):
        for a, b in itertools.combinations(L, 2):
            key = (a, b)
            assert key not in pair, key
            pair[key] = li
    # exact identity N N^T = A + 8 I, i.e. two points share at most one line
    assert len(pair) == 400 * 28, len(pair)
    return {
        "points": 400,
        "lines": 400,
        "points_per_line": sorted({len(L) for L in lines}),
        "lines_per_point": sorted(set(deg)),
        "distinct_lines": 400,
        "collinear_pairs": len(pair),
        "expected_collinear_pairs": 400 * 28,
    }


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    pts, lns = build()
    info = verify(pts, lns)
    out = {"board": info, "points": [list(p) for p in pts], "lines": lns}
    with open(os.path.join(here, "board.json"), "w") as f:
        json.dump(out, f)
    print(json.dumps(info, indent=2))
    print("wrote board.json")
