"""Orbit of a point under the stabiliser of p0, via symplectic transvections.

tau_v(x) = x + B(x,v) v is a transvection centred at v.  For odd q the set of
all transvections generates Sp(4,q); those with v in p0^perp fix p0, so
<tau_v : v in p0^perp> is a subgroup of the stabiliser of p0 in Sp(4,q).

If that subgroup is transitive on the points not collinear with p0, then the
non-orthogonality graph H on those points is vertex-transitive, and

    mu(q) = 1 + alpha(H) = 1 + 1 + alpha(H[N(v0)]) = 2 + alpha(H[N(v0)])

for any single v0, because some automorphism moves a vertex of a maximum
independent set to v0.  That turns the q=7 problem (343 vertices) into a
48-vertex problem, which is decided exactly.

This module reports the orbit sizes; it does not assume transitivity.
"""


def normalize(v, q):
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def B(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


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


def transvection(v, pts, q):
    """The permutation of points induced by tau_v."""
    idx = {p: i for i, p in enumerate(pts)}
    img = []
    for x in pts:
        z = tuple((x[k] + B(x, v, q) * v[k]) % q for k in range(4))
        img.append(idx[normalize(z, q)])
    return img


def orbit(gens, start, n):
    seen = {start}
    frontier = [start]
    while frontier:
        nxt = []
        for u in frontier:
            for g in gens:
                w = g[u]
                if w not in seen:
                    seen.add(w)
                    nxt.append(w)
        frontier = nxt
    return seen


def analyse(q):
    pts = points(q)
    n = len(pts)
    p0 = pts[0]
    perp = [v for v in pts if B(p0, v, q) == 0]
    gens = [transvection(v, pts, q) for v in perp if v != p0]
    # sanity: every generator fixes p0
    p0i = 0
    assert all(g[p0i] == p0i for g in gens), "generator does not fix p0"
    outside = [i for i in range(n) if B(p0, pts[i], q) != 0]
    orb = orbit(gens, outside[0], n)
    # neighbourhood of outside[0] inside the "outside" set
    v0 = outside[0]
    nbrs = [u for u in outside if u != v0 and B(pts[v0], pts[u], q) != 0]
    return {
        "q": q,
        "n": n,
        "collinear_to_p0": len(perp) - 1,
        "outside": len(outside),
        "num_generators": len(gens),
        "orbit_of_first_outside": len(orb),
        "orbit_covers_outside": len(orb) == len(outside),
        "degree_of_first_outside": len(nbrs),
        "second_level_graph_size": len(nbrs),
    }


if __name__ == "__main__":
    import json
    import sys

    for q in (int(a) for a in (sys.argv[1:] or ["3", "5", "7"])):
        print(json.dumps(analyse(q), sort_keys=True))
