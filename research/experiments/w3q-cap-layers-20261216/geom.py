"""Boards as polarity graphs: W(3,q) from a symplectic form, H(3,q^2) from a Hermitian one.

A cap is a set of points with every off-diagonal Gram entry non-zero (round 121's
Rank Lemma), i.e. an independent set of the *collinearity* graph.  So every board is
used here as one graph: `collinear[i]` is the bitmask of points orthogonal to point i.

Nothing here enumerates lines.  The board is checked by the strongly regular
parameters of its point graph, which is exactly what the GQ axioms give:

    GQ(s,t) point graph   v = (s+1)(st+1),  degree = s(t+1),  lambda = s-1,  mu = t+1

For W(3,q) that is (s,t) = (q,q); for H(3,q^2) it is (s,t) = (q^2,q).
"""

import itertools


class GF:
    """GF(p^m) with operation tables; elements are base-p digit vectors."""

    def __init__(self, p, m, poly):
        assert len(poly) == m + 1 and poly[-1] == 1, "poly must be monic of degree m"
        self.p, self.m, self.poly = p, m, list(poly)
        self.q = p ** m
        q = self.q
        self.add = [[0] * q for _ in range(q)]
        self.mul = [[0] * q for _ in range(q)]
        self.neg = [0] * q
        self.inv = [None] * q
        for a in range(q):
            self.neg[a] = self._undigits([(-d) % p for d in self._digits(a)])
        for a in range(q):
            for b in range(q):
                self.add[a][b] = self._undigits(
                    [(x + y) % p for x, y in zip(self._digits(a), self._digits(b))])
        for a in range(q):
            for b in range(q):
                da, db = self._digits(a), self._digits(b)
                prod = [0] * (2 * m - 1)
                for i, x in enumerate(da):
                    if x:
                        for j, y in enumerate(db):
                            if y:
                                prod[i + j] = (prod[i + j] + x * y) % p
                for k in range(len(prod) - 1, m - 1, -1):
                    c = prod[k]
                    if c:
                        prod[k] = 0
                        for t in range(m + 1):
                            prod[k - m + t] = (prod[k - m + t] - c * self.poly[t]) % p
                self.mul[a][b] = self._undigits(prod[:m])
        self.one, self.zero = 1, 0
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
                    break

    def _digits(self, a):
        d = []
        for _ in range(self.m):
            d.append(a % self.p)
            a //= self.p
        return d

    def _undigits(self, d):
        v = 0
        for x in reversed(d):
            v = v * self.p + x
        return v

    def is_field(self):
        return all(self.inv[a] is not None for a in range(1, self.q))

    def pow_table(self, exponent):
        """Table a -> a^exponent."""
        out = [None] * self.q
        for a in range(self.q):
            acc, base, e = 1, a, exponent
            while e:
                if e & 1:
                    acc = self.mul[acc][base]
                base = self.mul[base][base]
                e >>= 1
            out[a] = acc
        return out


def isprime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def prime_power(q):
    """(p, m) with q = p^m, m >= 1."""
    for p in range(2, q + 1):
        if q % p or not isprime(p):
            continue
        m, x = 0, q
        while x % p == 0:
            x //= p
            m += 1
        if x == 1:
            return p, m
    raise ValueError("q=%d is not a prime power" % q)


def find_irreducible(p, m):
    """Monic irreducible of degree m over F_p, smallest by coefficient tuple."""
    for coeffs in itertools.product(range(p), repeat=m):
        poly = list(coeffs) + [1]
        if GF(p, m, poly).is_field():
            return poly
    raise RuntimeError("no irreducible of degree %d over F_%d" % (m, p))


_FIELDS = {}


def field(q):
    if q not in _FIELDS:
        p, m = prime_power(q)
        _FIELDS[q] = GF(p, m, find_irreducible(p, m))
    return _FIELDS[q]


def projective_points(F, dim, isotropic=None):
    """Canonical representatives of the 1-spaces of F^dim, optionally restricted."""
    q = F.q
    pts, seen = [], set()
    for v in itertools.product(range(q), repeat=dim):
        first = next((x for x in v if x != 0), None)
        if first is None:
            continue
        scale = F.inv[first]
        c = tuple(F.mul[scale][x] for x in v)
        if c in seen:
            continue
        if isotropic is not None and not isotropic(c):
            continue
        seen.add(c)
        pts.append(c)
    pts.sort()
    return pts


def check_srg(pts, adj, s, t, label):
    """Assert the GQ(s,t) point graph parameters, then return collinearity bitmasks."""
    v = len(pts)
    assert v == (s + 1) * (s * t + 1), (label, "points", v, (s + 1) * (s * t + 1))
    masks = []
    for i in range(v):
        mask = 0
        for j in range(v):
            if i != j and adj[i][j]:
                mask |= 1 << j
        assert bin(mask).count("1") == s * (t + 1), (label, "degree", i)
        masks.append(mask)
    full = (1 << v) - 1
    for i in range(v):
        m, j = masks[i], 0
        while m:
            if m & 1:
                assert bin(masks[i] & masks[j]).count("1") == s - 1, (label, "lambda", i, j)
            m >>= 1
            j += 1
        m, j = full & ~masks[i] & ~(1 << i), 0
        while m:
            if m & 1:
                assert bin(masks[i] & masks[j]).count("1") == t + 1, (label, "mu", i, j)
            m >>= 1
            j += 1
    return masks


def w3q(q):
    """W(3,q): points are all 1-spaces of a 4-dimensional symplectic space."""
    F = field(q)
    pts = projective_points(F, 4)

    def beta(x, y):
        t1 = F.mul[x[0]][y[1]]
        t2 = F.mul[x[1]][y[0]]
        t3 = F.mul[x[2]][y[3]]
        t4 = F.mul[x[3]][y[2]]
        return F.add[F.add[t1][t3]][F.neg[F.add[t2][t4]]]

    n = len(pts)
    adj = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            z = beta(pts[i], pts[j]) == 0
            adj[i][j] = adj[j][i] = z
    masks = check_srg(pts, adj, q, q, "W(3,%d)" % q)
    return {"name": "W(3,%d)" % q, "q": q, "points": pts, "collinear": masks,
            "s": q, "t": q, "field": F, "form": beta, "hermitian": False}


def hermitian(q):
    """H(3,q^2): points are the isotropic 1-spaces of a Hermitian 4-space over F_{q^2}."""
    F = field(q * q)
    conj = F.pow_table(q)

    def h(x, y):
        acc = 0
        for i in range(4):
            acc = F.add[acc][F.mul[conj[x[i]]][y[i]]]
        return acc

    pts = projective_points(F, 4, lambda v: h(v, v) == 0)
    n = len(pts)
    adj = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            z = h(pts[i], pts[j]) == 0
            adj[i][j] = adj[j][i] = z
    masks = check_srg(pts, adj, q * q, q, "H(3,%d)" % (q * q))
    return {"name": "H(3,%d)" % (q * q), "q": q, "points": pts, "collinear": masks,
            "s": q * q, "t": q, "field": F, "form": h, "hermitian": True}


def noncollinear(board):
    """Bitmask of the points NOT collinear to i (the cap graph, i excluded)."""
    v = len(board["points"])
    full = (1 << v) - 1
    col = board["collinear"]
    return [full & ~col[i] & ~(1 << i) for i in range(v)]


def quadric4(q):
    """Q(4,q) for odd q: points are the isotropic 1-spaces of x0^2 + x1x2 + x3x4.

    Two points of the quadric are collinear in the GQ exactly when their polar form
    vanishes, because Q(p + t r) = Q(p) + t beta(p,r) + t^2 Q(r).  Even q is not
    handled: the polar form of a quadratic form degenerates there, and Q(4,q) is
    then isomorphic to W(3,q) anyway.
    """
    assert q % 2 == 1, "use w3q for even q: Q(4,q) = W(3,q) there"
    F = field(q)
    inv2 = F.inv[F.add[1][1]]

    def Q(v):
        x0 = F.mul[v[0]][v[0]]
        x1 = F.mul[v[1]][v[2]]
        x2 = F.mul[v[3]][v[4]]
        return F.add[F.add[x0][x1]][x2]

    def beta(x, y):
        s = [F.add[x[i]][y[i]] for i in range(5)]
        t = F.add[F.add[Q(s)][F.neg[Q(x)]]][F.neg[Q(y)]]
        return F.mul[inv2][t]

    pts = projective_points(F, 5, lambda v: Q(v) == 0)
    n = len(pts)
    adj = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            z = beta(pts[i], pts[j]) == 0
            adj[i][j] = adj[j][i] = z
    masks = check_srg(pts, adj, q, q, "Q(4,%d)" % q)
    return {"name": "Q(4,%d)" % q, "q": q, "points": pts, "collinear": masks,
            "s": q, "t": q, "field": F, "form": beta, "hermitian": False}


def dual_board(board):
    """The line side of a GQ: vertices are lines, adjacency is meeting.

    A line is recovered as the isotropic points of a 2-space spanned by a collinear
    pair, which is legitimate because that span is totally isotropic.
    """
    F = board["field"]
    pts = board["points"]
    v = len(pts)
    seen = {}
    for i in range(v):
        m = board["collinear"][i]
        while m:
            bit = m & -m
            j = bit.bit_length() - 1
            m ^= bit
            if j < i:
                continue
            # points of span(p_i, p_j), canonicalised
            on = set()
            for a in range(F.q):
                for b in range(F.q):
                    if a == 0 and b == 0:
                        continue
                    w = [F.add[F.mul[a][pts[i][t]]][F.mul[b][pts[j][t]]] for t in range(len(pts[0]))]
                    first = next(x for x in w if x != 0)
                    sc = F.inv[first]
                    on.add(tuple(F.mul[sc][x] for x in w))
            seen[frozenset(on)] = True
    lines = sorted(seen.keys(), key=lambda s: sorted(s))
    idx = {p: i for i, p in enumerate(pts)}
    line_of_pt = []
    for s in lines:
        line_of_pt.append(frozenset(idx[p] for p in s))
    n = len(lines)
    adj = [[False] * n for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            if line_of_pt[a] & line_of_pt[b]:
                adj[a][b] = adj[b][a] = True
    expect = (board["t"] + 1) * (board["s"] * board["t"] + 1)
    assert n == expect, (n, expect)
    masks = check_srg(list(range(n)), adj, board["t"], board["s"], "dual(%s)" % board["name"])
    return {"name": "dual(%s)" % board["name"], "q": board["q"], "points": list(range(n)),
            "collinear": masks, "s": board["t"], "t": board["s"], "field": F,
            "form": None, "hermitian": False}


if __name__ == "__main__":
    for q in (2, 3, 4, 5):
        b = w3q(q)
        print(b["name"], len(b["points"]), "points, (s,t) =", b["s"], b["t"], "checked")
    for q in (2, 3):
        b = hermitian(q)
        print(b["name"], len(b["points"]), "points, (s,t) =", b["s"], b["t"], "checked")
