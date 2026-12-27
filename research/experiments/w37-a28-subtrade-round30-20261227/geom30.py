"""Clean-room W(3,7) line-side geometry, written from the quadratic-form definition.

We do NOT import the tracked solver.  Points are canonical projective vectors
in PG(3,7), the symplectic form is
    B(x,y) = x0*y2 - x2*y0 + x1*y3 - x3*y1  (mod 7),
and an isotropic line is a projective line all of whose points are mutually
orthogonal.  The returned line order is the same canonical order used by the
tracked wplane.build(7): points sorted lexicographically as canonical tuples,
lines sorted by their sorted point-index tuples.  equality_with_tracked()
cross-checks that claim against the tracked geometry source.
"""
import itertools
import sys
import os

Q = 7


def canon(v, q=Q):
    v = [int(c) % q for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, q)
            return tuple((x * inv) % q for x in v)
    return None


def symp(x, y, q=Q):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def build(q=Q):
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4)} - {None})
    n = len(pts)
    assert n == (q + 1) * (q * q + 1) == 400
    pidx = {p: i for i, p in enumerate(pts)}
    # B is alternating: B(x,x)=0, so every projective point is isotropic.
    for p in pts:
        assert symp(p, p, q) == 0
    perp = [[j for j, y in enumerate(pts) if symp(pts[i], y, q) == 0] for i in range(n)]
    assert all(len(p) == q * q + q + 1 == 57 for p in perp)
    assert all((j in perp[i]) == (i in perp[j]) for i in range(n) for j in range(n))

    line_sets = set()
    for i in range(n):
        xi = pts[i]
        for j in perp[i]:
            if j <= i:
                continue
            xj = pts[j]
            L = set()
            for s in range(q):
                for t in range(q):
                    if s == 0 and t == 0:
                        continue
                    L.add(pidx[canon([(s * a + t * b) % q for a, b in zip(xi, xj)], q)])
            # the span of two orthogonal vectors is totally isotropic
            for a in L:
                for b in L:
                    assert symp(pts[a], pts[b], q) == 0
            assert len(L) == q + 1 == 8
            line_sets.add(frozenset(L))
    lines = sorted((tuple(sorted(L)) for L in line_sets), key=lambda t: list(t))
    assert len(lines) == (q + 1) * (q * q + 1) == 400
    assert len(set(lines)) == 400
    through = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)
    assert all(len(t) == q + 1 == 8 for t in through)
    for p in range(n):
        covered = set()
        for li in through[p]:
            others = set(lines[li]) - {p}
            assert not (covered & others)
            covered |= others
        assert covered == set(perp[p]) - {p}
    # distinct lines meet in 0 or 1 point
    for a in range(400):
        for b in range(a + 1, 400):
            assert len(set(lines[a]) & set(lines[b])) <= 1
    return {"pts": pts, "lines": lines, "through": through, "perp": perp}


def equality_with_tracked(geo, verbose=False):
    """Compare our clean-room geometry with tracked wplane.build(7)."""
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    sys.path.insert(0, os.path.join(root, "research", "experiments",
                                   "w37-3ovoid-plane-20261205"))
    import wplane
    w = wplane.build(7)
    out = {
        "points_equal": [list(p) for p in geo["pts"]] == [list(p) for p in w["pts"]],
        "lines_equal": [list(L) for L in geo["lines"]] == [list(L) for L in w["iso_lines"]],
        "through_equal": geo["through"] == w["lines_through"],
        "perp_equal": geo["perp"] == w["perp"],
    }
    if verbose:
        print("clean-room vs tracked wplane:", out)
    return out


if __name__ == "__main__":
    import json
    import time
    t = time.time()
    geo = build()
    eq = equality_with_tracked(geo, verbose=True)
    assert all(eq.values())
    import hashlib
    h = hashlib.sha256(json.dumps({"lines": [list(L) for L in geo["lines"]],
                                   "through": geo["through"]}).encode()).hexdigest()
    out = {"n_points": len(geo["pts"]), "n_lines": len(geo["lines"]),
           "line_sizes": sorted({len(L) for L in geo["lines"]}),
           "lines_per_point": sorted({len(t) for t in geo["through"]}),
           "tracked_equality": eq, "geometry_sha256": h,
           "seconds": round(time.time() - t, 3)}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "out_geometry.json"), "w"), indent=1)
