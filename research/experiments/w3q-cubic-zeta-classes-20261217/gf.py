"""Exact finite-field arithmetic and point counting for cubic surfaces.

Why this module exists
----------------------
The arithmetic theorem this round tests has a geometric side: the point counts of
an explicit surface over F_q, F_{q^2}, F_{q^3}, ... must follow the trace sequence
of the isometry of its 27 lines.  That needs exact point counting in PG(3, q), for
q up to 125, without any floating point and without numpy.

Conventions
-----------
An element of GF(p^m) is an integer label 0..q-1 whose base-p digits are the
coordinates in the basis (1, alpha, ..., alpha^(m-1)) of GF(p)[alpha]/(f), with f
the modulus polynomial this module found for (p, m).  Modulus polynomials are
*searched for* and checked by Rabin's irreducibility test, never written down from
memory: the same integer coefficient list means a different surface in different
fields otherwise (round 131 measured 273 instead of 225 from exactly that).

All arithmetic is table driven, which is exact by construction and fast enough for
PG(3, 125) (1,968,876 points).
"""


# --------------------------------------------------------------------------
# Polynomial arithmetic over GF(p), as coefficient lists low to high
# --------------------------------------------------------------------------


def pnorm(f, p):
    f = [c % p for c in f]
    while f and f[-1] == 0:
        f.pop()
    return f


def pmul(f, g, p):
    if not f or not g:
        return []
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        if a == 0:
            continue
        for j, b in enumerate(g):
            if b:
                out[i + j] = (out[i + j] + a * b) % p
    return pnorm(out, p)


def _monic(m, p):
    """Scale m to leading coefficient 1.

    Both pmod and pdivmod subtract multiples of the divisor's leading coefficient;
    that is only correct for a monic divisor.  Without this normalisation a
    *constant* divisor such as [3] over GF(5) never cancels the leading term, and
    the reduction loop cycles through the nonzero residues forever (measured: the
    gcd in Rabin's test hung).  Normalising is harmless for a remainder ideal and
    for gcds, which are defined up to units.
    """
    m = pnorm(m, p)
    if not m:
        raise ZeroDivisionError("polynomial division by zero")
    if m[-1] != 1:
        inv = pow(m[-1], p - 2, p)
        m = [(c * inv) % p for c in m]
    return m


def pmod(f, m, p):
    f = pnorm(f, p)
    m = _monic(m, p)
    while len(f) >= len(m):
        shift = len(f) - len(m)
        c = f[-1]
        if c:
            for i in range(len(m)):
                f[shift + i] = (f[shift + i] - c * m[i]) % p
        f = pnorm(f, p)
        if len(f) >= len(m) and f[-1] == 0:
            break
    return pnorm(f, p)


def pdivmod(f, m, p):
    f = pnorm(f, p)
    m = _monic(m, p)
    q = [0] * max(0, len(f) - len(m) + 1)
    while len(f) >= len(m) and f:
        shift = len(f) - len(m)
        c = f[-1]
        if c == 0:
            f = pnorm(f[:-1], p)
            continue
        q[shift] = c
        for i in range(len(m)):
            f[shift + i] = (f[shift + i] - c * m[i]) % p
        f = pnorm(f, p)
    return pnorm(q, p), f


def pgcd(f, g, p):
    f, g = pnorm(f, p), pnorm(g, p)
    while g:
        _, r = pdivmod(f, g, p)
        f, g = g, r
    if f:
        inv = pow(f[-1], p - 2, p) if p > 1 else 1
        f = [(c * inv) % p for c in f]
    return f


def ppowmod(f, e, m, p):
    result = [1]
    base = pmod(f, m, p)
    while e:
        if e & 1:
            result = pmod(pmul(result, base, p), m, p)
        base = pmod(pmul(base, base, p), m, p)
        e >>= 1
    return result


def is_irreducible(f, p):
    """Rabin's test: f monic of degree m is irreducible over GF(p) iff

    x^(p^m) = x mod f, and gcd(x^(p^(m/r)) - x, f) = 1 for every prime r | m.
    """
    f = pnorm(f, p)
    m = len(f) - 1
    if m < 1:
        return False
    if m == 1:
        return True
    x = [0, 1]
    for r in _prime_factors(m):
        h = ppowmod(x, p ** (m // r), f, p)
        diff = pnorm([(h[i] if i < len(h) else 0) - (x[i] if i < len(x) else 0) for i in range(max(len(h), 2))], p)
        if len(pgcd(diff, f, p)) != 1:
            return False
    return ppowmod(x, p ** m, f, p) == pmod(x, f, p)


def _prime_factors(n):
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


def find_modulus(p, m):
    """The first monic irreducible of degree m over GF(p), searched in a fixed order.

    The search is over all monic polynomials of degree m with nonzero constant term,
    in increasing order of the coefficient vector, so the result is reproducible.
    """
    if m == 1:
        return [0, 1]
    for code in range(1, p ** m):
        digits = []
        t = code
        for _ in range(m):
            digits.append(t % p)
            t //= p
        # digits are the coefficients of x^0 .. x^(m-1); constant term must be nonzero
        if digits[0] == 0:
            continue
        f = digits + [1]
        if is_irreducible(f, p):
            return f
    raise RuntimeError("no irreducible of degree %d over GF(%d)" % (m, p))


def is_prime_power(n):
    for p in range(2, n + 1):
        if p * p > n and n > 1:
            return (n, 1)
        if n % p == 0:
            m, t = 0, n
            while t % p == 0:
                t //= p
                m += 1
            return (p, m) if t == 1 else None
    return None


# --------------------------------------------------------------------------
# The field
# --------------------------------------------------------------------------


class GF:
    """GF(p^m) with table arithmetic.  Elements are integer labels."""

    def __init__(self, p, m=None):
        if m is None:
            pm = is_prime_power(p)
            if pm is None:
                raise ValueError("%d is not a prime power" % p)
            p, m = pm
        self.p, self.m = p, m
        self.q = p ** m
        self.modulus = find_modulus(p, m)
        q = self.q
        # addition: coordinate-wise mod p
        self.add_t = [[0] * q for _ in range(q)] if q <= 130 else None
        if self.add_t is not None:
            for a in range(q):
                ra = self._coeffs(a)
                for b in range(q):
                    rb = self._coeffs(b)
                    v = 0
                    place = 1
                    for i in range(m):
                        v += ((ra[i] + rb[i]) % p) * place
                        place *= p
                    self.add_t[a][b] = v
            self.neg_t = [self.add_t[0][a] for a in range(q)]
            self.sub_t = [[self.add_t[a][self.neg_t[b]] for b in range(q)] for a in range(q)]
            self.mul_t = [[self._mul_raw(a, b) for b in range(q)] for a in range(q)]
            self.inv_t = [0] * q
            for a in range(1, q):
                for b in range(1, q):
                    if self.mul_t[a][b] == 1:
                        self.inv_t[a] = b
                        break
                if self.inv_t[a] == 0:
                    raise RuntimeError("field element %d has no inverse" % a)
        self.cube_t = [self.mul_t[a][self.mul_t[a][a]] for a in range(q)]

    def _coeffs(self, v):
        out = []
        for _ in range(self.m):
            out.append(v % self.p)
            v //= self.p
        return out

    def _mul_raw(self, a, b):
        ra, rb = self._coeffs(a), self._coeffs(b)
        prod = [0] * (2 * self.m - 1)
        for i in range(self.m):
            if ra[i] == 0:
                continue
            for j in range(self.m):
                if rb[j]:
                    prod[i + j] = (prod[i + j] + ra[i] * rb[j]) % self.p
        mod = self.modulus
        for i in range(len(prod) - 1, self.m - 1, -1):
            c = prod[i]
            if c:
                prod[i] = 0
                for k in range(self.m):
                    prod[i - self.m + k] = (prod[i - self.m + k] - c * mod[k]) % self.p
        v = 0
        place = 1
        for i in range(self.m):
            v += prod[i] * place
            place *= self.p
        return v

    def add(self, a, b):
        return self.add_t[a][b]

    def sub(self, a, b):
        return self.sub_t[a][b]

    def mul(self, a, b):
        return self.mul_t[a][b]

    def neg(self, a):
        return self.neg_t[a]

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError
        return self.inv_t[a]

    def pow(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul(r, a)
        return r

    def __repr__(self):
        return "GF(%d^%d)" % (self.p, self.m)

    def __eq__(self, other):
        return isinstance(other, GF) and (self.p, self.m) == (other.p, other.m)

    def __hash__(self):
        return hash((self.p, self.m))


# --------------------------------------------------------------------------
# Projective points and forms
# --------------------------------------------------------------------------


def projective_points(q):
    """All points of PG(3, q), in a canonical order, with q^3+q^2+q+1 entries.

    A point is generated once: at the first nonzero coordinate i, that coordinate
    is normalised to 1 and the later coordinates range over the field.
    """
    out = []
    for i in range(4):
        later = 4 - i - 1
        for rest in _tuples(q, later):
            v = [0, 0, 0, 0]
            v[i] = 1
            for j in range(later):
                v[i + 1 + j] = rest[j]
            out.append(tuple(v))
    return out


def _tuples(q, n):
    if n == 0:
        yield ()
        return
    for k in range(q ** n):
        out = []
        t = k
        for _ in range(n):
            out.append(t % q)
            t //= q
        yield tuple(out)


def monomials_of_degree_3():
    """Every exponent vector (e0,e1,e2,e3) with sum 3, in a fixed order."""
    out = []
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    if a + b + c + d == 3:
                        out.append((a, b, c, d))
    out.sort()
    return out


def evaluate(F, poly, v):
    """Evaluate the 4-variable homogeneous cubic `poly` (dict exponent -> coeff) at v."""
    total = 0
    for exp, coef in poly.items():
        term = coef
        for i in range(4):
            e = exp[i]
            for _ in range(e):
                term = F.mul(term, v[i])
        total = F.add(total, term)
    return total


def count_points(F, poly):
    """#X(F_q) for X = {poly = 0} in PG(3, F.q)."""
    q = F.q
    total = 0
    exps = list(poly.items())
    for v in projective_points(q):
        acc = 0
        for exp, coef in exps:
            term = coef
            for i in range(4):
                e = exp[i]
                if e == 1:
                    term = F.mul(term, v[i])
                elif e == 2:
                    term = F.mul(term, F.mul(v[i], v[i]))
                elif e == 3:
                    term = F.mul(term, F.cube_t[v[i]])
            acc = F.add(acc, term)
        if acc == 0:
            total += 1
    return total


def partials(poly):
    """The four partial derivatives, as dicts of degree-2 monomials."""
    out = []
    for i in range(4):
        d = {}
        for exp, coef in poly.items():
            if exp[i] == 0:
                continue
            ne = list(exp)
            ne[i] -= 1
            c = (coef * exp[i])
            d[tuple(ne)] = d.get(tuple(ne), 0) + c
        out.append(d)
    return out


def singular_over(F, poly):
    """A projective point where poly and all four partials vanish, or None.

    For a cubic surface over F_q the singular locus is a linear space, and a
    Galois-stable linear space is defined over F_q, so for an isolated double
    point a search over F_q is complete; a singular line is also F_q-rational.
    The search here is over F_q, and callers additionally search F_{q^2} as a
    check on that argument.
    """
    par = partials(poly)
    for v in projective_points(F.q):
        accs = 0
        for exp, coef in poly.items():
            term = coef
            for i in range(4):
                for _ in range(exp[i]):
                    term = F.mul(term, v[i])
            accs = F.add(accs, term)
        if accs != 0:
            continue
        ok = True
        for d in par:
            s = 0
            for exp, coef in d.items():
                term = coef % F.p
                for i in range(4):
                    for _ in range(exp[i]):
                        term = F.mul(term, v[i])
                s = F.add(s, term)
            if s != 0:
                ok = False
                break
        if ok:
            return v
    return None


def diagonal(a):
    """The diagonal cubic a_0 x_0^3 + ... + a_3 x_3^3 as a monomial dict."""
    poly = {}
    for i in range(4):
        e = [0, 0, 0, 0]
        e[i] = 3
        if a[i]:
            poly[tuple(e)] = a[i]
    return poly


def lift_poly(poly, source, target):
    """Base change of a form with coefficients in `source` to `target`.

    Coefficients are integers mod p, and GF(p) sits in every GF(p^m) as the
    constant subfield, so for a form defined over the prime field this is the
    identity on coefficients.  For a form over a larger field the coefficients
    are labels of `source`, and `embed` is needed; that case is refused rather
    than silently mis-evaluated.
    """
    if source.p != target.p:
        raise ValueError("different characteristics")
    if source.m != 1:
        raise ValueError("lift_poly handles only forms over the prime field")
    return {exp: coef % target.p for exp, coef in poly.items()}


# --------------------------------------------------------------------------
# Lines on a cubic surface
# --------------------------------------------------------------------------


def number_of_lines(q):
    """The number of lines in PG(3, q): (q^2+1)(q^2+q+1)."""
    return (q * q + 1) * (q * q + q + 1)


def _label_tuples(q, n):
    """Every tuple of n field labels, in a fixed order."""
    if n == 0:
        yield ()
        return
    for k in range(q ** n):
        out = []
        t = k
        for _ in range(n):
            out.append(t % q)
            t //= q
        yield tuple(out)


def count_lines(F, poly):
    """The number of lines of PG(3, F.q) lying on the cubic surface {poly = 0}.

    A line is the row space of a unique 2x4 matrix in reduced row echelon form with
    pivot columns i < j, so the lines are enumerated exactly once by the pair (i, j)
    and the free entries.  Containment is decided by evaluating the form at four
    points of the line: restricting a cubic form to a line gives a binary cubic, and
    a nonzero binary cubic cannot vanish at four distinct points of P^1.  The four
    parameters used are (1,0), (0,1), (1,1) and (1,2), which are distinct in every
    field (in characteristic 2 the label 2 is alpha, still different from 0 and 1).
    """
    q = F.q
    total = 0
    for i in range(4):
        for j in range(i + 1, 4):
            for a in _label_tuples(q, j - i - 1):
                for b in _label_tuples(q, 3 - j):
                    r1 = [0, 0, 0, 0]
                    r1[i] = 1
                    for t in range(j - i - 1):
                        r1[i + 1 + t] = a[t]
                    for t in range(3 - j):
                        r1[j + 1 + t] = b[t]
                    for c in _label_tuples(q, 3 - j):
                        r2 = [0, 0, 0, 0]
                        r2[j] = 1
                        for t in range(3 - j):
                            r2[j + 1 + t] = c[t]
                        if _line_on_surface(F, poly, r1, r2):
                            total += 1
    return total


def _line_on_surface(F, poly, r1, r2):
    """Whether the cubic form vanishes on the whole line spanned by r1 and r2."""
    two = 2 % F.q
    points = [r1, r2]
    points.append([F.add(r1[k], r2[k]) for k in range(4)])
    points.append([F.add(r1[k], F.mul(two, r2[k])) for k in range(4)])
    for v in points:
        if evaluate(F, poly, v) != 0:
            return False
    return True
