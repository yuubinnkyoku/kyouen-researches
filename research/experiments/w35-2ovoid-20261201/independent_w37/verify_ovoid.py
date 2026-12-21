"""Independent verifier for a claimed 4-ovoid of W(3,7).

Rebuilds the board from scratch (own code path, not board.json) and checks the
candidate set exactly.  Usage:  python verify_ovoid.py sol_1.txt
"""
import itertools
import json
import os
import sys

Q = 7


def canon(v):
    for c in v:
        c %= Q
        if c:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    return None


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build():
    points = sorted({c for c in (canon(v) for v in itertools.product(range(Q), repeat=4))
                     if c is not None})
    idx = {p: i for i, p in enumerate(points)}
    spans = set()
    for i, j in itertools.combinations(range(len(points)), 2):
        if B(points[i], points[j]) == 0:
            u, v = points[i], points[j]
            spans.add(frozenset(idx[canon(tuple((a * u[k] + b * v[k]) % Q for k in range(4)))]
                                for a in range(Q) for b in range(Q) if (a, b) != (0, 0)))
    lines = sorted(sorted(s) for s in spans)
    return points, lines


def main(path):
    points, lines = build()
    assert len(points) == 400 and len(lines) == 400
    flags = [int(x) for x in open(path).read().split()]
    assert len(flags) == 400, len(flags)
    assert set(flags) <= {0, 1}
    S = [i for i, f in enumerate(flags) if f == 1]
    hist = {}
    for L in lines:
        k = sum(flags[p] for p in L)
        hist[k] = hist.get(k, 0) + 1
    ok = (len(S) == 200 and hist == {4: 400})
    print(json.dumps({
        "size": len(S),
        "lines": len(lines),
        "points_per_line": sorted({len(L) for L in lines}),
        "lines_per_point": sorted({sum(1 for L in lines if p in L) for p in range(400)}),
        "line_histogram": {str(k): v for k, v in sorted(hist.items())},
        "is_4_ovoid": ok,
        "sorted_members": S,
    }, indent=1))
    print("VERIFIED 4-ovoid:", ok)
    return S, lines, hist


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "sol_1.txt"))
