"""Finite fields GF(p^k) built from scratch.

No external libraries, no sympy.  An element of GF(p^k) is an integer in
range(q) whose base-p digits are the coefficients (low degree first) of a
polynomial over GF(p) taken modulo a fixed monic irreducible polynomial of
degree k.  For k == 1 the reduction is the plain residue modulo p.

Design decisions that matter for later code:

  * add(a, b), sub(a, b), neg(a), mul(a, b), inv(a) are total functions on
    element codes, and are precomputed as full q x q tables (q <= 256 here).
  * `zero` = 0 and `one` = 1 as element codes, for every p and k, because the
    constant polynomial 1 has code 1.
  * `ch` is the characteristic, used by callers that need to know whether
    3 == 0 or 2 == 0 in the field.
"""

from __future__ import annotations


class GaloisField:
    """GF(p^k) with self-contained arithmetic."""

    def __init__(self, p, k=1):
        p = int(p)
        k = int(k)
        if p < 2:
            raise ValueError("p must be prime >= 2")
        if k < 1:
            raise ValueError("k must be >= 1")
        self.p = p
        self.k = k
        self.q = p ** k
        self.name = "GF(%d)" % self.q if k > 1 else "GF(%d)" % p
        self.modulus = None if k == 1 else self._find_irreducible()
        # characteristic: the additive order of 1
        self.ch = p
        self._build_tables()
        # sanity: is 3 zero / is 2 zero in this field?
        self.three_is_zero = (p == 3)
        self.two_is_zero = (p == 2)

    # ------------------------------------------------------------------ codec
    def digits(self, a):
        """Base-p digits of the element code, low degree first."""
        out = []
        x = a
        for _ in range(self.k):
            out.append(x % self.p)
            x //= self.p
        return out

    def encode(self, coeffs):
        """Inverse of digits(): coeffs low degree first -> element code."""
        v = 0
        for i in range(len(coeffs) - 1, -1, -1):
            v = v * self.p + (coeffs[i] % self.p)
        return v

    def show(self, a):
        """Human readable element, e.g. 'w' or '2w+1' for GF(4)/GF(8)."""
        if self.k == 1:
            return str(a)
        d = self.digits(a)
        if all(c == 0 for c in d):
            return "0"
        names = ["1"]
        if self.k > 1:
            names += ["w", "w2", "w3", "w4"]
        parts = []
        for i in range(self.k - 1, -1, -1):
            c = d[i]
            if c == 0:
                continue
            coef = "" if (c == 1 and i > 0) else str(c)
            if i == 0:
                parts.append(str(c))
            else:
                parts.append(coef + names[i])
        return "+".join(parts) if parts else "0"

    def show_vec(self, v):
        return "(" + ", ".join(self.show(a) for a in v) + ")"

    # ---------------------------------------------------------- polynomial ops
    def _poly_mul(self, a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        res[i + j] = (res[i + j] + ai * bj) % self.p
        return res

    def _poly_divmod(self, a, b):
        """Divide polynomials (lists, low degree first) with b monic."""
        p = self.p
        a = a[:]
        db = len(b) - 1
        while db > 0 and b[db] == 0:
            db -= 1
        out = [0] * max(1, len(a) - db)
        for i in range(len(a) - 1, db - 1, -1):
            c = a[i] % p
            if c == 0:
                continue
            sh = i - db
            out[sh] = c
            for j in range(db + 1):
                a[sh + j] = (a[sh + j] - c * b[j]) % p
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return out, a

    def _is_irreducible(self, poly):
        """Trial division by every monic polynomial of degree 1..k//2."""
        k = len(poly) - 1
        for d in range(1, k // 2 + 1):
            # enumerate ALL monic polys of degree d over GF(p), including x^d
            for code in range(self.p ** d):
                div = [(code // self.p ** j) % self.p for j in range(d)] + [1]
                _, rem = self._poly_divmod(poly, div)
                if len(rem) == 1 and rem[0] == 0:
                    return False
        return True

    def _find_irreducible(self):
        k = self.k
        for code in range(self.p ** k):
            coeffs = [(code // self.p ** j) % self.p for j in range(k)] + [1]
            if self._is_irreducible(coeffs):
                return coeffs
        raise RuntimeError("no irreducible polynomial of degree %d over GF(%d)" % (k, self.p))

    # --------------------------------------------------------------- tables
    def _build_tables(self):
        p, k, q = self.p, self.k, self.q
        if k == 1:
            add = [[(a + b) % p for b in range(q)] for a in range(q)]
            mul = [[(a * b) % p for b in range(q)] for a in range(q)]
            neg = [(-a) % p for a in range(q)]
        else:
            add = [[0] * q for _ in range(q)]
            mul = [[0] * q for _ in range(q)]
            neg = [0] * q
            digs = [self.digits(a) for a in range(q)]
            for a in range(q):
                da = digs[a]
                neg[a] = self.encode([(-c) % p for c in da])
                for b in range(q):
                    db = digs[b]
                    add[a][b] = self.encode([(da[i] + db[i]) % p for i in range(k)])
            mod = self.modulus
            for a in range(q):
                da = digs[a]
                for b in range(q):
                    prod = self._poly_mul(da, digs[b])
                    # reduce mod (monic) modulus of degree k
                    r = prod[:] + [0] * (k + 1 - len(prod)) if len(prod) < k + 1 else prod[:]
                    for i in range(len(r) - 1, k - 1, -1):
                        c = r[i] % p
                        if c:
                            r[i] = 0
                            for j in range(k + 1):
                                r[i - k + j] = (r[i - k + j] - c * mod[j]) % p
                    mul[a][b] = self.encode([x % p for x in r[:k]])
        self.add_table = add
        self.mul_table = mul
        self.neg_table = neg
        # inverse table by brute force (q is tiny)
        inv = [None] * q
        inv[0] = None
        for a in range(1, q):
            for b in range(1, q):
                if mul[a][b] == 1:
                    inv[a] = b
                    break
            if inv[a] is None:
                raise RuntimeError("no inverse for %d in %s" % (a, self.name))
        self.inv_table = inv
        self.zero = 0
        self.one = 1

    # ------------------------------------------------------------- arithmetic
    def add(self, a, b):
        return self.add_table[a][b]

    def neg(self, a):
        return self.neg_table[a]

    def sub(self, a, b):
        return self.add_table[a][self.neg_table[b]]

    def mul(self, a, b):
        return self.mul_table[a][b]

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError("0 has no inverse")
        return self.inv_table[a]

    def div(self, a, b):
        return self.mul_table[a][self.inv_table[b]]

    def pow(self, a, n):
        if n < 0:
            return self.pow(self.inv(a), -n)
        r = self.one
        base = a
        while n:
            if n & 1:
                r = self.mul(r, base)
            base = self.mul(base, base)
            n >>= 1
        return r

    def elements(self):
        return range(self.q)

    def nonzero(self):
        return range(1, self.q)

    def is_zero(self, a):
        return a == 0

    def third_roots_of_unity(self):
        """All a with a^3 == 1 (includes 1 itself)."""
        return [a for a in range(1, self.q) if self.pow(a, 3) == self.one]

    def __repr__(self):
        return "%s (p=%d, k=%d, modulus=%s)" % (self.name, self.p, self.k, self.modulus)


def gf(q):
    """GF(q) for q a prime power; factor q by trial division."""
    n = int(q)
    p = None
    for d in range(2, n + 1):
        if n % d == 0:
            # d is the smallest prime factor
            p = d
            break
    if p is None:
        raise ValueError("bad q")
    k = 0
    m = n
    while m % p == 0:
        m //= p
        k += 1
    if m != 1:
        raise ValueError("q=%d is not a prime power" % q)
    return GaloisField(p, k)
