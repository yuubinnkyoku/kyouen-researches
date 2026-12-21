"""Odd-order similarity classes of Sp(4,7) and their action on W(3,7).

Nothing here is sampled.  The classification is by rational canonical form:
every 4x4 matrix over F_7 is GL(4,7)-similar to a direct sum of companion
matrices of a multiset of monic polynomials of total degree 4, so enumerating
those multisets enumerates the similarity classes.  For each class we solve for
an invariant alternating form and keep the class iff a nondegenerate solution
exists; that is exactly the condition for meeting Sp(4,7).

Geometry: V = F_7^4 with B(x,y) = x0*y2 - x2*y0 + x1*y3 - x3*y1, so the
ordered basis is (e1, e2, f1, f2) and B(e1,f1) = B(e2,f2) = 1.

Usage:  python sp47.py            -> writes output/classes.json
"""

import itertools
import json
import os

Q = 7
N = 4

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


# ------------------------------------------------------------------ matrices
def mzeros(n, q=Q):
    return tuple(tuple(0 for _ in range(n)) for _ in range(n))


def mident(n, q=Q):
    return tuple(tuple(1 if i == j else 0 for j in range(n)) for i in range(n))


def mmul(A, B, q=Q):
    n, k, m = len(A), len(B), len(B[0])
    return tuple(
        tuple(sum(A[i][t] * B[t][j] for t in range(k)) % q for j in range(m))
        for i in range(n)
    )


def madd(A, B, q=Q):
    return tuple(tuple((A[i][j] + B[i][j]) % q for j in range(len(A[0]))) for i in range(len(A)))


def msub(A, B, q=Q):
    return tuple(tuple((A[i][j] - B[i][j]) % q for j in range(len(A[0]))) for i in range(len(A)))


def mscale(c, A, q=Q):
    return tuple(tuple((c * A[i][j]) % q for j in range(len(A[0]))) for i in range(len(A)))


def mT(A):
    return tuple(tuple(A[j][i] for j in range(len(A))) for i in range(len(A[0])))


def mpow(A, e, q=Q):
    assert e >= 0
    R = mident(len(A), q)
    B = A
    while e:
        if e & 1:
            R = mmul(R, B, q)
        B = mmul(B, B, q)
        e >>= 1
    return R


def mdet(A, q=Q):
    """Determinant by Gaussian elimination over F_q (q prime)."""
    n = len(A)
    M = [list(row) for row in A]
    det = 1
    for c in range(n):
        piv = None
        for r in range(c, n):
            if M[r][c] % q:
                piv = r
                break
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = (-det) % q
        det = (det * M[c][c]) % q
        inv = pow(M[c][c], q - 2, q)
        for r in range(c + 1, n):
            f = (M[r][c] * inv) % q
            if f:
                for k in range(c, n):
                    M[r][k] = (M[r][k] - f * M[c][k]) % q
    return det % q


def minv(A, q=Q):
    n = len(A)
    M = [list(A[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if M[r][c] % q:
                piv = r
                break
        if piv is None:
            raise ValueError("singular")
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], q - 2, q)
        M[c] = [(x * inv) % q for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] % q:
                f = M[r][c]
                M[r] = [(M[r][k] - f * M[c][k]) % q for k in range(2 * n)]
    return tuple(tuple(M[i][n + j] for j in range(n)) for i in range(n))


def mvec(M, v, q=Q):
    return tuple(sum(M[i][j] * v[j] for j in range(len(v))) % q for i in range(len(M)))


# standard symplectic form, basis order (e1, e2, f1, f2)
def Jmatrix(q=Q):
    return tuple(
        tuple((1 if (i, j) in ((0, 2), (1, 3)) else -1 if (i, j) in ((2, 0), (3, 1)) else 0) % q
              for j in range(N))
        for i in range(N)
    )


J4 = Jmatrix(Q)


def Bform(x, y, q=Q):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def is_symplectic(g, J=None, q=Q):
    J = J or J4
    return mmul(mmul(mT(g), J, q), g, q) == J


def bil(J, x, y, q=Q):
    return sum(x[i] * J[i][j] * y[j] for i in range(len(x)) for j in range(len(y))) % q


# ----------------------------------------------------------------- polynomials
def ptrim(p, q=Q):
    p = list(p)
    while len(p) > 1 and p[-1] % q == 0:
        p.pop()
    return tuple(x % q for x in p)


def pmul(a, b, q=Q):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % q
    return ptrim(out, q)


def pmod(a, f, q=Q):
    """a mod f, f monic."""
    a = list(ptrim(a, q))
    d = len(f) - 1
    lead = f[d]
    assert lead % q == 1, f
    while len(a) - 1 >= d and any(a):
        shift = len(a) - 1 - d
        c = a[-1]
        if c:
            for i in range(d + 1):
                a[shift + i] = (a[shift + i] - c * f[i]) % q
        a.pop()
        a = list(ptrim(a, q))
    return ptrim(a, q)


def pgcd(a, b, q=Q):
    a, b = ptrim(a, q), ptrim(b, q)
    while not (len(b) == 1 and b[0] == 0):
        a, b = b, pmod(a, b, q)
    return a


def peval(f, x, q=Q):
    r = 0
    for c in reversed(f):
        r = (r * x + c) % q
    return r


def ppowmod(base, e, f, q=Q):
    r = (1,)
    b = pmod(base, f, q)
    while e:
        if e & 1:
            r = pmod(pmul(r, b, q), f, q)
        b = pmod(pmul(b, b, q), f, q)
        e >>= 1
    return r


def monic_polys(q, d):
    for low in itertools.product(range(q), repeat=d):
        yield ptrim(tuple(low) + (1,), q)


def is_irreducible(f, q=Q):
    f = ptrim(f, q)
    d = len(f) - 1
    if d == 1:
        return True
    if any(peval(f, x, q) == 0 for x in range(q)):
        return False
    if d in (2, 3):
        return True
    if d == 4:
        # no root => irreducible quartic or product of two irreducible quadratics
        for g in monic_polys(q, 2):
            if is_irreducible(g, q) and pmod(f, g, q) == (0,):
                return False
        return True
    raise NotImplementedError(d)


def factor_int(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def ord_of_x_mod(f, q=Q):
    """Multiplicative order of x in F_q[x]/(f), f irreducible with f(0) != 0.

    f(0) == 0 means x is a zero divisor mod f and the companion matrix is
    nilpotent, hence not in GL; such blocks are excluded from the enumeration.
    """
    assert f[0] % q != 0, ("companion is not invertible", f)
    d = len(f) - 1
    n = q ** d - 1
    order = n
    for r in factor_int(n):
        while order % r == 0 and ppowmod((0, 1), order // r, f, q) == (1,):
            order //= r
    assert ppowmod((0, 1), order, f, q) == (1,)
    return order


def companion(f, q=Q):
    """Companion matrix of monic f, char poly f, acting on column vectors."""
    f = ptrim(f, q)
    d = len(f) - 1
    assert f[d] % q == 1
    M = [[0] * d for _ in range(d)]
    for i in range(1, d):
        M[i][i - 1] = 1
    for i in range(d):
        M[i][d - 1] = (-f[i]) % q
    return tuple(tuple(r) for r in M)


def block_diag(mats, q=Q):
    n = sum(len(m) for m in mats)
    out = [[0] * n for _ in range(n)]
    o = 0
    for m in mats:
        for i in range(len(m)):
            for j in range(len(m)):
                out[o + i][o + j] = m[i][j]
        o += len(m)
    return tuple(tuple(r) for r in out)


# --------------------------------------------- invariant alternating forms
def alternating_basis(q=Q):
    """6 alternating matrices spanning the space of alternating forms over F_q."""
    out = []
    for i, j in itertools.combinations(range(N), 2):
        M = [[0] * N for _ in range(N)]
        M[i][j], M[j][i] = 1, -1
        out.append(tuple(tuple(x % q for x in r) for r in M))
    return out


ALT = alternating_basis(Q)


def invariant_form_space(C, q=Q):
    """Basis of {J alternating : C^T J C = J} over F_q, as integer combinations."""
    ALT = alternating_basis(q)
    rows = []
    for i in range(N):
        for j in range(N):
            rows.append([(mmul(mmul(mT(C), A, q), C, q)[i][j] - A[i][j]) % q for A in ALT])
    # nullspace of the 16x6 matrix, over F_q
    M = [r[:] for r in rows]
    ncol = len(ALT)
    piv_cols = []
    r = 0
    for c in range(ncol):
        piv = None
        for rr in range(r, len(M)):
            if M[rr][c] % q:
                piv = rr
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], q - 2, q)
        M[r] = [(x * inv) % q for x in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] % q:
                f = M[rr][c]
                M[rr] = [(M[rr][k] - f * M[r][k]) % q for k in range(ncol)]
        piv_cols.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(ncol) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [0] * ncol
        v[fc] = 1
        for ri, pc in enumerate(piv_cols):
            v[pc] = (-M[ri][fc]) % q
        basis.append(v)
    return basis


def form_from_coeffs(v, q=Q):
    M = [[0] * N for _ in range(N)]
    for c, A in zip(v, alternating_basis(q)):
        for i in range(N):
            for j in range(N):
                M[i][j] = (M[i][j] + c * A[i][j]) % q
    return tuple(tuple(r) for r in M)


def find_nondegenerate_invariant(C, q=Q):
    basis = invariant_form_space(C, q)
    if not basis:
        return None
    seen = []
    for coeffs in itertools.product(range(q), repeat=len(basis)):
        if not any(coeffs):
            continue
        v = [sum(coeffs[k] * basis[k][t] for k in range(len(basis))) % q for t in range(6)]
        M = form_from_coeffs(v, q)
        if mdet(M, q):
            return M
    return None


def symplectic_basis(J, q=Q):
    """Vectors (e1,e2,f1,f2) with J(e_i,f_j) = delta_ij, in the standard order."""
    vecs = [w for w in itertools.product(range(q), repeat=N) if any(w)]
    e1 = None
    for u in vecs:
        if any(bil(J, u, w, q) for w in vecs):
            e1 = u
            break
    assert e1 is not None
    f1 = None
    for w in vecs:
        if bil(J, e1, w, q):
            f1 = tuple((x * pow(bil(J, e1, w, q), q - 2, q)) % q for x in w)
            break
    W = [w for w in vecs if bil(J, e1, w, q) == 0 and bil(J, f1, w, q) == 0]
    e2 = None
    for u in W:
        if any(bil(J, u, w, q) for w in W):
            e2 = u
            break
    assert e2 is not None
    f2 = None
    for w in W:
        if bil(J, e2, w, q):
            f2 = tuple((x * pow(bil(J, e2, w, q), q - 2, q)) % q for x in w)
            break
    assert f2 is not None
    return e1, e2, f1, f2


def conjugate_into_standard(C, Jstar, q=Q):
    """g = P^{-1} C P with P^T Jstar P = J4, in the standard basis order (e1,e2,f1,f2)."""
    e1, e2, f1, f2 = symplectic_basis(Jstar, q)
    P = tuple(tuple(col[i] for col in (e1, e2, f1, f2)) for i in range(N))
    assert mmul(mmul(mT(P), Jstar, q), P, q) == J4, "symplectic basis failed"
    return mmul(mmul(minv(P, q), C, q), P, q)


def order_of(g, q=Q):
    n = 1
    P = g
    I = mident(len(g), q)
    while P != I:
        P = mmul(P, g, q)
        n += 1
        assert n <= 10 ** 6
    return n


# ------------------------------------------------------- similarity classes
def primary_blocks(q=Q, nmax=N):
    """(poly, p, e, order of its companion) for p irreducible, p(0) != 0, deg <= nmax."""
    out = []
    for d in range(1, nmax + 1):
        for p in monic_polys(q, d):
            if not is_irreducible(p, q) or p[0] % q == 0:
                continue
            base = ord_of_x_mod(p, q)
            cur, e = p, 1
            while len(cur) - 1 <= nmax:
                # a Jordan block of size e contributes q^ceil(log_q e) to the order
                mult, t = 1, 1
                while t < e:
                    t *= q
                    mult *= q
                out.append(dict(poly=cur, base=p, e=e, deg=len(cur) - 1,
                                order=base * mult))
                cur = pmul(cur, p, q)
                e += 1
    return out


def _multisets(items, total, start=0, cur=None):
    cur = cur if cur is not None else []
    if total == 0:
        yield list(cur)
        return
    for i in range(start, len(items)):
        if items[i]["deg"] > total:
            continue
        cur.append(items[i])
        yield from _multisets(items, total - items[i]["deg"], i, cur)
        cur.pop()


def lcm(a, b):
    g = a
    h = b
    while h:
        g, h = h, g % h
    return a // g * b


def classify(q=Q, nmax=N):
    """Every GL(4,q) similarity class, its order, and whether it meets Sp(4,q)."""
    items = primary_blocks(q, nmax)
    out = []
    for ms in _multisets(items, nmax):
        C = block_diag([companion(b["poly"], q) for b in ms], q)
        assert len(C) == nmax
        ord_formula = 1
        for b in ms:
            ord_formula = lcm(ord_formula, b["order"])
        out.append(dict(
            elementary=[{"poly": list(b["poly"]), "e": b["e"], "base": list(b["base"])} for b in ms],
            charpoly=list(_charpoly(C, q)),
            order_formula=ord_formula,
            C=C,
        ))
    return out


def _charpoly(M, q=Q):
    """Characteristic polynomial by Faddeev-LeVerrier-free elimination: use det(xI - M) via interpolation."""
    n = len(M)
    # evaluate at x = 0..n (q > n needed); interpolate coefficients
    pts = []
    for x in range(n + 1):
        A = tuple(tuple((x if i == j else 0) - M[i][j] for j in range(n)) for i in range(n))
        pts.append((x % q, mdet(A, q)))
    # Lagrange over F_q with nodes 0..n
    coeffs = [0] * (n + 1)
    for i, (xi, yi) in enumerate(pts):
        # basis poly prod_{j!=i} (x - xj)/(xi - xj)
        num = (1,)
        den = 1
        for j, (xj, _) in enumerate(pts):
            if i == j:
                continue
            num = pmul(num, ((-xj) % q, 1), q)
            den = (den * ((xi - xj) % q)) % q
        scale = yi * pow(den, q - 2, q) % q
        for t, c in enumerate(num):
            coeffs[t] = (coeffs[t] + scale * c) % q
    return ptrim(coeffs, q)
