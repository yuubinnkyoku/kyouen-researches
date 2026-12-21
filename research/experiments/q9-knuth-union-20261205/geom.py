"""Self-contained finite field / symplectic geometry toolkit for W(3,q).

Only the Python standard library is used.

Contents
--------
Field           GF(p^f) with precomputed addition / multiplication tables.
field(q)        GF(q) for q in {3,5,7,9} (q=9 uses GF(3)[x]/(x^2+1)).
                NOTE: x^2+1 is irreducible over F_3 because -1 is a non-square mod 3.
npoints(q)      (q+1)(q^2+1)
companion(f)    companion matrix of a monic polynomial (low->high coefficients)
poly_pow_x_mod  x^k mod f over the field
find_singer     an irreducible quartic f with x of order q^2+1 mod f, plus a
                companion matrix C and a non-degenerate alternating form A with
                C^T A C = A.  (C, A) therefore generate a cyclic subgroup of
                Sp(4,q) of order q^2+1: a "Singer cycle" of W(3,q).
build_W         points / lines of W(3,q) from A, with full incidence.
RREF2, span_points, normalise   projective utilities.
"""

import itertools

# ---------------------------------------------------------------- fields


def _digits(a, p, f):
    d = []
    for _ in range(f):
        d.append(a % p)
        a //= p
    return d


def _pack(ds, p):
    v = 0
    for d in reversed(ds):
        v = v * p + (d % p)
    return v


class Field:
    """GF(p^f) as F_p[t]/(modulus), elements are integers 0..q-1 in base p."""

    def __init__(self, p, f=1, modulus=None):
        self.p, self.f = p, f
        self.q = p ** f
        if f == 1:
            self.modulus = None
        else:
            assert modulus is not None and len(modulus) == f + 1 and modulus[-1] == 1
            self.modulus = list(modulus)
        q = self.q
        self.add_t = [[self._add(a, b) for b in range(q)] for a in range(q)]
        self.mul_t = [[self._mul(a, b) for b in range(q)] for a in range(q)]
        self.neg_t = [self._neg(a) for a in range(q)]
        self.inv_t = [None] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul_t[a][b] == 1:
                    self.inv_t[a] = b
                    break
        assert all(self.inv_t[a] is not None for a in range(1, q))
        self.zero, self.one = 0, 1

    # -- raw arithmetic -------------------------------------------------
    def _add(self, a, b):
        p, f = self.p, self.f
        if f == 1:
            return (a + b) % p
        return _pack([(x + y) % p for x, y in zip(_digits(a, p, f), _digits(b, p, f))], p)

    def _neg(self, a):
        p, f = self.p, self.f
        if f == 1:
            return (-a) % p
        return _pack([(-x) % p for x in _digits(a, p, f)], p)

    def _mul(self, a, b):
        p, f = self.p, self.f
        if f == 1:
            return (a * b) % p
        da, db = _digits(a, p, f), _digits(b, p, f)
        prod = [0] * (2 * f - 1)
        for i, x in enumerate(da):
            if x:
                for j, y in enumerate(db):
                    prod[i + j] = (prod[i + j] + x * y) % p
        md = self.modulus
        for i in range(len(prod) - 1, f - 1, -1):
            c = prod[i]
            if c:
                prod[i] = 0
                for j in range(f):
                    prod[i - f + j] = (prod[i - f + j] - c * md[j]) % p
        return _pack(prod[:f], p)

    # -- public ---------------------------------------------------------
    def add(self, a, b):
        return self.add_t[a][b]

    def sub(self, a, b):
        return self.add_t[a][self.neg_t[b]]

    def mul(self, a, b):
        return self.mul_t[a][b]

    def neg(self, a):
        return self.neg_t[a]

    def inv(self, a):
        assert a != 0, "inverse of zero"
        return self.inv_t[a]

    def elements(self):
        return list(range(self.q))

    def scalar_mul(self, s, vec):
        return tuple(self.mul_t[s][c] for c in vec)


def field(q):
    if q == 9:
        # GF(9) = F_3[t]/(t^2+1):  t^2 = -1 = 2
        return Field(3, 2, [1, 0, 1])
    # prime fields
    return Field(q, 1)


def npoints(q):
    return (q + 1) * (q * q + 1)


# ---------------------------------------------------------------- vectors


def zero_vec(n):
    return tuple([0] * n)


def is_zero(v):
    return not any(v)


def normalise(F, v):
    """canonical representative of the projective point <v>"""
    for c in v:
        if c:
            iv = F.inv(c)
            return tuple(F.mul(iv, x) for x in v)
    return None


def dot_alt(F, A, u, v):
    """u^T A v for an alternating matrix A"""
    n = len(u)
    s = 0
    for i in range(n):
        if u[i]:
            row = A[i]
            for j in range(n):
                if v[j]:
                    s = F.add(s, F.mul(F.mul(u[i], row[j]), v[j]))
    return s


def mat_vec(F, M, v):
    n = len(v)
    out = []
    for i in range(n):
        s = 0
        for j in range(n):
            if v[j]:
                s = F.add(s, F.mul(M[i][j], v[j]))
        out.append(s)
    return tuple(out)


def mat_mul(F, M, N):
    n = len(M)
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                if M[i][k] and N[k][j]:
                    s = F.add(s, F.mul(M[i][k], N[k][j]))
            out[i][j] = s
    return out


def mat_transpose(M):
    return [list(r) for r in zip(*M)]


def mat_pow(F, M, k):
    n = len(M)
    R = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    B = [row[:] for row in M]
    while k:
        if k & 1:
            R = mat_mul(F, R, B)
        B = mat_mul(F, B, B)
        k >>= 1
    return R


def det(F, M):
    n = len(M)
    M = [row[:] for row in M]
    d = F.one
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col]:
                piv = r
                break
        if piv is None:
            return F.zero
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            d = F.neg(d)
        d = F.mul(d, M[col][col])
        inv = F.inv(M[col][col])
        for r in range(col + 1, n):
            if M[r][col]:
                f = F.mul(M[r][col], inv)
                for c in range(col, n):
                    M[r][c] = F.sub(M[r][c], F.mul(f, M[col][c]))
    return d


# ---------------------------------------------------------------- polynomials


def poly_trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_mod(F, a, f):
    a = poly_trim(a)
    f = poly_trim(f)
    fd = len(f) - 1
    ifd = F.inv(f[-1])
    a = a[:]
    while len(a) - 1 >= fd and len(a) > 1:
        c = F.mul(a[-1], ifd)
        sh = len(a) - 1 - fd
        if c:
            for i in range(fd + 1):
                a[sh + i] = F.sub(a[sh + i], F.mul(c, f[i]))
        a.pop()
        a = poly_trim(a)
    return a if a else [F.zero]


def poly_mulmod(F, a, b, f):
    fd = len(f) - 1
    prod = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    prod[i + j] = F.add(prod[i + j], F.mul(x, y))
    return poly_mod(F, prod, f)


def poly_pow_x_mod(F, f, k):
    """x^k mod f (f monic or not)"""
    result = [F.one]
    base = [F.zero, F.one]
    while k:
        if k & 1:
            result = poly_mulmod(F, result, base, f)
        base = poly_mulmod(F, base, base, f)
        k >>= 1
    return result


def companion_mat(F, f):
    n = len(f) - 1
    C = [[F.zero] * n for _ in range(n)]
    for i in range(1, n):
        C[i][i - 1] = F.one
    for i in range(n):
        C[i][n - 1] = F.neg(f[i])
    return C


def prime_factors(n):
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


def mat_order_at_most(F, M, n, limit_check=True):
    """returns the multiplicative order of M if it divides n and is <= n; else None"""
    Id = [[1 if i == j else 0 for j in range(len(M))] for i in range(len(M))]
    P = [row[:] for row in M]
    k = 1
    while True:
        if P == Id:
            return k
        if k >= n:
            return None
        P = mat_mul(F, P, M)
        k += 1


# ---------------------------------------------------------------- Singer


def find_singer(q, verbose=False):
    """Find (f, C, A):  f irreducible quartic over GF(q) such that x has order
    q^2+1 modulo f;  C = companion(f);  A alternating with C^T A C = A, det A != 0.
    """
    F = field(q)
    n = q * q + 1
    pf = prime_factors(n)
    found = None
    for coeffs in itertools.product(range(q), repeat=4):
        c0, c1, c2, c3 = coeffs
        if c0 == 0:
            continue
        f = [c0, c1, c2, c3, 1]
        if poly_pow_x_mod(F, f, n) != [F.one]:
            continue
        if any(poly_pow_x_mod(F, f, n // r) == [F.one] for r in pf):
            continue
        found = f
        break
    assert found is not None, "no irreducible quartic with x of order q^2+1"
    f = found
    # irreducibility sanity check: x^{q^4} == x mod f and no smaller
    assert poly_pow_x_mod(F, f, q ** 4) == [F.zero, F.one], "f not irreducible (degree)"
    for d in (1, 2):
        g = poly_pow_x_mod(F, f, q ** d)
        assert poly_trim([F.sub(a, b) for a, b in zip(g + [0, 0], [0, 1])]) != [F.zero] or d == 4
    C = companion_mat(F, f)
    assert mat_order_at_most(F, C, n) == n, "companion matrix has wrong order"

    # solve C^T A C = A for alternating A:  6 unknowns a01..a23
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]

    def build_alt(x):
        A = [[F.zero] * 4 for _ in range(4)]
        for val, (i, j) in zip(x, pairs):
            A[i][j] = val
            A[j][i] = F.neg(val)
        return A

    Ct = mat_transpose(C)
    # equations: rows of (C^T A C - A) == 0  -> 16 equations in 6 unknowns
    rows = []
    for r in range(4):
        for c in range(4):
            row = []
            for (i, j) in pairs:
                # coefficient of a_ij in (C^T A C)[r][c]:
                #   sum_{k,l} C[k][r] A[k][l] C[l][c]
                #   A[k][l] = a_kl if k<l, -a_kl if k>l
                s = F.zero
                # contribution as (k,l)=(i,j)
                s = F.add(s, F.mul(F.mul(C[i][r], F.one), C[j][c]))
                # contribution as (k,l)=(j,i): -a_ij
                s = F.sub(s, F.mul(F.mul(C[j][r], F.one), C[i][c]))
                # minus identity term: -A[r][c]
                if (r, c) == (i, j):
                    s = F.sub(s, F.one)
                elif (r, c) == (j, i):
                    s = F.add(s, F.one)
                row.append(s)
            rows.append(row)

    # gaussian elimination on the 16x6 system
    m = len(rows)
    nv = len(pairs)
    pivots = []
    rr = 0
    for col in range(nv):
        piv = None
        for r in range(rr, m):
            if rows[r][col]:
                piv = r
                break
        if piv is None:
            continue
        rows[rr], rows[piv] = rows[piv], rows[rr]
        inv = F.inv(rows[rr][col])
        rows[rr] = [F.mul(inv, x) for x in rows[rr]]
        for r in range(m):
            if r != rr and rows[r][col]:
                fc = rows[r][col]
                rows[r] = [F.sub(a, F.mul(fc, b)) for a, b in zip(rows[r], rows[rr])]
        pivots.append(col)
        rr += 1
        if rr == m:
            break
    free = [c for c in range(nv) if c not in pivots]
    assert free, "no invariant alternating form"
    basis = []
    for fc in free:
        x = [F.zero] * nv
        x[fc] = F.one
        for r, pc in enumerate(pivots):
            x[pc] = F.neg(rows[r][fc])
        basis.append(x)
    # pick a non-degenerate one
    A = None
    for coef in itertools.product(range(q), repeat=len(basis)):
        if not any(coef):
            continue
        x = [F.zero] * nv
        for c, b in zip(coef, basis):
            if c:
                x = [F.add(u, F.mul(c, v)) for u, v in zip(x, b)]
        cand = build_alt(x)
        if det(F, cand) != F.zero:
            A = cand
            break
    assert A is not None, "invariant form is degenerate on the whole space"
    if verbose:
        print(f"  q={q}: f = {f}, dim invariant-form space = {len(basis)}")
    return f, C, A, basis


# ---------------------------------------------------------------- W(3,q)


def RREF2(F, u, v):
    """canonical key (RREF) of the 2-space spanned by projective vectors u,v"""
    M = [list(u), list(v)]
    # put the row with the earlier leading entry first
    def lead(row):
        for i, x in enumerate(row):
            if x:
                return i
        return 99
    if lead(M[0]) > lead(M[1]):
        M = [M[1], M[0]]
    for r in range(2):
        piv = None
        for c in range(4):
            if M[r][c]:
                piv = c
                break
        if piv is None:
            raise ValueError("dependent vectors")
        inv = F.inv(M[r][piv])
        M[r] = [F.mul(inv, x) for x in M[r]]
        for k in range(2):
            if k != r and M[k][piv]:
                fc = M[k][piv]
                M[k] = [F.sub(a, F.mul(fc, b)) for a, b in zip(M[k], M[r])]
    return tuple(tuple(row) for row in M)


def span_points(F, key, q):
    """points (normalised vectors) of the projective line with basis `key`"""
    (r0, r1) = key
    out = set()
    for a in range(q):
        for b in range(q):
            if a == 0 and b == 0:
                continue
            w = tuple(F.add(F.mul(a, x), F.mul(b, y)) for x, y in zip(r0, r1))
            out.add(normalise(F, w))
    return out


def build_W(q, A, verbose=False):
    """points and totally isotropic lines of W(3,q) for the form given by A.

    Returns dict with
      pts        list of normalised 4-vectors (all points of PG(3,q))
      pt_index   vector -> index
      lines      list of frozensets of point indices
      line_key   canonical RREF key of each line
      inc        list of lists: inc[p] = sorted line indices through p
    """
    F = field(q)
    pts = []
    for v in itertools.product(range(q), repeat=4):
        if not any(v):
            continue
        w = normalise(F, v)
        if w not in set(pts):
            pts.append(w)
    assert len(pts) == npoints(q), (len(pts), npoints(q))
    idx = {v: i for i, v in enumerate(pts)}

    lines = set()
    for i, u in enumerate(pts):
        # perpendicular points
        perp = [v for v in pts if dot_alt(F, A, u, v) == 0]
        assert len(perp) == q * q + q + 1, (len(perp), q * q + q + 1)
        for v in perp:
            if v == u:
                continue
            lines.add(RREF2(F, u, v))
    assert len(lines) == npoints(q), (len(lines), npoints(q))

    line_list = sorted(lines)
    lsets = [frozenset(idx[p] for p in span_points(F, k, q)) for k in line_list]
    for s in lsets:
        assert len(s) == q + 1
    inc = [[] for _ in pts]
    for li, s in enumerate(lsets):
        for p in s:
            inc[p].append(li)
    for p in range(len(pts)):
        assert len(inc[p]) == q + 1, (p, len(inc[p]))
    if verbose:
        print(f"  W(3,{q}): {len(pts)} points, {len(lsets)} lines, "
              f"{q+1} points/line, {q+1} lines/point")
    return {
        "q": q, "pts": pts, "pt_index": idx, "lines": lsets,
        "line_key": line_list, "inc": [sorted(x) for x in inc], "F": F, "A": A,
    }


# ---------------------------------------------------------------- checks


def is_spread(W, lids):
    """a set of lines is a spread iff pairwise disjoint and |set| = q^2+1"""
    q = W["q"]
    if len(lids) != q * q + 1:
        return False
    seen = set()
    tot = 0
    for li in lids:
        s = W["lines"][li]
        if seen & s:
            return False
        seen |= s
        tot += len(s)
    return tot == npoints(q)
