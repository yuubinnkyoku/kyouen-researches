"""W(3,q) over a general prime-power field, including even q.

The point of this module is even q.  For q odd, W(3,q) and Q(4,q) are different
generalised quadrangles and the two sides of the m-ovoid problem differ (K1663).
For q even, W(3,q) is isomorphic to Q(4,q), so the point side and the line side
must agree for every m.  That is a falsifiable prediction, and it has never been
tested here because every previous census used the odd-q builder.

Field arithmetic is generic: F_p[x]/(f) with f a monic irreducible given by its
coefficient list, elements packed as base-p integers.

Nothing here assumes q is prime or odd.
"""

from itertools import product

# monic irreducible polynomials as coefficient lists, low degree first
IRREDUCIBLES = {
    2: {1: [1, 1], 2: [1, 1, 1], 3: [1, 1, 0, 1]},          # x+1, x^2+x+1, x^3+x+1
    3: {1: [1, 1], 2: [1, 0, 1]},                            # x+1, x^2+1
}


class Field:
    def __init__(self, p, k):
        self.p = p
        self.k = k
        self.q = p ** k
        f = IRREDUCIBLES[p][k]
        assert len(f) == k + 1 and f[-1] == 1, f
        self.f = f

    # ---- element packing: base-p digits are the coefficients
    def digits(self, e):
        d = []
        for _ in range(self.k):
            d.append(e % self.p)
            e //= self.p
        return d

    def pack(self, ds):
        e = 0
        for c in reversed(ds):
            e = e * self.p + c
        return e

    def add(self, a, b):
        return self.pack([(x + y) % self.p for x, y in zip(self.digits(a), self.digits(b))])

    def neg(self, a):
        return self.pack([(-x) % self.p for x in self.digits(a)])

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        da, db = self.digits(a), self.digits(b)
        prod = [0] * (2 * self.k - 1)
        for i, x in enumerate(da):
            if x:
                for j, y in enumerate(db):
                    prod[i + j] = (prod[i + j] + x * y) % self.p
        # reduce modulo the monic irreducible f (degree k)
        for d in range(len(prod) - 1, self.k - 1, -1):
            c = prod[d]
            if c:
                prod[d] = 0
                for i in range(self.k + 1):
                    prod[d - self.k + i] = (prod[d - self.k + i] - c * self.f[i]) % self.p
        return self.pack(prod[: self.k])

    def inv(self, a):
        assert a != 0
        for b in range(1, self.q):
            if self.mul(a, b) == 1:
                return b
        raise ZeroDivisionError(a)

    def one(self):
        return 1

    def zero(self):
        return 0

    def selftest(self):
        els = list(range(self.q))
        assert all(self.add(e, 0) == e for e in els)
        assert all(self.mul(e, 1) == e for e in els)
        assert all(self.add(e, self.neg(e)) == 0 for e in els)
        assert all(self.mul(e, self.inv(e)) == 1 for e in range(1, self.q))
        assert all(self.mul(e, f) == self.mul(f, e) for e in els for f in els)
        assert all(
            self.mul(e, self.add(f, h)) == self.add(self.mul(e, f), self.mul(e, h))
            for e in els for f in els for h in els
        )
        assert all(
            self.mul(self.mul(e, f), h) == self.mul(e, self.mul(f, h))
            for e in els for f in els for h in els
        )
        # a nonzero a makes e -> a*e injective, hence every nonzero element is a
        # unit and the quotient ring really is a field
        for a in range(1, self.q):
            assert len({self.mul(a, e) for e in els}) == self.q, a
        return True


def form(F, u, v):
    """B(u,v) = u0 v1 - u1 v0 + u2 v3 - u3 v2.  Alternating in every characteristic."""
    a = F.mul(u[0], v[1])
    b = F.mul(u[1], v[0])
    c = F.mul(u[2], v[3])
    d = F.mul(u[3], v[2])
    return F.add(F.sub(a, b), F.sub(c, d))


def build_W(q):
    """Return (F, pts, idx, lines) for W(3,q) with q a prime power 4 or 8 here."""
    p = 2 if q in (2, 4, 8, 16) else 3
    k = {2: 1, 4: 2, 8: 3, 16: 4, 3: 1, 9: 2}[q]
    F = Field(p, k)
    F.selftest()

    pts, idx = [], {}
    for v in product(range(q), repeat=4):
        if not any(v):
            continue
        first = next(i for i, c in enumerate(v) if c)
        inv = F.inv(v[first])
        w = tuple(F.mul(c, inv) for c in v)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(w)
    n = len(pts)

    def hyperplane_basis(v):
        cs = [form(F, v, e) for e in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]]
        piv = next(i for i, c in enumerate(cs) if c)
        others = [i for i in range(4) if i != piv]
        basis = []
        for i in others:
            w = [0, 0, 0, 0]
            w[i] = 1
            w[piv] = F.mul(F.neg(cs[i]), F.inv(cs[piv]))
            basis.append(tuple(w))
        return basis

    def span_points(p, w):
        out = set()
        for s in range(q):
            z = tuple(F.add(p[i], F.mul(s, w[i])) for i in range(4))
            if not any(z):
                continue
            first = next(i for i, c in enumerate(z) if c)
            inv = F.inv(z[first])
            out.add(idx[tuple(F.mul(c, inv) for c in z)])
        first = next(i for i, c in enumerate(w) if c)
        inv = F.inv(w[first])
        out.add(idx[tuple(F.mul(c, inv) for c in w)])
        return frozenset(out)

    lines = set()
    for p in pts:
        b1, b2, _b3 = hyperplane_basis(p)
        cands = [b2] + [tuple(F.add(b1[i], F.mul(t, b2[i])) for i in range(4))
                        for t in range(q)]
        for w in cands:
            if not any(w):
                continue
            s = span_points(p, w)
            if len(s) == q + 1:
                lines.add(s)
    lines = sorted(lines, key=lambda s: tuple(sorted(s)))
    return F, pts, idx, lines


def check(q):
    F, pts, idx, lines = build_W(q)
    n = len(pts)
    assert n == (q + 1) * (q * q + 1), (q, n)
    assert len(lines) == n, (q, len(lines))
    assert all(len(L) == q + 1 for L in lines), "line size"
    deg = [0] * n
    for L in lines:
        for p in L:
            deg[p] += 1
    assert all(d == q + 1 for d in deg), "lines per point"
    # every line really is totally isotropic
    for L in lines:
        Ls = sorted(L)
        for a in Ls:
            for b in Ls:
                if a != b:
                    assert form(F, pts[a], pts[b]) == 0, "line not isotropic"
    return n, len(lines)


if __name__ == "__main__":
    for q in (4, 8):
        n, m = check(q)
        print(f"q={q}: points={n} lines={m} ok")
