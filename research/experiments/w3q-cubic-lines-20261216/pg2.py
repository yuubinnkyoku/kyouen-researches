"""Finite fields GF(q) and the plane PG(2,q) with its conics.

Elements of GF(q) are the integers 0..q-1, read in base p as polynomial
coefficients.  This keeps the representation exact and hashable, so the
projective points can be plain tuples.

Nothing here is specific to the cubic-surface construction: the module only
answers questions about a plane over a finite field.
"""


class GF:
    """The field GF(p**m), p prime."""

    def __init__(self, p, m=1, mod=None):
        if m == 1:
            assert mod is None
            self.p, self.m, self.mod = p, 1, None
        else:
            assert mod is not None and len(mod) == m + 1 and mod[m] == 1
            assert mod[0] != 0
            self.p, self.m, self.mod = p, m, tuple(mod)
        self.q = p ** m
        self._digits = [self._to_digits(x) for x in range(self.q)]
        self._add = [[self._add_raw(i, j) for j in range(self.q)] for i in range(self.q)]
        self._mul = [[self._mul_raw(i, j) for j in range(self.q)] for i in range(self.q)]
        self._inv = [None] * self.q
        for a in range(1, self.q):
            for b in range(1, self.q):
                if self._mul[a][b] == 1:
                    self._inv[a] = b
                    break
            assert self._inv[a] is not None, "field tables incomplete"

    # -- representation ---------------------------------------------------
    def _to_digits(self, x):
        out = []
        for _ in range(self.m):
            out.append(x % self.p)
            x //= self.p
        return tuple(out)

    def _from_digits(self, ds):
        out = 0
        for d in reversed(ds):
            out = out * self.p + d
        return out

    # -- arithmetic -------------------------------------------------------
    def _add_raw(self, a, b):
        p = self.p
        da, db = self._digits[a], self._digits[b]
        return self._from_digits(tuple((da[i] + db[i]) % p for i in range(self.m)))

    def _mul_raw(self, a, b):
        p, m = self.p, self.m
        da, db = self._digits[a], self._digits[b]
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
        return self._from_digits(tuple(prod[:m]))

    def add(self, a, b):
        return self._add[a][b]

    def sub(self, a, b):
        return self._add[a][self.neg(b)]

    def neg(self, a):
        p = self.p
        return self._from_digits(tuple((p - d) % p for d in self._digits[a]))

    def mul(self, a, b):
        return self._mul[a][b]

    def inv(self, a):
        assert a != 0
        return self._inv[a]

    def div(self, a, b):
        return self._mul[a][self._inv[b]]

    @property
    def zero(self):
        return 0

    @property
    def one(self):
        return 1


def pg2(F):
    """Points and lines of PG(2,F), each as a canonical tuple, plus incidence."""
    q = F.q
    points = []
    for a in range(q):
        for b in range(q):
            for c in range(q):
                if (a, b, c) == (0, 0, 0):
                    continue
                points.append(_normalise(F, (a, b, c)))
    points = sorted(set(points))
    lines = points  # a line is a non-zero covector; same canonical set
    inc = {}
    for lp in lines:
        u, v, w = lp
        members = []
        for idx, (x, y, z) in enumerate(points):
            s = F.add(F.add(F.mul(u, x), F.mul(v, y)), F.mul(w, z))
            if s == 0:
                members.append(idx)
        inc[lp] = tuple(members)
    return points, lines, inc


def _normalise(F, vec):
    for c in vec:
        if c != 0:
            inv = F.inv(c)
            return tuple(F.mul(c2, inv) for c2 in vec)
    raise ValueError("zero vector")


def canonical(F, vec):
    """The projective point (or covector) represented by vec."""
    return _normalise(F, vec)


def solve_nullspace(F, rows, ncols):
    """A basis of the nullspace of the given rows, over F."""
    mat = [list(r) for r in rows]
    pivots = []
    nrows = len(mat)
    row = 0
    for col in range(ncols):
        sel = None
        for r in range(row, nrows):
            if mat[r][col] != 0:
                sel = r
                break
        if sel is None:
            continue
        mat[row], mat[sel] = mat[sel], mat[row]
        inv = F.inv(mat[row][col])
        mat[row] = [F.mul(x, inv) for x in mat[row]]
        for r in range(nrows):
            if r != row and mat[r][col] != 0:
                f = mat[r][col]
                mat[r] = [F.sub(mat[r][k], F.mul(f, mat[row][k])) for k in range(ncols)]
        pivots.append(col)
        row += 1
        if row == nrows:
            break
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free:
        vec = [0] * ncols
        vec[fc] = F.one
        for i, pc in enumerate(pivots):
            vec[pc] = F.neg(mat[i][fc])
        basis.append(tuple(vec))
    return basis, pivots


def eval_quadratic(F, coeffs, pt):
    """coeffs = (xx, yy, zz, xy, xz, yz); returns the value at pt."""
    a, b, c = pt
    cxx, cyy, czz, cxy, cxz, cyz = coeffs
    out = F.zero
    for co, u, v in (
        (cxx, a, a),
        (cyy, b, b),
        (czz, c, c),
        (cxy, a, b),
        (cxz, a, c),
        (cyz, b, c),
    ):
        if co:
            out = F.add(out, F.mul(co, F.mul(u, v)))
    return out


def conic_through(F, pgpoints, idxs):
    """The unique conic through the given points, as a frozenset of point indices.

    Returns (point_set, coeffs).  Raises if the conic is not unique.
    """
    rows = []
    for i in idxs:
        a, b, c = pgpoints[i]
        rows.append(
            (
                F.mul(a, a),
                F.mul(b, b),
                F.mul(c, c),
                F.mul(a, b),
                F.mul(a, c),
                F.mul(b, c),
            )
        )
    basis, pivots = solve_nullspace(F, rows, 6)
    if len(basis) != 1:
        raise ValueError("conic through these points is not unique")
    coeffs = basis[0]
    if all(x == 0 for x in coeffs):
        raise ValueError("zero form")
    zeros = frozenset(
        i for i, pt in enumerate(pgpoints) if eval_quadratic(F, coeffs, pt) == 0
    )
    return zeros, coeffs
