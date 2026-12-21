"""The Hermitian generalized quadrangle H(3,q^2) and its dual, as incidence data.

Every board this repository has computed so far is symplectic: W(3,q), the
generalized quadrangle of order (q,q), plus its dual Q(4,q).  The Hermitian
surface H(3,q^2) is the other classical rank-2 family, and it has order
(q^2, q), so s != t.  It is therefore the natural board on which to ask which
of the symplectic laws of rounds 50-54 are about the symplectic form and which
are about generalized quadrangles as such.

Construction.  Let F = GF(q^2) and let

    h(x,y) = sum_i x_i^q y_i

be the standard Hermitian form on F^4.  The points of H(3,q^2) are the
projective isotropic 1-spaces, i.e. the nonzero v with h(v,v) = 0, modulo
scaling by F^*.  Two points are collinear exactly when h(x,y) = 0: the line
they span is then totally isotropic.  A GQ line is such a totally isotropic
projective line, and it has q^2+1 points because the base field is F.

Counting.  |H(3,q^2)| = (q^2+1)(q^3+1) points and (q+1)(q^3+1) lines, each
point on q+1 lines and each line through q^2+1 points.  At q = 2 that is
45 points and 27 lines, matching K1517's table.

The point graph of a GQ(s,t) is SRG((s+1)(st+1), s(t+1), s-1, t+1), so
H(3,4) gives SRG(45,12,3,3) and its dual GQ(2,4) gives SRG(27,10,1,5).  Both
are asserted below rather than assumed, and every incidence axiom of a GQ is
checked: two points on at most one common line, two lines in at most one point,
and the point set of each line pairwise collinear.

Nothing here is q-prime-specific: fields are real GF(p^m) tables from gfext.
"""

import itertools


# x^2+x+1 over GF(2), x^2+1 over GF(3), x^4+x+1 over GF(2).
POLYS = {2: [1, 1, 1], 3: [1, 0, 1], 4: [1, 1, 0, 0, 1]}


def prime_power(q):
    """(p, m) with q = p^m, p prime."""
    if q < 2:
        raise ValueError(q)
    for p in range(2, q + 1):
        if q % p:
            continue
        m, t = 0, q
        while t % p == 0:
            t //= p
            m += 1
        if t == 1:
            return p, m
    raise ValueError(f"{q} is not a prime power")


def field_for(q):
    """GF(q^2).  Requires an irreducible polynomial of degree 2m in POLYS."""
    if q not in POLYS:
        raise ValueError(f"no irreducible polynomial recorded for q = {q}")
    import gfext

    p, m = prime_power(q)
    F = gfext.GF(p, 2 * m, POLYS[q])
    assert F.is_field(), f"tables for GF({q}^2) are not a field"
    assert F.q == q * q, (F.q, q * q)
    return F


def build(q):
    """Points, lines and adjacency of H(3,q^2) over GF(q^2).

    Returns a dict with:
      q       the base field size
      F       the field object for GF(q^2)
      pts     canonical coordinate tuples, one per point
      adj     adj[i] = bitmask of the points collinear with i (excluding i)
      lines   list of frozensets of point indices
      ladj    line adjacency: ladj[i] = bitmask of lines meeting line i
    """
    F = field_for(q)
    qq = q * q

    # Frobenius x -> x^q, as a table.
    frob = [F.one] * qq
    for x in range(qq):
        y = F.one
        for _ in range(q):
            y = F.mul[y][x]
        frob[x] = y
    # x -> x^(q+1), the norm to GF(q); used for h(v,v).
    norm = [F.mul[frob[x]][x] for x in range(qq)]

    def herm(x, y):
        acc = 0
        for i in range(4):
            acc = F.add[acc][F.mul[frob[x[i]]][y[i]]]
        return acc

    def canon(v):
        nz = next(x for x in v if x != 0)
        s = F.inv[nz]
        return tuple(F.mul[s][x] for x in v)

    pts = []
    seen = set()
    for v in itertools.product(range(qq), repeat=4):
        if not any(v):
            continue
        if F.add[F.add[norm[v[0]]][norm[v[1]]]][
            F.add[norm[v[2]]][norm[v[3]]]
        ] != 0:
            continue
        c = canon(v)
        if c not in seen:
            seen.add(c)
            pts.append(c)
    pts.sort()
    n = len(pts)
    assert n == (qq + 1) * (q ** 3 + 1), (n, (qq + 1) * (q ** 3 + 1))

    def isotropic(x, y):
        return herm(x, y) == 0

    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if isotropic(pts[i], pts[j]):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    pos = {p: i for i, p in enumerate(pts)}

    # GQ lines: the projective line spanned by an adjacent pair, which is
    # totally isotropic and therefore consists of isotropic points.
    lines = set()
    for i in range(n):
        m = adj[i]
        while m:
            low = m & -m
            j = low.bit_length() - 1
            on = set()
            for t in range(qq):
                v = [F.add[pts[i][k]][F.mul[t][pts[j][k]]] for k in range(4)]
                on.add(pos[canon(v)])
            on.add(j)
            on.add(i)
            lines.add(frozenset(on))
            m ^= low
    lines = sorted(lines, key=sorted)
    assert len(lines) == (q + 1) * (q ** 3 + 1), (len(lines), (q + 1) * (q ** 3 + 1))

    # Incidence axioms.
    for s in lines:
        assert len(s) == qq + 1, (len(s), qq + 1)
        L = list(s)
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                assert (adj[L[a]] >> L[b]) & 1, "points of a line must be collinear"
    per_point = [0] * n
    pair_line = {}
    for li, s in enumerate(lines):
        for p in s:
            per_point[p] += 1
        L = sorted(s)
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                pair_line[(L[a], L[b])] = li
    assert set(per_point) == {q + 1}, sorted(set(per_point))
    assert len(pair_line) == sum(len(s) * (len(s) - 1) // 2 for s in lines)
    # every adjacent pair lies on exactly one line
    npairs = sum(bin(a).count("1") for a in adj) // 2
    assert npairs == len(pair_line), (npairs, len(pair_line))

    # SRG parameters of both sides, computed rather than assumed.
    def srg_stats(A, nv):
        deg = {bin(A[i]).count("1") for i in range(nv)}
        lam, mu = set(), set()
        for i in range(nv):
            for j in range(nv):
                if i == j:
                    continue
                c = bin(A[i] & A[j]).count("1")
                (lam if (A[i] >> j) & 1 else mu).add(c)
        return sorted(deg), sorted(lam), sorted(mu)

    deg, lam, mu = srg_stats(adj, n)
    assert deg == [q * q * (q + 1)], deg
    assert lam == [q * q - 1], lam
    assert mu == [q + 1], mu

    # Dual: lines as points, adjacency = meeting in a point.
    nl = len(lines)
    ladj = [0] * nl
    for a in range(nl):
        for b in range(a + 1, nl):
            if lines[a] & lines[b]:
                assert len(lines[a] & lines[b]) == 1, "two lines meet twice"
                ladj[a] |= 1 << b
                ladj[b] |= 1 << a
    deg, lam, mu = srg_stats(ladj, nl)
    assert deg == [q * (qq + 1)], deg
    assert lam == [q - 1], lam
    assert mu == [qq + 1], mu

    return {"q": q, "F": F, "pts": pts, "adj": adj, "lines": lines, "ladj": ladj}


def perp_union(q, B):
    """K1517's |perp(x) u perp(y)| for a collinear pair: 2st+s+1."""
    adj, n = B["adj"], len(B["pts"])
    assert n > 1 and adj[0]
    j = (adj[0] & -adj[0]).bit_length() - 1
    return bin((adj[0] | 1) | (adj[j] | (1 << j))).count("1")


if __name__ == "__main__":
    for q in (2, 3):
        B = build(q)
        n, nl = len(B["pts"]), len(B["lines"])
        print(
            f"H(3,{q*q}): {n} points, {nl} lines, order ({q*q},{q}), "
            f"perp union {perp_union(q, B)} = {2*q**3 + q*q + 1}"
        )
