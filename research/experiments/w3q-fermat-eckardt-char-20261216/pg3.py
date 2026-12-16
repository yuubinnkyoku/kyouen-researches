"""GF(q), PG(3,q), and surfaces: points, lines, planes, and a cubic form.

Lines are enumerated as reduced row echelon 2x4 matrices of rank 2.  Each
line of PG(3,q) has exactly one such matrix, so the enumeration produces
every line once and never repeats one.  There are (q^2+1)(q^2+q+1) of them,
against the C(#points, 2) of the naive "join every pair of points" method,
which is what makes q = 13 reachable.  (Round 125's copy of this file said
"6 q^4", which is not the number of lines of PG(3,q); the enumeration was
right and the comment wrong, corrected here.)

Nothing here is specific to the Eckardt computation: it is the smallest
geometry layer the round needs.
"""

import itertools


class GF:
    """The field GF(p**m).  Elements are the integers 0..q-1, read in base p
    as polynomial coefficients over F_p, reduced by the modulus `mod`."""

    def __init__(self, p, m=1, mod=None):
        if m == 1:
            assert mod is None
            self.mod = None
        else:
            assert mod is not None and len(mod) == m + 1 and mod[m] == 1
            self.mod = tuple(mod)
        self.p, self.m = p, m
        self.q = p ** m
        self._d = [self._to(x) for x in range(self.q)]
        self._add = [[self._add_raw(i, j) for j in range(self.q)] for i in range(self.q)]
        self._mul = [[self._mul_raw(i, j) for j in range(self.q)] for i in range(self.q)]
        self._inv = [None] * self.q
        for a in range(1, self.q):
            for b in range(1, self.q):
                if self._mul[a][b] == 1:
                    self._inv[a] = b
                    break
            assert self._inv[a] is not None

    def _to(self, x):
        out = []
        for _ in range(self.m):
            out.append(x % self.p)
            x //= self.p
        return tuple(out)

    def _from(self, ds):
        out = 0
        for d in reversed(ds):
            out = out * self.p + d
        return out

    def _add_raw(self, a, b):
        da, db = self._d[a], self._d[b]
        return self._from(tuple((da[i] + db[i]) % self.p for i in range(self.m)))

    def _mul_raw(self, a, b):
        p, m = self.p, self.m
        da, db = self._d[a], self._d[b]
        prod = [0] * (2 * m - 1)
        for i in range(m):
            if not da[i]:
                continue
            for j in range(m):
                prod[i + j] = (prod[i + j] + da[i] * db[j]) % p
        if self.mod is not None:
            for d in range(len(prod) - 1, m - 1, -1):
                lead = prod[d]
                if lead:
                    prod[d] = 0
                    for i in range(m + 1):
                        prod[d - m + i] = (prod[d - m + i] - lead * self.mod[i]) % p
        return self._from(tuple(prod[:m]))

    def add(self, a, b):
        return self._add[a][b]

    def neg(self, a):
        return self._from(tuple((self.p - d) % self.p for d in self._d[a]))

    def sub(self, a, b):
        return self._add[a][self.neg(b)]

    def mul(self, a, b):
        return self._mul[a][b]

    def inv(self, a):
        assert a != 0, "inverse of zero"
        return self._inv[a]

    def div(self, a, b):
        return self._mul[a][self._inv[b]]

    @property
    def zero(self):
        return 0

    @property
    def one(self):
        return 1

    def cube(self, a):
        return self.mul(self.mul(a, a), a)


def canonical(F, vec):
    """The projective point (or covector) of the vector `vec`."""
    for c in vec:
        if c:
            inv = F.inv(c)
            return tuple(F.mul(x, inv) for x in vec)
    raise ValueError("zero vector")


def points(F):
    out = []
    for v in itertools.product(range(F.q), repeat=4):
        if any(v):
            out.append(canonical(F, v))
    return sorted(set(out))


def _span(F, rows, q):
    """Points of the projective span of the given vectors, as a frozenset."""
    seen = set()
    n = len(rows)
    for coeffs in itertools.product(range(q), repeat=n):
        if not any(coeffs):
            continue
        v = [F.zero] * 4
        for c, row in zip(coeffs, rows):
            if not c:
                continue
            for j in range(4):
                v[j] = F.add(v[j], F.mul(c, row[j]))
        seen.add(canonical(F, tuple(v)))
    return frozenset(seen)


def lines(F):
    """All lines of PG(3,q), each once, as frozensets of canonical points."""
    q = F.q
    out = []
    for c1, c2 in itertools.combinations(range(4), 2):
        free = [k for k in range(4) if k not in (c1, c2)]
        # RREF: row r leads at column cr, so every entry left of it is zero,
        # and every pivot column is zero in the other row.
        r1_free = [k for k in free if k > c1]
        r2_free = [k for k in free if k > c2]
        for v1 in itertools.product(range(q), repeat=len(r1_free)):
            for v2 in itertools.product(range(q), repeat=len(r2_free)):
                r1 = [F.zero] * 4
                r2 = [F.zero] * 4
                r1[c1] = F.one
                r2[c2] = F.one
                for k, val in zip(r1_free, v1):
                    r1[k] = val
                for k, val in zip(r2_free, v2):
                    r2[k] = val
                out.append(_span(F, [r1, r2], q))
    assert len(set(out)) == len(out), "line enumeration repeated a line"
    return out


def planes(F):
    """All planes of PG(3,q) as frozensets of canonical points (kernels of the
    nonzero covectors, one per projective class)."""
    q = F.q
    out = []
    all_pts = points(F)
    for u in itertools.product(range(q), repeat=4):
        if not any(u):
            continue
        if u[next(i for i in range(4) if u[i])] != 1:
            continue  # not the canonical representative of its projective class
        out.append(frozenset(p for p in all_pts if _dot(F, u, p) == F.zero))
    return out


def _dot(F, u, p):
    """u . p over F.  Python's sum would add field elements as integers."""
    acc = F.zero
    for k in range(4):
        acc = F.add(acc, F.mul(u[k], p[k]))
    return acc


def fermat_value(F, p):
    return F.add(F.add(F.cube(p[0]), F.cube(p[1])), F.add(F.cube(p[2]), F.cube(p[3])))


def fermat_lines(F, all_lines):
    """The lines of PG(3,q) that lie entirely on x^3+y^3+z^3+t^3 = 0."""
    return [L for L in all_lines if all(fermat_value(F, p) == 0 for p in L)]


def fermat_lines_via_surface_points(F, all_points):
    """The same 27 lines, found without enumerating PG(3,q).

    A line of the surface carries q+1 of its rational points, so it is
    spanned by two of them.  Enumerating the pairs of surface points costs
    C(|X(F_q)|, 2) spans instead of 6 q^4 lines, which is what makes q = 16
    reachable; `run.py` checks this against `fermat_lines` at q = 4 and 7.
    """
    surface = [p for p in all_points if fermat_value(F, p) == 0]
    candidates = set()
    for a, b in itertools.combinations(surface, 2):
        span = _span(F, [list(a), list(b)], F.q)
        if len(span) == F.q + 1:
            candidates.add(span)
    return [L for L in sorted(candidates, key=lambda s: sorted(s))
            if all(fermat_value(F, p) == 0 for p in L)]


def cube_root_unity(F):
    """An element w != 1 with w^3 = 1, or None."""
    for w in range(2, F.q):
        if F.cube(w) == F.one:
            return w
    return None


def fermat_lines_closed_form(F):
    """The 27 lines of x^3+y^3+z^3+t^3 = 0, in closed form.

    Split the four variables into two pairs.  On each pair impose
    u + w^i v = 0; then u^3 + v^3 = (1 - w^{3i}) v^3 = 0, so the whole line
    lies on the surface.  Three splits times 3 x 3 twists gives 27 lines,
    and no line is repeated.  Needs a nontrivial cube root of unity, which
    exists exactly when 3 divides q - 1.
    """
    w = cube_root_unity(F)
    if w is None:
        return []
    q = F.q
    powers = [F.one, w, F.mul(w, w)]
    splits = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    out = []
    for (a, b), (c, d) in splits:
        for i in range(3):
            for j in range(3):
                ca, cc = F.neg(powers[i]), F.neg(powers[j])
                pts = set()
                for y, t in itertools.product(range(q), repeat=2):
                    if y == 0 and t == 0:
                        continue
                    v = [F.zero] * 4
                    v[a] = F.mul(ca, y)
                    v[b] = y
                    v[c] = F.mul(cc, t)
                    v[d] = t
                    pts.add(canonical(F, tuple(v)))
                out.append(frozenset(pts))
    assert len(set(out)) == len(out), "closed form repeated a line"
    return out


def fermat_smooth(F):
    """The partials of the Fermat cubic are 3 x_i^2 = (3 mod p) x_i^2, so they
    vanish only at the origin exactly when p != 3."""
    return F.p != 3
