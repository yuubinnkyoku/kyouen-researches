"""Probe: is the q=4 Fermat cubic literally the Hermitian surface H(3,4)?

Self-contained GF(4) arithmetic; no imports from neighbouring rounds.
"""

W = 2  # w
W2 = 3  # w^2 = w + 1


def mul(a, b):
    """Multiply in F_4 = F_2[w]/(w^2+w+1), encoded 0,1,2=w,3=w^2."""
    if a == 0 or b == 0:
        return 0
    # log/antilog table is fastest and least error-prone
    LOG = {1: 0, 2: 1, 3: 2}
    EXP = {0: 1, 1: 2, 2: 3}
    return EXP[(LOG[a] + LOG[b]) % 3]


def add(a, b):
    return a ^ b


def sq(a):
    return mul(a, a)


def cube(a):
    return mul(mul(a, a), a)


def inv(a):
    assert a != 0
    for b in (1, 2, 3):
        if mul(a, b) == 1:
            return b
    raise AssertionError


def normalize(p):
    """Projective normalisation: first nonzero coordinate becomes 1."""
    for x in p:
        if x != 0:
            c = inv(x)
            return tuple(mul(c, y) for y in p)
    raise AssertionError("zero vector")


def points():
    """All 85 points of PG(3,4)."""
    seen = set()
    out = []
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


def dot(u, p):
    s = 0
    for x, y in zip(u, p):
        s = add(s, mul(x, y))
    return s


def fermat_value(p):
    """x0^3+x1^3+x2^3+x3^3."""
    s = 0
    for x in p:
        s = add(s, cube(x))
    return s


def hermitian_value(p):
    """sum x_i * conj(x_i) = sum x_i^(q+1) with q=2, i.e. sum x_i^3."""
    return fermat_value(p)


def span(p, q):
    out = set()
    for a in range(4):
        for b in range(4):
            v = tuple(add(mul(a, x), mul(b, y)) for x, y in zip(p, q))
            if any(v):
                out.add(normalize(v))
    return frozenset(out)


def fermat_lines():
    """The 27 classical lines, as frozensets of 5 points."""
    pairings = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    roots = (1, 2, 3)  # cube roots of 1 in F_4
    lines = []
    tags = []
    for (i, j), (k, l) in pairings:
        for z in roots:
            for zp in roots:
                p1 = [0, 0, 0, 0]
                p1[i] = z
                p1[j] = 1
                p2 = [0, 0, 0, 0]
                p2[k] = zp
                p2[l] = 1
                lines.append(span(tuple(p1), tuple(p2)))
                tags.append(((i, j, k, l), z, zp))
    return lines, tags


def main():
    pts = points()
    onX = [p for p in pts if fermat_value(p) == 0]
    print("points PG(3,4):", len(pts), " on X:", len(onX))

    # (a) X is the Hermitian surface: x^3 == x^(q+1) for all x in F_4
    print("(a) x^3 == x^3 trivially; check x^3 == x^(q+1) with q=2:",
          all(cube(x) == mul(x, sq(x)) for x in range(4)))

    lines, tags = fermat_lines()
    print("fermat lines:", len(lines), "distinct:", len(set(lines)))
    all5 = all(len(L) == 5 and all(fermat_value(p) == 0 for p in L) for L in lines)
    print("every line has 5 points, all on X:", all5)

    # tritangent planes: hyperplanes containing 3 of the lines
    hype = [normalize((a, b, c, d)) for a in range(4) for b in range(4)
            for c in range(4) for d in range(4) if (a, b, c, d) != (0, 0, 0, 0)]
    hype = sorted(set(hype))
    print("hyperplanes:", len(hype))
    counts = {}
    tri = []
    for u in hype:
        n = sum(1 for L in lines if all(dot(u, p) == 0 for p in L))
        counts[n] = counts.get(n, 0) + 1
        if n == 3:
            tri.append(u)
    print("lines-per-hyperplane histogram:", counts)
    print("tritangent planes:", len(tri))

    # (c) weight criterion
    wcount = {}
    for u in hype:
        wt = sum(1 for x in u if x != 0)
        key = (wt, u in tri)
        wcount[key] = wcount.get(key, 0) + 1
    print("(c) (weight, tritangent) -> count:", sorted(wcount.items()))
    crit = all((sum(1 for x in u if x != 0) % 2 == 0) == (u in tri) for u in hype)
    print("(c) tritangent <=> even weight:", crit)

    # (b) polarity: u -> (u0^2,u1^2,u2^2,u3^2)
    def polar_point(u):
        return normalize(tuple(sq(x) for x in u))

    polar_on_X = [u for u in tri if fermat_value(polar_point(u)) == 0]
    print("(b) tritangent planes whose polar point lies on X:", len(polar_on_X), "/", len(tri))
    images = set(polar_point(u) for u in tri)
    print("(b) distinct polar points:", len(images), " equals X?:", images == set(onX))

    # (d) lines through each point, versus the polar plane's lines
    def two_lines_meet(L1, L2):
        return len(L1 & L2) == 1

    through = {p: [] for p in onX}
    for L in lines:
        for p in L:
            through[p].append(L)
    multiset = {}
    for p in onX:
        multiset[len(through[p])] = multiset.get(len(through[p]), 0) + 1
    print("(d) lines-per-point multiset:", multiset)
    d_ok = True
    for p in onX:
        # plane polar to p has covector (p0^2,p1^2,p2^2,p3^2)
        u = tuple(sq(x) for x in p)
        in_plane = [L for L in lines if all(dot(u, q) == 0 for q in L)]
        if set(map(id, in_plane)) != set(map(id, through[p])):
            d_ok = False
            break
    print("(d) lines through p == lines in polar plane of p:", d_ok)

    # concurrency of the 3 lines in each tritangent plane
    star = 0
    for u in tri:
        Ls = [L for L in lines if all(dot(u, q) == 0 for q in L)]
        common = set(Ls[0]) & set(Ls[1]) & set(Ls[2])
        if common:
            star += 1
    print("concurrent tritangent planes:", star, " triangles:", len(tri) - star)


main()
