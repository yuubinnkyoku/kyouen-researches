"""Probe 2: is the 18/27 split of the 45 tritangent planes coordinate-dependent?

At q=4 the Fermat cubic is the Hermitian surface H(3,4). We look for an explicit
non-monomial projectivity preserving X, and let the group it generates act on the
45 tritangent planes.
"""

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
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    if (a, b, c, d) == (0, 0, 0, 0):
                        continue
                    p = normalize((a, b, c, d))
                    if p not in seen:
                        seen.add(p)
                        out.append(p)
    return out


def mat_apply(g, v):
    return tuple(
        _sum(mul(g[r][c], v[c]) for c in range(4)) for r in range(4)
    )


def _sum(terms):
    s = 0
    for t in terms:
        s = add(s, t)
    return s


def preserves_form(g):
    """F(gx) = lambda F(x) for all x, i.e. (g^2)^T g is a scalar matrix."""
    m = [[_sum(mul(sq(g[k][j]), g[k][l]) for k in range(4)) for l in range(4)]
         for j in range(4)]
    off = all(m[j][l] == 0 for j in range(4) for l in range(4) if j != l)
    diag = [m[j][j] for j in range(4)]
    return off and len(set(diag)) == 1 and diag[0] != 0, diag


def det_nonzero(g):
    # 4x4 determinant over F_4 by cofactor expansion (small, clear)
    def det(m):
        n = len(m)
        if n == 1:
            return m[0][0]
        s = 0
        for c in range(n):
            if m[0][c] == 0:
                continue
            minor = [row[:c] + row[c + 1:] for row in m[1:]]
            term = mul(m[0][c], det(minor))
            s = add(s, term)
        return s
    return det(g) != 0


def odd_vectors():
    out = []
    for v in ((a, b, c, d) for a in range(4) for b in range(4)
              for c in range(4) for d in range(4)):
        if sum(1 for x in v if x != 0) % 2 == 1:
            out.append(v)
    return out


def find_unitary():
    """Columns must be pairwise orthogonal under sum c_i^2 d_i."""
    import itertools
    cands = odd_vectors()
    found = []
    # deterministic search: fix column 0, look for the others
    for c0 in cands:
        for c1 in cands:
            if _sum(mul(sq(c0[i]), c1[i]) for i in range(4)) != 0:
                continue
            for c2 in cands:
                if _sum(mul(sq(c0[i]), c2[i]) for i in range(4)) != 0:
                    continue
                if _sum(mul(sq(c1[i]), c2[i]) for i in range(4)) != 0:
                    continue
                for c3 in cands:
                    if _sum(mul(sq(c0[i]), c3[i]) for i in range(4)) != 0:
                        continue
                    if _sum(mul(sq(c1[i]), c3[i]) for i in range(4)) != 0:
                        continue
                    if _sum(mul(sq(c2[i]), c3[i]) for i in range(4)) != 0:
                        continue
                    g = [[c0[r], c1[r], c2[r], c3[r]] for r in range(4)]
                    ok, diag = preserves_form(g)
                    if ok and det_nonzero(g):
                        found.append((g, diag))
                        if len(found) >= 12:
                            return found
    return found


def is_monomial(g):
    for r in range(4):
        if sum(1 for x in g[r] if x != 0) != 1:
            return False
    return True


def main():
    pts = all_points()
    onX = [p for p in pts if fermat(p) == 0]
    lines, tags = fermat_lines()
    hype = sorted(set(normalize((a, b, c, d)) for a in range(4) for b in range(4)
                      for c in range(4) for d in range(4) if (a, b, c, d) != (0, 0, 0, 0)))

    tri = []
    for u in hype:
        idx = [k for k, L in enumerate(lines) if all(dot(u, p) == 0 for p in L)]
        if len(idx) == 3:
            tri.append((u, idx))
    print("tritangent planes:", len(tri))

    # classify by pairing structure of the 3 lines
    same_pairing, three_pairings, two = 0, 0, 0
    for u, idx in tri:
        ts = [tags[k] for k in idx]
        if len(set(ts)) == 1:
            same_pairing += 1
        elif len(set(ts)) == 3:
            three_pairings += 1
        else:
            two += 1
    print("same pairing:", same_pairing, " three pairings:", three_pairings, " mixed:", two)

    wsplit = {}
    for u, idx in tri:
        wt = sum(1 for x in u if x != 0)
        ts = set(tags[k] for k in idx)
        key = ("same" if len(ts) == 1 else "three", wt)
        wsplit[key] = wsplit.get(key, 0) + 1
    print("pairing-class x weight:", sorted(wsplit.items()))

    # non-monomial unitaries
    found = find_unitary()
    print("unitary matrices found:", len(found))
    nonmono = [(g, d) for g, d in found if not is_monomial(g)]
    print("non-monomial among them:", len(nonmono))
    if not nonmono:
        return
    g, diag = nonmono[0]
    print("lambda^2 =", diag[0])
    for row in g:
        print("   ", row)

    # how does g act on the 45 planes?
    # a plane with covector u maps to the plane whose covector is u . g^{-1}:
    # points x -> g x, so u.x = 0 for all x iff (g^T u) . (g x) = 0, i.e. new covector g^T u.
    def push(u, g):
        return normalize(tuple(_sum(mul(g[r][c], u[r]) for r in range(4)) for c in range(4)))

    plane_key = {u: (("same" if len(set(tags[k] for k in idx)) == 1 else "three"))
                 for u, idx in tri}
    moved = {}
    for u, idx in tri:
        v = push(u, g)
        if v not in plane_key:
            print("MAPPED OUTSIDE the 45 planes:", u, "->", v)
            return
        moved[(plane_key[u], plane_key[v])] = moved.get((plane_key[u], plane_key[v]), 0) + 1
    print("g moves pairing-class -> class:", sorted(moved.items()))

    # group generated by monomial group + Frobenius + g on the 45 planes
    def frob(u):
        return normalize(tuple(sq(x) for x in u))

    def monomial_gens():
        gens = []
        for i in range(4):
            for j in range(4):
                if i == j:
                    continue
                # transposition of coordinates i,j
                m = [[1 if r == c else 0 for c in range(4)] for r in range(4)]
                m[i][i] = 0
                m[i][j] = 1
                m[j][i] = 1
                m[j][j] = 0
                gens.append(("swap%d%d" % (i, j), lambda u, m=m: normalize(
                    tuple(_sum(mul(m[r][c], u[r]) for r in range(4)) for c in range(4)))))
        # diagonal scaling by w in coordinate i: covector scales by w^{-1} = w^2
        for i in range(4):
            gens.append(("scale%d" % i, lambda u, i=i: normalize(
                tuple(mul(EXP[(-1) % 3] if c == i else 1, u[c]) for c in range(4)))))
        return gens

    planes = [u for u, idx in tri]
    index = {u: k for k, u in enumerate(planes)}

    def perm_of(fn):
        return tuple(index[fn(u)] for u in planes)

    gens = [perm_of(fn) for _, fn in monomial_gens()]
    gens.append(perm_of(frob))
    gens.append(perm_of(lambda u: push(u, g)))

    # BFS over the generated group
    identity = tuple(range(len(planes)))
    seen = {identity}
    frontier = [identity]
    orbits = None
    while frontier and len(seen) < 60000:
        nxt = []
        for p in frontier:
            for gg in gens:
                q = tuple(p[gg[i]] for i in range(len(planes)))
                if q not in seen:
                    seen.add(q)
                    nxt.append(q)
        frontier = nxt
    print("group order (as permutations of 45 planes):", len(seen))
    # orbits on the 45 planes (closure under the generators, not under all of G)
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


main()
