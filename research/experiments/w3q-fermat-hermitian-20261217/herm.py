"""The Hermitian layer of the q=4 Fermat cubic, and the canonicality verdict.

Setting: X is the Fermat cubic x0^3+x1^3+x2^3+x3^3 = 0 in PG(3,4).  Because
x^3 = x^(q+1) for every x in F_4 (with q = 2), X is literally the Hermitian
surface H(3,4), so its tangent hyperplanes are the polars of its points under
the Hermitian polarity.

Claims computed here (labelled as in the knowledge item):
  (a) X is the Hermitian surface H(3,4), point for point.
  (b) the 45 tritangent planes are exactly the 45 tangent hyperplanes, i.e. the
      polars of the 45 points of X, and the polarity is a bijection.
  (c) a hyperplane is tangent iff its covector has even Hamming weight.
  (d) each point of X lies on exactly 3 of the 27 lines, and those are exactly
      the lines inside the polar plane of the point.
  (e) the 18/27 split of the 45 planes (K2524) is a coordinate artifact at q=4:
      an explicit non-monomial projectivity g = J - I moves 24 planes across it,
      and the group it generates with the monomial group and Frobenius has order
      51840 and is transitive on the 45 planes.
"""

import gf4

PAIRINGS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
ROOTS = (1, 2, 3)


def fermat_value(p):
    return gf4._sum(gf4.cube(x) for x in p)


def fermat_points():
    return [p for p in gf4.all_points() if fermat_value(p) == 0]


def fermat_lines():
    """The 27 classical lines of X, with the pairing each one comes from."""
    lines, tags = [], []
    for pi, ((i, j), (k, l)) in enumerate(PAIRINGS):
        for z in ROOTS:
            for zp in ROOTS:
                p1 = [0, 0, 0, 0]
                p1[i] = z
                p1[j] = 1
                p2 = [0, 0, 0, 0]
                p2[k] = zp
                p2[l] = 1
                lines.append(gf4.span2(tuple(p1), tuple(p2)))
                tags.append(pi)
    return lines, tags


def lines_in_hyperplane(u, lines):
    return [k for k, L in enumerate(lines)
            if all(gf4.dot(u, p) == 0 for p in L)]


def tritangent_planes():
    """All hyperplanes containing exactly 3 of the 27 lines, with those lines."""
    lines, tags = fermat_lines()
    out = []
    histogram = {}
    for u in gf4.all_hyperplanes():
        idx = lines_in_hyperplane(u, lines)
        histogram[len(idx)] = histogram.get(len(idx), 0) + 1
        if len(idx) == 3:
            out.append((u, idx))
    return out, histogram, lines, tags


def polarity(u):
    """Hermitian polarity on covectors: u -> (u0^2, u1^2, u2^2, u3^2).

    Squaring is the nontrivial automorphism of F_4, hence an involution, so this
    map is the inverse-Frobenius transport of hyperplanes to points.
    """
    return gf4.normalize(tuple(gf4.sq(x) for x in u))


def is_tangent_by_polar(u):
    return fermat_value(polarity(u)) == 0


def section_is_star(u, lines, idx):
    """True iff the three lines of the section are concurrent."""
    common = set(lines[idx[0]]) & set(lines[idx[1]]) & set(lines[idx[2]])
    return bool(common)


def lines_through(p, lines):
    return [k for k, L in enumerate(lines) if p in L]


def unitary_part(g):
    """(g^2)^T g must be a scalar matrix, with the scalar reported."""
    m = [[gf4._sum(gf4.mul(gf4.sq(g[k][j]), g[k][l]) for k in range(4))
          for l in range(4)] for j in range(4)]
    off_ok = all(m[j][l] == 0 for j in range(4) for l in range(4) if j != l)
    diag = [m[j][j] for j in range(4)]
    return off_ok and len(set(diag)) == 1, diag[0]


def preserves_surface(g, pts=None):
    """F(gx) is a nonzero scalar multiple of F(x) on every point of PG(3,4)."""
    if pts is None:
        pts = gf4.all_points()
    vals = [fermat_value(gf4.mat_vec(g, p)) for p in pts]
    # every value is 0 or a fixed nonzero scalar times the original value
    scalars = set(v for v in vals if v != 0)
    if len(scalars) > 1:
        return False
    lam = scalars.pop() if scalars else 0
    return all((fermat_value(p) == 0) or (vals[i] == gf4.mul(lam, fermat_value(p)))
               for i, p in enumerate(pts))


def push_plane(u, g):
    """Image of {x : u.x = 0} under x -> g x has covector g^{-T} u.

    For a unitary g with (g^2)^T g = lambda I we have g^{-1} = lambda^{-1}(g^2)^T,
    hence g^{-T} = lambda^{-1} g^2 (entrywise square of the matrix).
    """
    v = tuple(gf4._sum(gf4.mul(gf4.sq(g[r][c]), u[r]) for r in range(4))
              for c in range(4))
    return gf4.normalize(v)


def weight3_vectors():
    import itertools
    return [v for v in itertools.product(range(4), repeat=4)
            if gf4.weight(v) == 3]


def orthogonal(a, b):
    """Unitary orthogonality: sum a_i^2 b_i = 0 (Frobenius-conjugate pairing)."""
    return gf4._sum(gf4.mul(gf4.sq(a[i]), b[i]) for i in range(4)) == 0


def find_dense_unitary():
    """First 4x4 matrix over F_4 with all columns of weight 3 and (g^2)^T g scalar."""
    cands = weight3_vectors()
    for c0 in cands:
        for c1 in cands:
            if not orthogonal(c0, c1):
                continue
            for c2 in cands:
                if not orthogonal(c0, c2) or not orthogonal(c1, c2):
                    continue
                for c3 in cands:
                    if not (orthogonal(c0, c3) and orthogonal(c1, c3)
                            and orthogonal(c2, c3)):
                        continue
                    g = [[c0[r], c1[r], c2[r], c3[r]] for r in range(4)]
                    if gf4.det(g) == 0:
                        continue
                    ok, lam = unitary_part(g)
                    if ok and lam != 0:
                        return g
    return None


def plane_class(u, idx, tags):
    """'same' when the three lines of the section come from one pairing."""
    return "same" if len(set(tags[k] for k in idx)) == 1 else "three"


def swap_matrix(i, j):
    m = [[1 if r == c else 0 for c in range(4)] for r in range(4)]
    m[i][i] = 0
    m[i][j] = 1
    m[j][i] = 1
    m[j][j] = 0
    return m


def scale_matrix(i, c):
    m = [[1 if r == c2 else 0 for c2 in range(4)] for r in range(4)]
    m[i][i] = c
    return m


def frobenius(u):
    return gf4.normalize(tuple(gf4.sq(x) for x in u))


def plane_perms(planes, g_dense):
    """Permutations of the 45 planes induced by the generating set."""
    import itertools
    index = {u: k for k, u in enumerate(planes)}

    def perm(fn):
        return tuple(index[gf4.normalize(fn(u))] for u in planes)

    gens = []
    for i, j in itertools.combinations(range(4), 2):
        m = swap_matrix(i, j)
        gens.append(perm(lambda u, m=m: tuple(gf4._sum(gf4.mul(m[r][c], u[r])
                                                       for r in range(4))
                                              for c in range(4))))
    for i in range(4):
        gens.append(perm(lambda u, i=i: tuple(gf4.mul(2 if c == i else 1, u[c])
                                              for c in range(4))))
    gens.append(perm(frobenius))
    gens.append(perm(lambda u: push_plane(u, g_dense)))
    return gens


def closure(gens, n):
    ident = tuple(range(n))
    seen = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for p in frontier:
            for g in gens:
                q = tuple(p[g[i]] for i in range(n))
                if q not in seen:
                    seen.add(q)
                    nxt.append(q)
        frontier = nxt
    return seen


def orbits(gens, n):
    """Orbit partition of {0..n-1} under the group these generators generate."""
    lab = [-1] * n
    oid = 0
    for s in range(n):
        if lab[s] != -1:
            continue
        lab[s] = oid
        stack = [s]
        while stack:
            x = stack.pop()
            for g in gens:
                y = g[x]
                if lab[y] == -1:
                    lab[y] = oid
                    stack.append(y)
        oid += 1
    return lab, oid
