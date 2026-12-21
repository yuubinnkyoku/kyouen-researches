"""One field type for every finite field the arithmetic law needs: GF(p^m).

Elements are ints 0..q-1, read as base-p digit vectors, so addition is
digitwise addition mod p and multiplication is polynomial multiplication
followed by reduction modulo a chosen irreducible polynomial.  The reduction
polynomial is *searched for and then verified irreducible by Rabin's test*
rather than assumed: a wrong modulus silently gives a ring, and every count
downstream would still look like a number.

The previous experiments carried separate PrimeField and BinaryField classes
with separate code paths.  The arithmetic defect law is characteristic-blind,
so a single path is the point: nothing here can accidentally depend on the
characteristic.
"""


# ---- polynomial arithmetic over F_p, coefficient lists low degree first ----

def _trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def _padd(a, b, p):
    n = max(len(a), len(b))
    return _trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p
                  for i in range(n)])


def _psub(a, b, p):
    n = max(len(a), len(b))
    return _trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p
                  for i in range(n)])


def _pmul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % p
    return _trim(out)


def _pmod(a, b, p):
    a = _trim(a)
    b = _trim(b)
    if b == [0]:
        raise ZeroDivisionError("polynomial division by zero")
    db = len(b) - 1
    lead_inv = pow(b[-1], p - 2, p)
    while len(a) - 1 >= db and a != [0]:
        shift = len(a) - 1 - db
        c = a[-1] * lead_inv % p
        for j in range(len(b)):
            a[shift + j] = (a[shift + j] - c * b[j]) % p
        a = _trim(a)
    return a


def _pmulmod(a, b, f, p):
    return _pmod(_pmul(a, b, p), f, p)


def _ppowmod(a, e, f, p):
    r = [1]
    a = _pmod(a, f, p)
    while e:
        if e & 1:
            r = _pmulmod(r, a, f, p)
        a = _pmulmod(a, a, f, p)
        e >>= 1
    return r


def _pgcd(a, b, p):
    a, b = _trim(a), _trim(b)
    while b != [0]:
        a, b = b, _pmod(a, b, p)
    return a


def _prime_factors(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def is_irreducible(f, p):
    """Rabin: monic f of degree m is irreducible iff x^(p^m) = x mod f and
    gcd(f, x^(p^(m/l)) - x) = 1 for every prime l dividing m."""
    f = _trim(f)
    if len(f) - 1 <= 0:
        return False
    if len(f) - 1 == 1:
        return True
    m = len(f) - 1
    x = [0, 1]
    if _ppowmod(x, p ** m, f, p) != _pmod(x, f, p):
        return False
    for l in _prime_factors(m):
        h = _pmod(_psub(_ppowmod(x, p ** (m // l), f, p), x, p), f, p)
        if len(_pgcd(f, h, p)) != 1:
            return False
    return True


class GF:
    def __init__(self, p, m=1):
        if m < 1:
            raise ValueError("m must be positive")
        self.p, self.m = p, m
        self.char = p
        self.q = p ** m
        self.zero, self.one = 0, 1
        self._digits = [[(x // p ** i) % p for i in range(m)] for x in range(self.q)]
        self.modulus = self._search_modulus()
        if self.q <= 400:
            self._mul_table = [[self._raw_mul(a, b) for b in range(self.q)]
                               for a in range(self.q)]
        else:
            self._mul_table = None
        self._inv = None
        self._cube = None
        self._check_axioms()

    # ----- structure ----------------------------------------------------
    def _coeffs(self, x):
        return [(x // self.p ** i) % self.p for i in range(self.m)]

    def _from_coeffs(self, coeffs):
        x = 0
        for i, c in enumerate(coeffs[:self.m]):
            x += (c % self.p) * self.p ** i
        return x

    def _raw_mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        if self.m == 1:
            return (a * b) % self.p
        return self._from_coeffs(_pmulmod(self._coeffs(a), self._coeffs(b),
                                          self.modulus, self.p))

    def _search_modulus(self):
        if self.m == 1:
            return None
        for low in range(self.p ** self.m):
            f = [(low // self.p ** i) % self.p for i in range(self.m)] + [1]
            if is_irreducible(f, self.p):
                return f
        raise ValueError("no irreducible polynomial of degree %d over F_%d"
                         % (self.m, self.p))

    def _check_axioms(self):
        if self.m == 1:
            return
        if is_irreducible(self.modulus, self.p) is not True:
            raise ValueError("modulus is not irreducible")
        for a in range(self.q):
            if self.mul(a, 1) != a:
                raise ValueError("unit is broken")
        for a in range(min(self.q, 60)):
            for b in range(min(self.q, 60)):
                if self.mul(a, b) != self.mul(b, a):
                    raise ValueError("multiplication is not commutative")
        if len({self.mul(1, a) for a in range(self.q)}) != self.q:
            raise ValueError("multiplication by 1 is not a bijection")

    # ----- arithmetic ---------------------------------------------------
    def add(self, a, b):
        if self.m == 1:
            return (a + b) % self.p
        return self._from_coeffs([(x + y) % self.p for x, y
                                  in zip(self._digits[a], self._digits[b])])

    def sub(self, a, b):
        if self.m == 1:
            return (a - b) % self.p
        return self._from_coeffs([(x - y) % self.p for x, y
                                  in zip(self._digits[a], self._digits[b])])

    def neg(self, a):
        return self.sub(self.zero, a)

    def mul(self, a, b):
        if self._mul_table is not None:
            return self._mul_table[a][b]
        return self._raw_mul(a, b)

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError("0 has no inverse")
        if self._inv is None:
            self._inv = [0] * self.q
            for x in range(1, self.q):
                self._inv[x] = next(y for y in range(1, self.q)
                                    if self.mul(x, y) == self.one)
        return self._inv[a]

    def div(self, a, b):
        return self.mul(a, self.inv(b))

    def pow(self, a, e):
        r = self.one
        a %= self.q
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def frobenius(self, a, e=1):
        """a -> a^(p^e), the e-fold p-power map."""
        out = a
        for _ in range(e):
            out = self.pow(out, self.p)
        return out

    def cube(self, a):
        if self._cube is None:
            self._cube = [self.mul(self.mul(x, x), x) for x in range(self.q)]
        return self._cube[a]

    def elements(self):
        return range(self.q)

    def __repr__(self):
        return "F_%d" % self.q


def _factor_prime_power(q):
    if q < 2:
        raise ValueError("q must be at least 2")
    for p in range(2, q + 1):
        if q % p == 0:
            m, n = 0, q
            while n % p == 0:
                n //= p
                m += 1
            if n != 1:
                raise ValueError("%d is not a prime power" % q)
            return p, m
    raise ValueError("%d is not a prime power" % q)


_CACHE = {}


def gf(q):
    """Cached GF(q); the irreducible-polynomial search is not repeated."""
    if q not in _CACHE:
        p, m = _factor_prime_power(q)
        _CACHE[q] = GF(p, m)
    return _CACHE[q]


def is_prime_power(q):
    try:
        _factor_prime_power(q)
        return True
    except ValueError:
        return False
