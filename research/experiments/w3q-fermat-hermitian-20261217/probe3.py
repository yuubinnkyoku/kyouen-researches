"""Probe 3: explicit non-monomial projectivity preserving X at q=4.

Fixes two defects of probe2: the push-forward of a plane covector is g^{-T}u =
lambda^{-1} (g^2)u for a unitary g, and the search must demand non-monomial
matrices instead of stopping at the first hits.
"""

import itertools

LOG = {1: 0, 2: 1, 3: 2}
EXP = {0: 1, 1: 2, 2: 3}


def mul(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[(LOG[a] + LOG[b]) % 3]


def add(a, b):
    return a ^ b


def sq(a):
    return mul(a, a)


def inv(a):
    for b in (1, 2, 3):
        if mul(a, b) == 1:
            return b
    raise AssertionError


def normalize(p):
    for x in p:
        if x != 0:
            c = inv(x)
            return tuple(mul(c, y) for y in p)
    raise AssertionError


def dot(u, p):
    s = 0
    for x, y in zip(u, p):
        s = add(s, mul(x, y))
    return s


def fermat(p):
    s = 0
    for x in p:
        s = add(s, mul(mul(x, x), x))
    return s


def span(p, q):
    out = set()
    for a in range(4):
        for b in range(4):
            v = tuple(add(mul(a, x), mul(b, y)) for x, y in zip(p, q))
            if any(v):
                out.add(normalize(v))
    return frozenset(out)


PAIRINGS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]


def fermat_lines():
    roots = (1, 2, 3)
    lines, tags = [], []
    for pi, ((i, j), (k, l)) in enumerate(PAIRINGS):
        for z in roots:
            for zp in roots:
                p1 = [0, 0, 0, 0]
                p1[i] = z
                p1[j] = 1
                p2 = [0, 0, 0, 0]
                p2[k] = zp
                p2[l] = 1
                lines.append(span(tuple(p1), tuple(p2)))
                tags.append(pi)
    return lines, tags


def all_points():
    seen, out = set(), []
    for a, b, c, d in itertools.product(range(4), repeat=4):
        if (a, b, c, d) == (0, 0, 0, 0):
            continue
        p = normalize((a, b, c, d))
        if p not in seen:
            seen.add(p)
            out.append(p)
    return out


def _sum(terms):
    s = 0
    for t in terms:
        s = add(s, t)
    return s


def scalar_part(g):
    """(g^2)^T g must be a scalar matrix."""
    m = [[_sum(mul(sq(g[k][j]), g[k][l]) for k in range(4)) for l in range(4)]
         for j in range(4)]
    off_zero = all(m[j][l] == 0 for j in range(4) for l in range(4) if j != l)
    diag = [m[j][j] for j in range(4)]
    return off_zero and len(set(diag)) == 1, diag[0] if diag else 0


def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    s = 0
    for c in range(n):
        if m[0][c] == 0:
            continue
        minor = [row[:c] + row[c + 1:] for row in m[1:]]
        s = add(s, mul(m[0][c], det(minor)))
    return s


def weight3():
    out = []
    for v in itertools.product(range(4), repeat=4):
        if sum(1 for x in v if x != 0) == 3:
            out.append(v)
    return out


def orth(a, b):
    return _sum(mul(sq(a[i]), b[i]) for i in range(4)) == 0


def find_dense_unitary():
    cands = weight3()
    print("weight-3 covectors:", len(cands))
    for c0 in cands:
        for c1 in cands:
            if not orth(c0, c1):
                continue
            for c2 in cands:
                if not orth(c0, c2) or not orth(c1, c2):
                    continue
                for c3 in cands:
                    if not (orth(c0, c3) and orth(c1, c3) and orth(c2, c3)):
                        continue
                    g = [[c0[r], c1[r], c2[r], c3[r]] for r in range(4)]
                    if det(g) == 0:
                        continue
                    ok, lam = scalar_part(g)
                    if ok and lam != 0:
                        return g, lam
    return None, None


def push_plane(u, g):
    """Image of {x : u.x = 0} under x -> g x has covector g^{-T} u = lam^{-1}(g^2)u."""
    v = tuple(_sum(mul(sq(g[r][c]), u[r]) for r in range(4)) for c in range(4))
    return normalize(v)


def main():
    onX = [p for p in all_points() if fermat(p) == 0]
    lines, tags = fermat_lines()
    hype = sorted(set(normalize(v) for v in itertools.product(range(4), repeat=4)
                      if any(v)))
    tri = []
    for u in hype:
        idx = [k for k, L in enumerate(lines) if all(dot(u, p) == 0 for p in L)]
        if len(idx) == 3:
            tri.append((u, idx))
    planes = [u for u, _ in tri]
    cls = {u: ("same" if len(set(tags[k] for k in idx)) == 1 else "three")
           for u, idx in tri}
    print("tritangent planes:", len(tri),
          " same-pairing:", sum(1 for u in planes if cls[u] == "same"),
          " three:", sum(1 for u in planes if cls[u] == "three"))

    g, lam = find_dense_unitary()
    if g is None:
        print("no dense unitary found")
        return
    print("dense unitary g (lambda^2 =", lam, "):")
    for row in g:
        print("   ", row)

    moved = {}
    outside = 0
    for u in planes:
        v = push_plane(u, g)
        if v not in cls:
            outside += 1
            continue
        moved[(cls[u], cls[v])] = moved.get((cls[u], cls[v]), 0) + 1
    print("planes mapped outside the 45:", outside)
    print("moved (class -> class):", sorted(moved.items()))

    # sanity: g really preserves the surface as a set of points
    img = set(normalize(tuple(_sum(mul(g[r][c], p[c]) for c in range(4))
                              for r in range(4))) for p in onX)
    print("g maps the 45 points of X onto themselves:", img == set(onX))

    # group order generated by monomial group + Frobenius + g, on the 45 planes
    def frob(u):
        return normalize(tuple(sq(x) for x in u))

    index = {u: k for k, u in enumerate(planes)}

    def perm(fn):
        out = []
        for u in planes:
            v = normalize(fn(u))
            out.append(index[v])
        return tuple(out)

    gens = []
    for i, j in itertools.combinations(range(4), 2):
        m = [[1 if r == c else 0 for c in range(4)] for r in range(4)]
        m[i][i] = 0
        m[i][j] = 1
        m[j][i] = 1
        m[j][j] = 0
        gens.append(perm(lambda u, m=m: tuple(_sum(mul(m[r][c], u[r]) for r in range(4))
                                              for c in range(4))))
    for i in range(4):
        gens.append(perm(lambda u, i=i: tuple(mul(2 if c == i else 1, u[c])
                                              for c in range(4))))
    gens.append(perm(frob))
    gens.append(perm(lambda u: push_plane(u, g)))

    ident = tuple(range(len(planes)))
    seen = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for p in frontier:
            for gg in gens:
                q = tuple(p[gg[i]] for i in range(len(planes)))
                if q not in seen:
                    seen.add(q)
                    nxt.append(q)
        frontier = nxt
    print("group order on 45 planes:", len(seen))

    orb = [-1] * len(planes)
    oid = 0
    for s in range(len(planes)):
        if orb[s] != -1:
            continue
        stack = [s]
        orb[s] = oid
        while stack:
            x = stack.pop()
            for gg in gens:
                y = gg[x]
                if orb[y] == -1:
                    orb[y] = oid
                    stack.append(y)
        oid += 1
    sizes = {}
    for o in orb:
        sizes[o] = sizes.get(o, 0) + 1
    print("orbits on the 45 planes:", sorted(sizes.values()))
    # do the orbits respect the pairing class?
    pure = all(len(set(cls[planes[i]] for i in range(len(planes)) if orb[i] == o)) == 1
               for o in sizes)
    print("orbits refine the 18/27 split:", pure)


main()
