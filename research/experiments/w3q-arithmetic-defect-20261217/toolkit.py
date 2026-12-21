"""Projective points, lines, linear algebra and multivariate polynomials over GF(q).

Everything takes the field as its first argument, so the same code runs in every
characteristic.  Points and lines are tuples of field elements with the first
nonzero coordinate scaled to 1: canonical, so that a set of them is a set.
"""

from itertools import product


def normalise(F, v):
    v = tuple(v)
    for x in v:
        if x != F.zero:
            inv = F.inv(x)
            return tuple(F.mul(c, inv) for c in v)
    raise ValueError("zero vector is not a point")


def points(F, n=3):
    """All points of PG(n-1, q), canonically normalised."""
    out = []
    for v in product(F.elements(), repeat=n):
        if any(v):
            out.append(normalise(F, v))
    return sorted(set(out))


def points_of_dim(F, n):
    return points(F, n)


def dot(F, u, v):
    s = F.zero
    for a, b in zip(u, v):
        s = F.add(s, F.mul(a, b))
    return s


def is_collinear(F, u, v, w):
    """Rank of the 3x3 matrix with rows u, v, w is at most 2."""
    return det3(F, u, v, w) == F.zero


def det3(F, a, b, c):
    m = [list(a), list(b), list(c)]
    t1 = F.mul(m[0][0], F.sub(F.mul(m[1][1], m[2][2]),
                              F.mul(m[1][2], m[2][1])))
    t2 = F.mul(m[0][1], F.sub(F.mul(m[1][0], m[2][2]),
                              F.mul(m[1][2], m[2][0])))
    t3 = F.mul(m[0][2], F.sub(F.mul(m[1][0], m[2][1]),
                              F.mul(m[1][1], m[2][0])))
    return F.add(F.sub(t1, t2), t3)


def lines(F):
    """All lines of PG(3,q) as pairs (u, v) in reduced row echelon form.

    Enumerated by pivot pattern rather than by pairs of points: the pairs
    method is O(q^8) and silently counts each line once per basis.
    """
    q = F.q
    out = []
    for i in range(4):
        for j in range(i + 1, 4):
            free_i = [k for k in range(i + 1, 4) if k != j]
            free_j = [k for k in range(j + 1, 4)]
            for vi in product(F.elements(), repeat=len(free_i)):
                row_i = [F.zero] * 4
                row_i[i] = F.one
                for k, val in zip(free_i, vi):
                    row_i[k] = val
                for vj in product(F.elements(), repeat=len(free_j)):
                    row_j = [F.zero] * 4
                    row_j[j] = F.one
                    for k, val in zip(free_j, vj):
                        row_j[k] = val
                    out.append((tuple(row_i), tuple(row_j)))
    expected = (q * q + 1) * (q * q + q + 1)
    if len(out) != expected:
        raise ValueError("line enumeration gives %d, expected %d"
                         % (len(out), expected))
    return out


def span_points(F, line):
    u, v = line
    seen = set()
    for s in F.elements():
        for t in F.elements():
            if s == 0 and t == 0:
                continue
            seen.add(normalise(F, [F.add(F.mul(s, a), F.mul(t, b))
                                   for a, b in zip(u, v)]))
    return seen


def apply_matrix(F, mat, p):
    return normalise(F, [dot(F, row, p) for row in mat])


def det_matrix(F, m):
    n = len(m)
    if n == 1:
        return m[0][0]
    total = F.zero
    for j in range(n):
        minor = [[m[i][k] for k in range(n) if k != j] for i in range(1, n)]
        term = F.mul(m[0][j], det_matrix(F, minor))
        total = F.add(total, term) if j % 2 == 0 else F.sub(total, term)
    return total


# ---- linear algebra ---------------------------------------------------------

def rref(F, rows):
    m = [list(r) for r in rows]
    if not m:
        return [], []
    pivots = []
    r = 0
    for c in range(len(m[0])):
        piv = next((i for i in range(r, len(m)) if m[i][c] != F.zero), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = F.inv(m[r][c])
        m[r] = [F.mul(x, inv) for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != F.zero:
                f = m[i][c]
                m[i] = [F.sub(m[i][k], F.mul(f, m[r][k]))
                        for k in range(len(m[i]))]
        pivots.append(c)
        r += 1
        if r == len(m):
            break
    return m, pivots


def rank(F, rows):
    return len(rref(F, rows)[1])


def nullspace(F, rows, ncols):
    """A basis of {x : rows . x = 0}, as a list of lists."""
    red, pivots = rref(F, rows)
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for f in free:
        vec = [F.zero] * ncols
        vec[f] = F.one
        for r, c in enumerate(pivots):
            vec[c] = F.neg(red[r][f])
        basis.append(vec)
    return basis


def solve(F, rows, rhs, ncols):
    """One solution of rows . x = rhs, or None."""
    aug = [list(r) + [b] for r, b in zip(rows, rhs)]
    red, pivots = rref(F, aug)
    for row in red:
        if all(x == F.zero for x in row[:ncols]) and row[ncols] != F.zero:
            return None
    x = [F.zero] * ncols
    for r, c in enumerate(pivots):
        if c < ncols:
            x[c] = red[r][ncols]
    return x


# ---- multivariate polynomials in three variables ---------------------------

def poly_one():
    return {(0, 0, 0): 1}


def poly_const(c):
    return {(0, 0, 0): c}


def poly_linear(F, coeffs):
    return {e: c for e, c in zip([(1, 0, 0), (0, 1, 0), (0, 0, 1)], coeffs)
            if c != F.zero}


def poly_mul(F, a, b):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = (ea[0] + eb[0], ea[1] + eb[1], ea[2] + eb[2])
            out[e] = F.add(out.get(e, F.zero), F.mul(ca, cb))
    return {e: c for e, c in out.items() if c != F.zero}


def poly_pow(F, a, k):
    r = poly_one()
    for _ in range(k):
        r = poly_mul(F, r, a)
    return r


def poly_add(F, a, b):
    out = dict(a)
    for e, c in b.items():
        out[e] = F.add(out.get(e, F.zero), c)
    return {e: c for e, c in out.items() if c != F.zero}


def poly_scale(F, a, s):
    if s == F.zero:
        return {}
    return {e: F.mul(c, s) for e, c in a.items()}


def poly_eval(F, poly, x):
    total = F.zero
    for e, c in poly.items():
        t = c
        for xi, ei in zip(x, e):
            if ei:
                t = F.mul(t, F.pow(xi, ei))
        total = F.add(total, t)
    return total


def monomials(total_degree, nvars=3):
    out = []

    def rec(prefix, left, slots):
        if slots == 1:
            out.append(tuple(prefix + [left]))
            return
        for v in range(left + 1):
            rec(prefix + [v], left - v, slots - 1)

    rec([], total_degree, nvars)
    return out


def exponents(nvars=4, degree=3):
    out = []

    def rec(prefix, left, slots):
        if slots == 1:
            out.append(tuple(prefix + [left]))
            return
        for v in range(left + 1):
            rec(prefix + [v], left - v, slots - 1)

    rec([], degree, nvars)
    return out
