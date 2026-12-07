"""Dual-model cross-check: maximum partial spread of Q(4,q).

W(3,q) and Q(4,q) are dual generalized quadrangles: points of W correspond to
lines of Q and "collinear in W" corresponds to "concurrent in Q".  Hence a
partial ovoid of W(3,q) is exactly a set of pairwise skew lines of Q(4,q), and
the two maxima must agree.

This module builds Q(4,q) in its own right -- the parabolic quadric

    Q(x) = x0^2 + x1*x2 + x3*x4 = 0   in PG(4,q),

with polar form beta(x,y) = 2*x0*y0 + x1*y2 + x2*y1 + x3*y4 + x4*y3 -- and
enumerates its lines as the pairs {x,y} of isotropic points with beta(x,y) = 0
(then Q vanishes on the whole 2-space, since the form is quadratic).  The
"skewness graph" has the lines as vertices and an edge for each disjoint pair;
a clique in it is a partial spread.

Nothing here reuses the W(3,q) code except the shared convention that points
are canonical representatives with the first nonzero coordinate equal to 1.
"""


def normalize(v, q):
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def qform(v, q):
    return (v[0] * v[0] + v[1] * v[2] + v[3] * v[4]) % q


def beta(x, y, q):
    return (2 * x[0] * y[0] + x[1] * y[2] + x[2] * y[1]
            + x[3] * y[4] + x[4] * y[3]) % q


def points(q):
    out = {}
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    for e in range(q):
                        v = (a, b, c, d, e)
                        if not any(v):
                            continue
                        w = normalize(v, q)
                        if qform(w, q) == 0:
                            out[w] = None
    return sorted(out)


def lines(q, pts=None):
    if pts is None:
        pts = points(q)
    idx = {p: i for i, p in enumerate(pts)}
    found = {}
    for i, x in enumerate(pts):
        for j in range(i + 1, len(pts)):
            y = pts[j]
            if beta(x, y, q):
                continue
            members = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    z = tuple((a * x[k] + b * y[k]) % q for k in range(5))
                    members.add(idx[normalize(z, q)])
            if len(members) == q + 1:
                found[tuple(sorted(members))] = None
    return sorted(found)


def skew_edges(lns):
    """Edges between disjoint lines."""
    edges = []
    for i in range(len(lns)):
        si = set(lns[i])
        for j in range(i + 1, len(lns)):
            if si.isdisjoint(lns[j]):
                edges.append((i, j))
    return edges


if __name__ == "__main__":
    import json
    import sys

    q = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    pts = points(q)
    lns = lines(q, pts)
    edges = skew_edges(lns)
    print(json.dumps({"q": q, "points": len(pts), "lines": len(lns),
                      "expected": (q + 1) * (q * q + 1), "skew_pairs": len(edges)}))
