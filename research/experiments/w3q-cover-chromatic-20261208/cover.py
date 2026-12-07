"""Covering side of W(3,q): colourings of the collinearity graph.

The corpus has studied the PACKING side of W(3,q) extensively: K1518's ladder
K(s) = max size of an s-safe set (at most s points on every line), whose s=1
entry is the partial-ovoid number mu(q) = K(1) (K1824).

This module studies the dual, COVERING side.  A set of points is a PARTIAL
OVOID when no two of its points are collinear, i.e. it meets every line in at
most one point.  A colouring of the collinearity graph is exactly a partition
of the point set into partial ovoids, so

    chi(q) = chromatic number of the collinearity graph of W(3,q)
           = minimum number of partial ovoids partitioning the point set.

Since a partial ovoid has at most q^2+1 points (a spread of q^2+1 lines meets it
at most once per line) and the point set has (q+1)(q^2+1) points, any partition
into q+1 partial ovoids must have every class exactly q^2+1 -- that is, every
class is an OVOID.  Hence

    chi(q) = q+1  <=>  W(3,q) admits a partition into q+1 disjoint ovoids.

Everything here is for prime q only (the model works in F_q coordinatewise).

Geometry is built exactly as in research/experiments/w3q-partial-ovoid-exact-20261208/
w3q.py so that the two experiments can be cross-checked: points are the 1-dim
subspaces of F_q^4, and two points are collinear iff B(x,y) = 0 for
B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2.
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


def adjacency(q, pts=None):
    """Collinearity graph as a list of bitmasks: bit j set iff i~j (i != j)."""
    if pts is None:
        pts = points(q)
    n = len(pts)
    adj = [0] * n
    for i in range(n):
        xi = pts[i]
        for j in range(i + 1, n):
            if B(xi, pts[j], q) == 0:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def independent(adj, mask):
    """True iff the vertices of `mask` are pairwise non-adjacent."""
    m = mask
    while m:
        low = m & -m
        i = low.bit_length() - 1
        m ^= low
        if m & adj[i]:
            return False
    return True


def verify_colouring(q, classes, pts=None):
    """Independent check of a colouring: pairwise B != 0 inside each class and
    each point in exactly one class.  Uses the bilinear form, not the bitsets."""
    if pts is None:
        pts = points(q)
    n = len(pts)
    seen = [0] * n
    bad_pairs = 0
    for cls in classes:
        for a in range(len(cls)):
            for b in range(a + 1, len(cls)):
                if B(pts[cls[a]], pts[cls[b]], q) == 0:
                    bad_pairs += 1
        for i in cls:
            seen[i] += 1
    return {
        "partition": all(c == 1 for c in seen),
        "collinear_pairs": bad_pairs,
        "classes": len(classes),
        "sizes": [len(c) for c in classes],
    }


def line_histogram_of_class(q, cls, pts=None, lns=None):
    """Distribution of |class cap L| over all lines; {1:...} means ovoid."""
    if pts is None:
        pts = points(q)
    if lns is None:
        lns = lines(q, pts)
    sel = set(cls) if cls and isinstance(cls[0], int) else {
        pts.index(tuple(p)) for p in cls}
    hist = {}
    for L in lns:
        k = sum(1 for v in L if v in sel)
        hist[k] = hist.get(k, 0) + 1
    return {str(k): hist[k] for k in sorted(hist)}
