"""The arithmetic defect law and the blow-up construction.

Law.  A smooth cubic surface X over F_q is the blow-up of PG(2,q) at a
Galois-stable set S of 6 points in general position.  Every F_q-point of X maps
to an F_q-point of the plane, and the fibre over a plane point y is one point if
y is not a base point and a whole PG(1,q) (q+1 points) if y is a rational base
point.  Hence with m = #S(F_q),

    #X(F_q) = (q^2+q+1 - m) + m(q+1) = q^2 + q + 1 + m q.

Writing #X = 1 + q^2 + q t gives t = m+1.  A non-rational base point has a
Galois orbit of size at least 2, so the non-rational part has size 6-m in
{0,2,3,4,5,6}: m ranges over {0,1,2,3,4,6} and never 5.  Hence t is never 6 and
q^2+6q+1 is not the point count of any smooth cubic surface.

Construction.  Six plane points give the 4-dimensional space V of plane cubics
through them; (f_0:...:f_3) sends the plane to a cubic surface in PG(3).
Eliminating gives its equation, which is then counted directly -- so the law is
tested against a surface whose equation is known explicitly.
"""

from toolkit import (normalise, points, nullspace, exponents, monomials)


# ---- the law's arithmetic ---------------------------------------------------

def orbit_sizes(n, minimum=2):
    """All multisets of orbit sizes >= minimum summing to n."""
    if n == 0:
        yield []
        return
    for first in range(minimum, n + 1):
        for rest in orbit_sizes(n - first, minimum):
            if rest and first > rest[0]:
                continue
            yield [first] + rest


def rational_counts():
    """m = #S(F_q) for a Galois-stable 6-element set S, over all orbit shapes."""
    out = set()
    for nonrat in range(0, 7):
        for _ in orbit_sizes(nonrat):
            out.add(6 - nonrat)
    return sorted(out)


def allowed_traces():
    return [m + 1 for m in rational_counts()]


def point_count(q, m):
    return q * q + q + 1 + m * q


def trace_of(m):
    return m + 1


def split_count(q):
    return q * q + 7 * q + 1


def possible_counts(q):
    return sorted({point_count(q, m) for m in rational_counts()})


def forbidden_count(q):
    """q^2 + 6q + 1: what t = 6 would give, i.e. m = 5."""
    return q * q + 6 * q + 1


def lower_bound(q):
    return q * q + q + 1


def weil_lower_bound(q):
    return q * q - 7 * q + 1


def is_prime_power(q):
    if q < 2:
        return False
    p = 2
    while p * p <= q:
        if q % p == 0:
            n, m = q, 0
            while n % p == 0:
                n //= p
                m += 1
            return n == 1
        p += 1
    return True


# ---- cubic forms over GF(q) -------------------------------------------------

def cubic_terms():
    return exponents(4, 3)


def cubic_random(F, rng):
    return {e: rng.choice(list(F.elements())) for e in cubic_terms()}


def cubic_eval(F, coeffs, x):
    total = F.zero
    for e, c in coeffs.items():
        if c == F.zero:
            continue
        t = c
        for xi, ei in zip(x, e):
            if ei:
                t = F.mul(t, F.pow(xi, ei))
        total = F.add(total, t)
    return total


def count_points(F, coeffs):
    if _is_diagonal(coeffs):
        return _count_diagonal(F, coeffs)
    return sum(1 for p in points(F, 4) if cubic_eval(F, coeffs, p) == F.zero)


def _is_diagonal(coeffs):
    return all(e.count(3) == 1 for e in coeffs)


def _count_diagonal(F, coeffs):
    """#solutions of sum a_i x_i^3 = 0 by convolving cube tables, then divide
    by |F^*|: the equation is scaling-invariant because (lx)^3 = l^3 x^3 and
    l^3 = 1 is not needed -- we divide, not estimate."""
    weights = [coeffs.get(tuple(3 if j == i else 0 for j in range(4)), F.zero)
               for i in range(4)]
    tables = []
    for a in weights:
        t = {}
        for x in F.elements():
            v = F.mul(a, F.cube(x))
            t[v] = t.get(v, 0) + 1
        tables.append(t)
    acc = {F.zero: 1}
    for t in tables:
        new = {}
        for u, cu in acc.items():
            for v, cv in t.items():
                w = F.add(u, v)
                new[w] = new.get(w, 0) + cu * cv
        acc = new
    total = acc.get(F.zero, 0) - 1            # drop the zero vector
    if total % (F.q - 1) != 0:
        raise ValueError("diagonal count is not divisible by q-1")
    return total // (F.q - 1)


def partial(F, coeffs, i):
    out = {}
    for e, c in coeffs.items():
        if e[i] == 0:
            continue
        ne = list(e)
        ne[i] -= 1
        out[tuple(ne)] = F.mul(c, e[i] % F.char)
    return out


def is_smooth(F, coeffs, extensions=1):
    """No common zero of the four partials over PG(3, F_{q^k}), k <= extensions."""
    partials = [partial(F, coeffs, i) for i in range(4)]
    for k in range(1, extensions + 1):
        E = Ext(F, k)
        embedded = [{e: _embed(E, c) for e, c in form.items()} for form in partials]
        for p in ext_points(E, 4):
            if all(_ext_eval(E, form, p) == E.zero for form in embedded):
                return False
    return True


def _embed(E, c):
    return (c,) + tuple([E.base.zero] * (E.k - 1))


def _ext_eval(E, form, p):
    total = E.zero
    for e, c in form.items():
        t = c
        for xi, ei in zip(p, e):
            if ei:
                t = E.mul(t, E.pow(xi, ei))
        total = E.add(total, t)
    return total


# ---- F_{q^k} as k-tuples over GF(q) ----------------------------------------

class Ext:
    def __init__(self, F, k):
        self.base = F
        self.q = F.q
        self.k = k
        self.char = F.char
        self.zero = tuple([F.zero] * k)
        self.one = tuple([F.one] + [F.zero] * (k - 1))
        self.modulus = ((F.zero, F.one) if k == 1 else self._find_modulus())

    def _find_modulus(self):
        F, k = self.base, self.k
        import itertools
        for coeffs in itertools.product(F.elements(), repeat=k):
            f = list(coeffs) + [F.one]
            if k <= 3:
                # for degree 2 and 3 irreducible <=> no root in F_q
                if not any(self._eval_poly(f, x) == F.zero for x in F.elements()):
                    return tuple(f)
            else:
                raise NotImplementedError("only k <= 3 supported")
        raise ValueError("no irreducible polynomial of degree %d over %r"
                         % (k, self.base))

    def _eval_poly(self, f, x):
        F = self.base
        val = F.zero
        for i, c in enumerate(f):
            val = F.add(val, F.mul(c, F.pow(x, i)))
        return val

    def add(self, a, b):
        return tuple(self.base.add(x, y) for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple(self.base.sub(x, y) for x, y in zip(a, b))

    def neg(self, a):
        return self.sub(self.zero, a)

    def mul(self, a, b):
        F, k = self.base, self.k
        out = [F.zero] * (2 * k - 1)
        for i, x in enumerate(a):
            if x != F.zero:
                for j, y in enumerate(b):
                    if y != F.zero:
                        out[i + j] = F.add(out[i + j], F.mul(x, y))
        for i in range(len(out) - 1, k - 1, -1):
            c = out[i]
            if c != F.zero:
                for j in range(k + 1):
                    out[i - k + j] = F.sub(out[i - k + j],
                                           F.mul(c, self.modulus[j]))
        return tuple(out[:k])

    def elements(self):
        import itertools
        return list(itertools.product(self.base.elements(), repeat=self.k))

    def inv(self, a):
        for b in self.elements():
            if self.mul(a, b) == self.one:
                return b
        raise ZeroDivisionError("not invertible")

    def pow(self, a, e):
        r = self.one
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def frobenius(self, a):
        return self.pow(a, self.q)

    def __repr__(self):
        return "F_%d^%d" % (self.q, self.k)


def ext_points(E, n=4):
    import itertools
    out = set()
    for v in itertools.product(E.elements(), repeat=n):
        if any(x != E.zero for x in v):
            inv = E.inv(next(x for x in v if x != E.zero))
            out.add(tuple(E.mul(c, inv) for c in v))
    return sorted(out)


def ext_det3(E, a, b, c):
    m = [list(a), list(b), list(c)]
    t1 = E.mul(m[0][0], E.sub(E.mul(m[1][1], m[2][2]), E.mul(m[1][2], m[2][1])))
    t2 = E.mul(m[0][1], E.sub(E.mul(m[1][0], m[2][2]), E.mul(m[1][2], m[2][0])))
    t3 = E.mul(m[0][2], E.sub(E.mul(m[1][0], m[2][1]), E.mul(m[1][1], m[2][0])))
    return E.add(E.sub(t1, t2), t3)


# ---- six plane points -> cubic surface --------------------------------------

def plane_monomials(degree=3):
    return monomials(degree, 3)


def _eval_plane_monomial(E, mono, p):
    out = E.one
    for xi, ei in zip(p, mono):
        if ei:
            out = E.mul(out, E.pow(xi, ei))
    return out


def condition_rows(F, reps, monos):
    """Rows of the F_q-linear conditions 'form vanishes on the whole orbit'.

    reps is a list of (E, point) pairs, one per Galois orbit; a point of degree
    k = E.k contributes k rows, one per F_q-coordinate.  Evaluating every orbit
    in its own field is what makes mixed orbit shapes correct: an earlier
    version evaluated all points in the field of the last orbit built, which
    silently produced a different surface.
    """
    rows = []
    for E, p in reps:
        vals = [_eval_plane_monomial(E, m, p) for m in monos]
        for coord in range(E.k):
            rows.append([vals[m][coord] for m in range(len(monos))])
    return rows


def cubic_space(F, reps):
    """F_q-basis of the plane cubics through S, given one representative per orbit."""
    from toolkit import nullspace
    monos = plane_monomials(3)
    rows = condition_rows(F, reps, monos)
    return nullspace(F, rows, len(monos))


def distinct_points(reps):
    """Distinctness across orbit shapes: equal points have equal minimal field."""
    seen = set()
    for E, p in reps:
        key = (E.k, tuple(p))
        if key in seen:
            return False
        seen.add(key)
    return True


def general_position(F, reps):
    """No three of the six points collinear, checked over F_q only.

    Three points are collinear iff the space of linear forms vanishing on all of
    them is nonzero, i.e. iff the condition rows have rank at most 2.  This needs
    no common field for points of different degrees.
    """
    six = []
    for E, p in reps:
        if E.k == 1:
            six.append((E, p))
            continue
        for i in range(E.k):
            q = p
            for _ in range(i):
                q = tuple(E.frobenius(x) for x in q)
            six.append((E, q))
    if not distinct_points([(E, p) for E, p in six]):
        return False
    from itertools import combinations
    monos = plane_monomials(1)
    for triple in combinations(range(len(six)), 3):
        sub = [six[i] for i in triple]
        rows = condition_rows(F, sub, monos)
        if _rank_small(F, rows) < 3:
            return False
    return True


def _rank_small(F, rows):
    from toolkit import rank
    return rank(F, rows)


def _plane_cubic_as_poly(F, vec):
    out = {}
    for c, mono in zip(vec, plane_monomials(3)):
        if c != F.zero:
            out[mono] = c
    return out


def _poly_mul3(F, a, b):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = (ea[0] + eb[0], ea[1] + eb[1], ea[2] + eb[2])
            out[e] = F.add(out.get(e, F.zero), F.mul(ca, cb))
    return {e: c for e, c in out.items() if c != F.zero}


def image_cubic(F, basis):
    """The cubic F(x_0..x_3) with F(f_0,...,f_3) = 0 identically."""
    if len(basis) != 4:
        raise ValueError("expected a 4-dimensional space, got %d" % len(basis))
    fs = [_plane_cubic_as_poly(F, b) for b in basis]
    exps = exponents(4, 3)
    deg9 = monomials(9, 3)
    rows = []
    for m in deg9:
        row = []
        for a in exps:
            poly = {(0, 0, 0): F.one}
            for i, ai in enumerate(a):
                for _ in range(ai):
                    poly = _poly_mul3(F, poly, fs[i])
            row.append(poly.get(m, F.zero))
        rows.append(row)
    from toolkit import nullspace
    return nullspace(F, rows, len(exps))


def cubic_from_kernel(F, vec):
    return {a: c for a, c in zip(exponents(4, 3), vec) if c != F.zero}


def build_surface(F, reps):
    basis = cubic_space(F, reps)
    if len(basis) != 4:
        return None, "space dim %d" % len(basis)
    kernel = image_cubic(F, basis)
    if len(kernel) != 1:
        return None, "kernel dim %d" % len(kernel)
    return cubic_from_kernel(F, kernel[0]), "ok"
