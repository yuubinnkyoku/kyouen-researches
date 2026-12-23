"""GF(2^n) table implementation for the even-q Coxeter torus norm model.

Elements are integers in [0, 2^n) interpreted as polynomials over GF(2)
(bit i = coefficient of x^i).  The multiplicative generator is the element
`2` (the class of x), so the field is defined by a *primitive* polynomial
of degree n.  Primitivity is verified in code (order of x is exactly
2^n - 1), which also forces irreducibility: if x has multiplicative order
2^n - 1 in GF(2)[x]/(poly) then poly is irreducible (a product of proper
factors of degrees d_i has unit group of order prod(2^d_i - 1) < 2^n - 1).
"""


def factorize(n):
    """Trial-division factorisation (n < 2**32 here, fine)."""
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def polymulmod(a, b, poly, n):
    res = 0
    while a:
        if a & 1:
            res ^= b
        a >>= 1
        b <<= 1
        if b >> n:
            b ^= poly
    return res


_PRIM_CACHE = {}


def find_primitive_poly(n):
    """Least primitive polynomial x^n + ... over GF(2) (numeric form)."""
    if n in _PRIM_CACHE:
        return _PRIM_CACHE[n]
    facs = factorize((1 << n) - 1)
    for low in range(1, 1 << n, 2):
        poly = (1 << n) | low
        order = (1 << n) - 1

        def powmod(e):
            r = 1
            base = 2
            while e:
                if e & 1:
                    r = polymulmod(r, base, poly, n)
                base = polymulmod(base, base, poly, n)
                e >>= 1
            return r

        if powmod(order) != 1:
            continue
        if any(powmod(order // f) == 1 for f in facs):
            continue
        _PRIM_CACHE[n] = poly
        return poly
    raise RuntimeError("no primitive polynomial found for n=%d" % n)


class GF2:
    def __init__(self, n, poly=None):
        self.n = n
        self.size = 1 << n
        self.order = self.size - 1
        self.poly = find_primitive_poly(n) if poly is None else poly
        exp = [0] * (2 * self.order)
        log = [-1] * self.size
        x = 1
        for i in range(self.order):
            exp[i] = x
            log[x] = i
            x <<= 1
            if x >> n:
                x ^= self.poly
        assert x == 1, "polynomial not primitive"
        for i in range(self.order, 2 * self.order):
            exp[i] = exp[i - self.order]
        self.exp = exp
        self.log = log
        # frobenius tables pow2[j][x] = x^(2^j)
        self.pow2 = []
        cur = list(range(self.size))
        for _ in range(n):
            self.pow2.append(cur)
            dlog = self.log
            order = self.order
            exp = self.exp
            cur = [exp[(dlog[v] * 2) % order] if v else 0 for v in cur]
        # absolute trace Tr_{GF(2^n)/GF(2)}
        tr = [0] * self.size
        for v in range(self.size):
            t = 0
            for j in range(n):
                t ^= self.pow2[j][v]
            tr[v] = t & 1
        self.tr2 = tr

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def inv(self, a):
        assert a != 0
        return self.exp[self.order - self.log[a]]

    def div(self, a, b):
        assert b != 0
        if a == 0:
            return 0
        return self.exp[self.log[a] - self.log[b]]

    def sqr(self, a):
        return self.pow2[1][a]

    def frob(self, a, j):
        return self.pow2[j % self.n][a]

    def trace(self, a):
        return self.tr2[a]
