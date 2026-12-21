"""Self-contained model of W(3,q), prime q, for the partial-ovoid (cap) number.

Points of W(3,q) are the 1-dimensional subspaces of F_q^4 -- that is, all of
PG(3,q), since the symplectic form B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2
vanishes on every vector (alternating).  Two distinct points are COLLINEAR in
W(3,q) exactly when B(x,y) = 0: the isotropic lines are the 2-spaces on which B
vanishes, and a 2-space <x,y> is totally isotropic iff B(x,y) = 0.

A PARTIAL OVOID (CAP) is a set of points no two of which are collinear, i.e. a
set with B(x,y) != 0 for all distinct pairs.  It is equivalently a set meeting
every line in at most one point.  mu(q) denotes its maximum size.

By the W(3,q) <-> Q(4,q) duality, a partial ovoid of W(3,q) is the same thing
as a PARTIAL SPREAD of Q(4,q): points of W correspond to lines of Q(4,q) and
collinearity corresponds to concurrence.  So mu(q) is also the maximum number
of pairwise skew lines in Q(4,q).

This module deliberately builds the lines independently of the bilinear form:
lines are enumerated as the (q+1)-point sets {<x,y>} with B(x,y) = 0 over all
pairs.  That gives a check that does not reuse the clique formulation.
"""


def normalize(v, q):
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def points(q):
    out = {}
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    v = (a, b, c, d)
                    if not any(v):
                        continue
                    out[normalize(v, q)] = None
    return sorted(out)


def B(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def lines(q, pts=None):
    """Isotropic lines as sorted tuples of point indices, built from pairs."""
    if pts is None:
        pts = points(q)
    idx = {p: i for i, p in enumerate(pts)}
    found = {}
    for i, x in enumerate(pts):
        for j in range(i + 1, len(pts)):
            y = pts[j]
            if B(x, y, q):
                continue
            sphere = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    z = tuple((a * x[k] + b * y[k]) % q for k in range(4))
                    sphere.add(idx[normalize(z, q)])
            if len(sphere) == q + 1:
                found[tuple(sorted(sphere))] = None
    return sorted(found)


def is_cap_pairwise(chosen, q, pts=None):
    """True iff B != 0 for every pair of distinct points of `chosen`."""
    if pts is None:
        pts = points(q)
    sel = [pts[i] if isinstance(i, int) else tuple(i) for i in chosen]
    for i in range(len(sel)):
        for j in range(i + 1, len(sel)):
            if B(sel[i], sel[j], q) == 0:
                return False
    return True


def line_histogram(chosen, q, pts=None, lns=None):
    """How many lines meet the set in 0, 1, 2, ... points."""
    if pts is None:
        pts = points(q)
    if lns is None:
        lns = lines(q, pts)
    idx = {p: i for i, p in enumerate(pts)}
    sel = {idx[tuple(p)] if not isinstance(p, int) else p for p in chosen}
    hist = {}
    for L in lns:
        k = sum(1 for v in L if v in sel)
        hist[k] = hist.get(k, 0) + 1
    return {str(k): hist[k] for k in sorted(hist)}


def check(q, chosen):
    """Independent statement check: pairwise B != 0 AND every line <= 1 point."""
    pts = points(q)
    lns = lines(q, pts)
    return {
        "q": q,
        "size": len(chosen),
        "pairwise_non_orthogonal": is_cap_pairwise(chosen, q, pts),
        "line_histogram": line_histogram(chosen, q, pts, lns),
        "num_points": len(pts),
        "num_lines": len(lns),
    }


if __name__ == "__main__":
    import json
    import sys

    q = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    pts = points(q)
    lns = lines(q, pts)
    print(json.dumps({"q": q, "points": len(pts), "lines": len(lns),
                      "expected": (q + 1) * (q * q + 1)}))
