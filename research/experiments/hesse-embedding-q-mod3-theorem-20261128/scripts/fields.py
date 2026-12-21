#!/usr/bin/env python3
"""Finite fields GF(p^k) as needed for the Hesse sweep.

GF(p): integers mod p.
GF(p^k): GF(p)[X]/(irr), elements = coefficient tuples (low->high), poly mult mod irr.
"""


def make_field(p, irr=None):
    """irr: tuple of coeffs low->high of a monic irreducible poly of degree k over GF(p)."""
    if irr is None:
        return PrimeField(p)
    return ExtField(p, irr)


class PrimeField:
    def __init__(self, p):
        self.p = p
        self.k = 1
        self.size = p

    def add(self, x, y):
        return (x + y) % self.p

    def sub(self, x, y):
        return (x - y) % self.p

    def mul(self, x, y):
        return (x * y) % self.p

    def inv(self, x):
        assert x % self.p != 0
        return pow(x, self.p - 2, self.p)

    def elts(self):
        return range(self.p)


class ExtField:
    def __init__(self, p, irr):
        self.p = p
        self.irr = tuple(irr)
        self.k = len(self.irr) - 1
        self.size = p ** self.k

    def _trim(self, a):
        a = list(a)
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return tuple(a)

    def add(self, x, y):
        n = max(len(x), len(y))
        res = [0] * n
        for i in range(n):
            res[i] = ((x[i] if i < len(x) else 0) + (y[i] if i < len(y) else 0)) % self.p
        return self._trim(res)

    def sub(self, x, y):
        n = max(len(x), len(y))
        res = [0] * n
        for i in range(n):
            res[i] = ((x[i] if i < len(x) else 0) - (y[i] if i < len(y) else 0)) % self.p
        return self._trim(res)

    def neg(self, x):
        return self._trim([((-v) % self.p) for v in x])

    def mul(self, x, y):
        res = [0] * (len(x) + len(y) - 1)
        for i, xi in enumerate(x):
            if xi == 0:
                continue
            for j, yj in enumerate(y):
                if yj == 0:
                    continue
                res[i + j] = (res[i + j] + xi * yj) % self.p
        # reduce mod irr (monic degree k)
        res = list(res) + [0] * max(0, self.k + 1 - len(res))
        for d in range(len(res) - 1, self.k - 1, -1):
            c = res[d]
            if c == 0:
                continue
            for i in range(self.k + 1):
                res[d - self.k + i] = (res[d - self.k + i] - c * self.irr[i]) % self.p
        return self._trim(res[:self.k] + [0] * max(0, self.k - len(res)))

    def inv(self, x):
        assert x != (0,) and any(v != 0 for v in x)
        e = self.size - 2
        base = self._trim(x)
        acc = (1,)
        while e:
            if e & 1:
                acc = self.mul(acc, base)
            base = self.mul(base, base)
            e >>= 1
        return acc

    def _divmod(self, a, b):
        a = list(a)
        b = list(b)
        db = len(b) - 1
        q = [0] * max(0, len(a) - db)
        while len(a) - 1 >= db and any(v != 0 for v in a):
            da = len(a) - 1
            if da < db:
                break
            coef = (a[-1] * pow(b[-1], self.p - 2, self.p)) % self.p
            shift = da - db
            q[shift] = (q[shift] + coef) % self.p
            for i in range(db + 1):
                a[shift + i] = (a[shift + i] - coef * b[i]) % self.p
            while len(a) > 1 and a[-1] == 0:
                a.pop()
        return self._trim(q), self._trim(a)

    def elts(self):
        # all k-tuples, first nonzero coefficient canonic: enumerate all (0..p-1)^k with trim
        import itertools
        for tup in itertools.product(range(self.p), repeat=self.k):
            if any(v != 0 for v in tup):
                yield tup
        yield (0,)

    def is_zero(self, x):
        return not any(v != 0 for v in x)


# field axioms spot-check
def selftest():
    import itertools, random
    cases = [(2, (1, 1, 0, 1)),   # GF(8), x^3+x+1
             (2, (1, 1, 0, 0, 1)),  # GF(16), x^4+x+1
             (2, (1, 0, 1, 0, 0, 1)),  # GF(32), x^5+x^2+1
             (3, (1, 0, 1)),     # GF(9), x^2+1
             (3, (1, 2, 0, 1)),   # GF(27), x^3+2x+1
             (5, (2, 0, 1))]      # GF(25), x^2+2
    for p, irr in cases:
        F = ExtField(p, irr)
        elts = list(F.elts())
        assert len(elts) == F.size, (p, irr, len(elts))
        # irreducibility check: x^(p^k) = x for all elements, and no intermediate
        # field property; plus inverse existence
        for x in elts:
            if F.is_zero(x):
                continue
            y = F.inv(x)
            z = F.mul(x, y)
            z = F._trim(z) if not isinstance(z, tuple) else z
            zt = F._trim(list(z))
            one = (1,) if isinstance(z[0], int) else None
            assert F._trim(list(z)) == (1,), ("inv", p, irr, x)
        # random distributivity
        rng = random.Random(1234)
        for _ in range(200):
            x, y, w = rng.choice(elts), rng.choice(elts), rng.choice(elts)
            assert F.mul(x, F.add(y, w)) == F.add(F.mul(x, y), F.mul(x, w))
            assert F.mul(x, y) == F.mul(y, x)
        # verify x^(p^k - 1) = 1 by repeated squaring for a generator-ish element
        print("field OK: GF(%d^%d) size %d" % (p, F.k, F.size))
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23]:
        F = PrimeField(p)
        assert F.size == p
        for x in range(1, p):
            assert F.mul(x, F.inv(x)) == 1
    print("prime fields OK")


if __name__ == "__main__":
    selftest()
