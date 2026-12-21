"""Finite fields GF(p^m) and the incidence data of W(3,q) over them.

`spectrum_mip.py` builds W(3,q) with integer arithmetic mod q and a canonical
representative obtained from a modular inverse.  That is only correct when q is a
prime: mod 8 is a ring, so the builder refuses q = 8 (and q = 9).  This module
supplies a real extension field so the same geometry works for every prime power.

Elements of GF(p^m) are the integers 0 .. q-1 read as base-p digit vectors of
length m, i.e. i = sum_i d_i p^i represents d_0 + d_1 x + ... + d_{m-1} x^{m-1}
modulo the supplied irreducible polynomial.  Addition, multiplication, negation
and inversion are precomputed tables, so the geometry code only does table lookups.

The builder asserts the defining properties of GQ(q,q) rather than assuming them:
q^2+1 points per line, q^2+1 lines per point, any two points on at most one common
line, and any two lines meeting in at most one point.
"""

import itertools


class GF:
    """The field GF(p^m) given a monic irreducible polynomial over GF(p)."""

    def __init__(self, p, m, poly):
        assert len(poly) == m + 1 and poly[-1] == 1, "poly must be monic of degree m"
        self.p, self.m, self.poly = p, m, list(poly)
        self.q = p ** m
        q = self.q
        self.add = [[0] * q for _ in range(q)]
        self.mul = [[0] * q for _ in range(q)]
        self.neg = [0] * q
        self.inv = [None] * q
        # negation digit by digit: -a has digits (-d_i) mod p
        for a in range(q):
            self.neg[a] = self._undigits([(-d) % p for d in self._digits(a)])
        for a in range(q):
            for b in range(q):
                self.add[a][b] = self._undigits([
                    (x + y) % p for x, y in zip(self._digits(a), self._digits(b))])
        for a in range(q):
            for b in range(q):
                da, db = self._digits(a), self._digits(b)
                prod = [0] * (2 * m - 1)
                for i, x in enumerate(da):
                    if x:
                        for j, y in enumerate(db):
                            if y:
                                prod[i + j] = (prod[i + j] + x * y) % p
                # reduce modulo the monic poly of degree m
                for k in range(len(prod) - 1, m - 1, -1):
                    c = prod[k]
                    if c:
                        prod[k] = 0
                        for t in range(m + 1):
                            prod[k - m + t] = (prod[k - m + t] - c * self.poly[t]) % p
                self.mul[a][b] = self._undigits(prod[:m])
        self.one = self._undigits([1] + [0] * (m - 1))
        self.zero = 0
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == self.one:
                    self.inv[a] = b
                    break
            assert self.inv[a] is not None, f"{a} has no inverse"
        self.inv[self.zero] = None

    def _digits(self, a):
        d = []
        for _ in range(self.m):
            d.append(a % self.p)
            a //= self.p
        return d

    def _undigits(self, ds):
        v = 0
        for d in reversed(ds):
            v = v * self.p + d
        return v

    def sub(self, a, b):
        return self.add[a][self.neg[b]]

    def is_field(self):
        """Every nonzero element has an inverse and there is exactly one zero divisor."""
        return all(self.inv[a] is not None for a in range(1, self.q))


def build(F):
    """Points and lines of W(3,q) over the field F, as index sets."""
    q = F.q
    vecs = list(itertools.product(range(q), repeat=4))
    pts = []
    seen = set()
    for v in vecs:
        nz = next((x for x in v if x != 0), 0)
        if nz == 0:
            continue
        scale = F.inv[nz]
        c = tuple(F.mul[scale][x] for x in v)
        if c not in seen:
            seen.add(c)
            pts.append(c)
    pts.sort()
    n = (q * q + 1) * (q + 1)
    assert len(pts) == n, (len(pts), n)
    pos = {p: i for i, p in enumerate(pts)}

    def bilin(x, y):
        t1 = F.mul[x[0]][y[1]]
        t2 = F.mul[x[1]][y[0]]
        t3 = F.mul[x[2]][y[3]]
        t4 = F.mul[x[3]][y[2]]
        return F.sub(F.add[t1][t3], F.add[t2][t4])

    found = set()
    for i, p in enumerate(pts):
        for r in pts[i + 1:]:
            if bilin(p, r) != 0:
                continue
            on = set()
            for a, b in itertools.product(range(q), repeat=2):
                if a == 0 and b == 0:
                    continue
                v = []
                for k in range(4):
                    v.append(F.add[F.mul[a][p[k]]][F.mul[b][r[k]]])
                # canonicalise
                nz = next(x for x in v if x != 0)
                sc = F.inv[nz]
                on.add(pos[tuple(F.mul[sc][x] for x in v)])
            assert len(on) == q + 1, len(on)
            found.add(frozenset(on))
    lines = sorted(found, key=sorted)
    assert len(lines) == n, (len(lines), n)

    N = [[0] * n for _ in range(n)]
    for li, s in enumerate(lines):
        for p in s:
            N[li][p] = 1
    import numpy as np
    A = np.array(N, dtype=np.int32)
    assert A.sum(1).tolist() == [q + 1] * n
    assert A.sum(0).tolist() == [q + 1] * n
    AA = A @ A.T                      # AA[i][j] = |line i cap line j|
    assert set(np.diag(AA).tolist()) == {q + 1}
    off = AA[~np.eye(n, dtype=bool)]
    assert set(off.tolist()) <= {0, 1}, sorted(set(off.tolist()))
    assert int((off == 1).sum()) == n * (q + 1) * q
    return pts, lines, N


if __name__ == "__main__":
    # selftest: the standard irreducible polynomials
    f8 = GF(2, 3, [1, 1, 0, 1])      # x^3 + x + 1 over F_2
    f9 = GF(3, 2, [1, 0, 1])         # x^2 + 1 over F_3
    f4 = GF(2, 2, [1, 1, 1])         # x^2 + x + 1 over F_2
    for F, name in ((f4, "GF(4)"), (f8, "GF(8)"), (f9, "GF(9)")):
        assert F.is_field(), name
        for a in range(1, F.q):
            assert F.mul[a][F.inv[a]] == F.one
        for a in range(F.q):
            assert F.add[a][F.neg[a]] == 0
        print(f"{name}: field axioms on the tables OK (q={F.q})")
    for F in (f8, f9):
        pts, lines, N = build(F)
        print(f"W(3,{F.q}): {len(pts)} points, {len(lines)} lines, GQ verified")
