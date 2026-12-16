"""The two kinds of field the coverage law needs: F_p and F_{2^m}.

The law itself is characteristic-blind, so both kinds have to enter the same
code path.  A field is an object with add/sub/mul/inv and a list of elements;
every arithmetic entry point takes the field as its first argument.
"""


class PrimeField:
    """F_p, elements 0..p-1."""

    def __init__(self, p):
        self.p = p
        self.q = p
        self.char = p
        self.zero = 0
        self.one = 1
        self._inv = [0] + [pow(x, p - 2, p) for x in range(1, p)]

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def neg(self, a):
        return (-a) % self.p

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError("0 has no inverse")
        return self._inv[a]

    def elements(self):
        return range(self.p)

    def __repr__(self):
        return "F_%d" % self.p


class BinaryField:
    """F_{2^m}, elements encoded as bit vectors, so addition is xor.

    The reduction polynomial is passed in rather than guessed: an irreducible
    polynomial of the wrong degree silently produces a ring, and every count
    downstream would still look like a number.
    """

    def __init__(self, m, modulus):
        self.m = m
        self.q = 1 << m
        self.char = 2
        self.zero = 0
        self.one = 1
        self.modulus = modulus
        if modulus.bit_length() != m + 1:
            raise ValueError("modulus must have degree %d" % m)
        self._mul = [[self._raw_mul(a, b) for b in range(self.q)]
                     for a in range(self.q)]
        self._inv = [0] * self.q
        for a in range(1, self.q):
            for b in range(1, self.q):
                if self._mul[a][b] == 1:
                    self._inv[a] = b
                    break
            else:
                raise ValueError("field axiom failed: %d is not invertible" % a)

    def _raw_mul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> self.m:
                a ^= self.modulus
        return r

    def add(self, a, b):
        return a ^ b

    def sub(self, a, b):
        return a ^ b

    def mul(self, a, b):
        return self._mul[a][b]

    def neg(self, a):
        return a

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError("0 has no inverse")
        return self._inv[a]

    def elements(self):
        return range(self.q)

    def __repr__(self):
        return "F_%d" % self.q


def prime(p):
    return PrimeField(p)


def binary(m, modulus):
    return BinaryField(m, modulus)


# x^2 + x + 1, x^4 + x + 1, x^6 + x + 1: all irreducible over F_2.
GF4 = (2, 0b111)
GF16 = (4, 0b10011)
GF64 = (6, 0b1000011)
