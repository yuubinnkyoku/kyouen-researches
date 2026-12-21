"""Small GF(7)[x] / matrix library written from scratch (no external deps)."""

Q = 7


# ------------------------------------------------------------------ matrix ops


def matmul(A, B):
    n = len(A)
    m = len(B[0])
    k = len(B)
    out = [[0] * m for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a:
                Bt = B[t]
                for j in range(m):
                    oi[j] = (oi[j] + a * Bt[j]) % Q
    return out


def matvec(A, v):
    return [sum(a * b for a, b in zip(row, v)) % Q for row in A]


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def transpose(A):
    return [list(r) for r in zip(*A)]


def inverse(A):
    n = len(A)
    M = [[x % Q for x in row] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(A)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] % Q:
                piv = r
                break
        if piv is None:
            raise ValueError("singular matrix")
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, Q)
        M[col] = [(x * inv) % Q for x in M[col]]
        for r in range(n):
            if r == col:
                continue
            f = M[r][col]
            if f:
                M[r] = [(a - f * b) % Q for a, b in zip(M[r], M[col])]
    return [row[n:] for row in M]


def solve(A, b):
    """Solve A x = b over GF(7) (A square, invertible)."""
    return matvec(inverse(A), b)


def nullspace(A):
    """Basis of {x : A x = 0} over GF(7); A is a list of rows."""
    m = len(A)
    n = len(A[0])
    M = [[x % Q for x in row] for row in A]
    piv_cols = []
    row = 0
    for col in range(n):
        piv = None
        for r in range(row, m):
            if M[r][col]:
                piv = r
                break
        if piv is None:
            continue
        M[row], M[piv] = M[piv], M[row]
        inv = pow(M[row][col], -1, Q)
        M[row] = [(x * inv) % Q for x in M[row]]
        for r in range(m):
            if r != row and M[r][col]:
                f = M[r][col]
                M[r] = [(a - f * b) % Q for a, b in zip(M[r], M[row])]
        piv_cols.append(col)
        row += 1
        if row == m:
            break
    piv_set = set(piv_cols)
    basis = []
    for j in range(n):
        if j in piv_set:
            continue
        v = [0] * n
        v[j] = 1
        for i, c in enumerate(piv_cols):
            v[c] = (-M[i][j]) % Q
        basis.append(v)
    return basis


def order(A, limit=10000):
    """Multiplicative order of a matrix over GF(7)."""
    I = identity(len(A))
    P = [row[:] for row in A]
    for k in range(1, limit + 1):
        if P == I:
            return k
        P = matmul(P, A)
    return None


def det(A):
    n = len(A)
    M = [[x % Q for x in row] for row in A]
    d = 1
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col]:
                piv = r
                break
        if piv is None:
            return 0
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            d = -d
        d = (d * M[col][col]) % Q
        inv = pow(M[col][col], -1, Q)
        for r in range(col + 1, n):
            if M[r][col]:
                f = (M[r][col] * inv) % Q
                M[r] = [(a - f * b) % Q for a, b in zip(M[r], M[col])]
    return d % Q


# ------------------------------------------------------------- GF(7^4) arithmetic


class GF7_4:
    """GF(7^4) = GF(7)[t]/(f) with f a monic irreducible quartic."""

    def __init__(self, poly):
        # poly: monic quartic coefficients [a0,a1,a2,a3] meaning x^4+a3x^3+a2x^2+a1x+a0
        assert len(poly) == 4
        self.poly = [p % Q for p in poly]
        self.zero = (0, 0, 0, 0)
        self.one = (1, 0, 0, 0)

    def mul(self, a, b):
        res = [0] * 7
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        res[i + j] = (res[i + j] + ai * bj) % Q
        # reduce degrees 6..4 downwards
        p = self.poly
        for d in range(6, 3, -1):
            c = res[d]
            if c:
                res[d] = 0
                # t^d = t^(d-4) * t^4 = -t^(d-4)*(a0 + a1 t + a2 t^2 + a3 t^3)
                for j in range(4):
                    res[d - 4 + j] = (res[d - 4 + j] - c * p[j]) % Q
        return tuple(res[:4])

    def add(self, a, b):
        return tuple((x + y) % Q for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple((x - y) % Q for x, y in zip(a, b))

    def pow(self, a, e):
        r = self.one
        base = a
        while e:
            if e & 1:
                r = self.mul(r, base)
            base = self.mul(base, base)
            e >>= 1
        return r

    def scalar(self, c):
        return (c % Q, 0, 0, 0)

    def is_scalar(self, a):
        return a[1] == 0 and a[2] == 0 and a[3] == 0

    def is_irreducible(self):
        # monic quartic f is irreducible over GF(7) iff it has no root and is not a
        # product of two irreducible quadratics (checked by gcd with x^49 - x).
        # simple direct test: no roots, and no monic irreducible quadratic divides it.
        def ev(c, x):
            r = 0
            for coef in reversed(c + [1]):
                r = (r * x + coef) % Q
            return r

        f = self.poly
        if any(ev(f, x) == 0 for x in range(Q)):
            return False
        # irreducible monic quadratics x^2 + bx + c
        for b in range(Q):
            for c in range(Q):
                # discriminant b^2-4c non-square mod 7 -> irreducible
                d = (b * b - 4 * c) % Q
                if d == 0:
                    continue
                if pow(d, 3, Q) != 1:  # non-residue: d^((7-1)/2) = d^3 = -1
                    # divide f by x^2+bx+c
                    rem = f[:]
                    # long division
                    r = [0, 0, 0, 0]
                    # represent remainder polynomial of degree < 4
                    remp = list(f) + [1]
                    for dd in range(4, 1, -1):
                        coef = remp[dd]
                        if coef:
                            remp[dd] = 0
                            remp[dd - 1] = (remp[dd - 1] - coef * b) % Q
                            remp[dd - 2] = (remp[dd - 2] - coef * c) % Q
                    if remp[0] == 0 and remp[1] == 0:
                        return False
        return True
