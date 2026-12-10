"""W(3,3): the symplectic generalized quadrangle of order (3,3), its caps, and the
maximum-cap complex M.

Points are the projective points of F_3^4; two distinct points are *collinear* iff they
span a totally isotropic line, i.e. iff the symplectic form vanishes on them.  A *cap* is
a set of pairwise non-collinear points; caps are exactly the faces of the cap complex
Delta.  M is Delta with the 90 maximal 4-caps removed (K2034).
"""

SYMPLECTIC = ((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1), (0, 0, -1, 0))


def _reduce_mod(v, p=3):
    return tuple(x % p for x in v)


def normalise(v, p=3):
    """Rescale a nonzero vector of F_3^4 so that its first nonzero coordinate is 1."""
    v = tuple(x % p for x in v)
    for x in v:
        if x % p:
            inv = pow(x, -1, p)
            return tuple((inv * y) % p for y in v)
    raise ValueError("zero vector")


def points():
    """The 40 projective points of PG(3,3), each normalised to first nonzero coord 1."""
    pts = []
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    v = (a, b, c, d)
                    if v == (0, 0, 0, 0):
                        continue
                    for x in v:
                        if x % 3:
                            if x == 1:
                                pts.append(v)
                            break
    return sorted(pts)


def form(x, y, p=3):
    """Symplectic form x1y2 - x2y1 + x3y4 - x4y3 on F_3^4."""
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % p


def collinear(x, y):
    return form(x, y) == 0


def lines(pts):
    """The 40 totally isotropic lines, each as a sorted 4-tuple of point indices."""
    out = set()
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            if not collinear(pts[i], pts[j]):
                continue
            span = set()
            for a in range(3):
                for b in range(3):
                    if a == 0 and b == 0:
                        continue
                    w = normalise(tuple(a * pts[i][k] + b * pts[j][k] for k in range(4)))
                    span.add(w)
            out.add(tuple(sorted(pts.index(w) for w in span)))
    return sorted(out)


def cap_graph(pts):
    """Adjacency masks: bit q set iff pts[q] is non-collinear with pts[p] (p != q)."""
    n = len(pts)
    adj = [0] * n
    for p in range(n):
        m = 0
        for q in range(n):
            if q != p and not collinear(pts[p], pts[q]):
                m |= 1 << q
        adj[p] = m
    return adj


def enumerate_caps(pts):
    """All caps, as sorted tuples of point indices (each cap counted once)."""
    adj = cap_graph(pts)
    n = len(pts)
    caps = []

    def extend(prefix, cand):
        caps.append(prefix)
        while cand:
            low = cand & -cand
            v = low.bit_length() - 1
            cand ^= low
            extend(prefix + (v,), cand & adj[v])

    for v in range(n):
        extend((v,), adj[v] & ~((1 << (v + 1)) - 1))
    return caps


def maximal_caps(caps):
    """Caps that are contained in no other cap.  Caps are closed under taking subsets, so
    a cap is maximal iff no single-point extension is a cap."""
    have = set(caps)
    out = []
    for c in caps:
        if not any(tuple(sorted(c + (w,))) in have for w in range(40) if w not in c):
            out.append(c)
    return out


def M_faces(caps, trapped):
    """Faces of M = Delta minus the trapped 4-caps.  A cap has no supercap iff it is
    maximal, so removing a maximal 4-cap removes exactly that 4-cell."""
    drop = set(trapped)
    return [c for c in caps if c not in drop]


def facets(faces):
    """Facets of a simplicial complex given by its faces."""
    have = set(faces)
    out = []
    for f in faces:
        maximal = True
        for w in range(40):
            if w in f:
                continue
            if tuple(sorted(f + (w,))) in have:
                maximal = False
                break
        if maximal:
            out.append(f)
    return out


def links_from_facets(facets_list, dim_of_face, universe_size):
    """One pass: for every facet Q and every face F <= Q with |F| = dim_of_face, the
    facet Q - F of lk(F).  Returns {face: set of facets of its link}."""
    out = {}
    for q in facets_list:
        k = len(q)
        if k < dim_of_face:
            continue
        for sub in _subsets(q, dim_of_face):
            out.setdefault(sub, set()).add(tuple(x for x in q if x not in sub))
    return out


def _subsets(seq, k):
    if k == 0:
        yield ()
        return
    for i in range(len(seq) - k + 1):
        for rest in _subsets(seq[i + 1:], k - 1):
            yield (seq[i],) + rest


def faces_of(link_facets):
    """All faces of a complex given by its facets (a set of tuples)."""
    out = set()
    for f in link_facets:
        for k in range(len(f) + 1):
            out.update(_subsets(tuple(sorted(f)), k))
    return out


def f_vector(face_set):
    f = [0] * (max((len(x) for x in face_set), default=-1) + 2)
    for x in face_set:
        f[len(x)] += 1
    return tuple(f)
