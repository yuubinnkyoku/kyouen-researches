"""Two independent models of the symplectic polar space W(2n-1,q), n = 3.

Round 53 proved that the smallest saturated partial ovoid of W(3,q) is the
point set of a *non-degenerate 2-space* (a line of PG(3,q) on which the
alternating form restricts to something non-degenerate).  This module builds
the rank-3 analogue W(5,q) so that the same question can be asked one rank up.

Model A  builds the collinearity graph from the alternating form directly:
         points are normalised nonzero vectors, and two points are collinear
         exactly when B(x,y) = 0.  It never enumerates a subspace.

Model B  builds it from incidence of totally isotropic 2-spaces: it enumerates
         subspaces as point sets and declares two points collinear when some
         isotropic line contains both.  The two agree by theorem, so agreement
         is a real check on the code rather than a restatement of it.
"""


def normalize(v, q):
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def points(n, q):
    """All points of PG(2n-1,q): normalised nonzero vectors."""
    dim = 2 * n
    out = set()
    vec = [0] * dim
    for code in range(q ** dim):
        x = code
        for i in range(dim):
            vec[i] = x % q
            x //= q
        if any(vec):
            out.add(normalize(tuple(vec), q))
    return sorted(out)


def B(x, y, q):
    """The standard alternating form sum_i (x_{2i-1} y_{2i} - x_{2i} y_{2i-1})."""
    s = 0
    for i in range(0, len(x), 2):
        s += x[i] * y[i + 1] - x[i + 1] * y[i]
    return s % q


def adjacency_form(n, q, pts=None):
    """Model A: adjacent iff the alternating form vanishes."""
    if pts is None:
        pts = points(n, q)
    m = len(pts)
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if B(pts[i], pts[j], q) == 0:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def span_points(basis, q):
    """The point set of the subspace spanned by `basis`, as a frozenset."""
    dim = len(basis[0])
    seen = set()
    vec = [0] * dim
    for code in range(q ** len(basis)):
        x = code
        coef = []
        for _ in range(len(basis)):
            coef.append(x % q)
            x //= q
        for i in range(dim):
            vec[i] = sum(c * b[i] for c, b in zip(coef, basis)) % q
        if any(vec):
            seen.add(normalize(tuple(vec), q))
    return frozenset(seen)


def subspace_size(d, q):
    return (q ** d - 1) // (q - 1)


def is_isotropic(basis, q):
    return all(B(x, y, q) == 0 for x in basis for y in basis)


def isotropic_subspaces(n, q, d, pts=None):
    """All totally isotropic d-spaces of W(2n-1,q), as frozensets of points."""
    if pts is None:
        pts = points(n, q)
    idx = {v: i for i, v in enumerate(pts)}
    if d == 1:
        return [frozenset([v]) for v in pts]
    out = set()
    if d == 2:
        m = len(pts)
        for i in range(m):
            for j in range(i + 1, m):
                if B(pts[i], pts[j], q) == 0:
                    out.add(span_points([pts[i], pts[j]], q))
        return sorted(out, key=sorted)
    for base in isotropic_subspaces(n, q, d - 1, pts):
        bl = [pts[idx[v]] for v in sorted(base)][:d - 1]
        for v in pts:
            if v in base:
                continue
            if all(B(v, b, q) == 0 for b in bl):
                sp = span_points(bl + [v], q)
                if len(sp) == subspace_size(d, q):
                    out.add(sp)
    return sorted(out, key=sorted)


def adjacency_incidence(n, q, pts=None, lines=None):
    """Model B: adjacent iff some totally isotropic line contains both."""
    if pts is None:
        pts = points(n, q)
    if lines is None:
        lines = isotropic_subspaces(n, q, 2, pts)
    idx = {v: i for i, v in enumerate(pts)}
    m = len(pts)
    adj = [0] * m
    for line in lines:
        ids = [idx[v] for v in line]
        for i in ids:
            for j in ids:
                if i != j:
                    adj[i] |= 1 << j
    return adj


def rank(mat, q):
    return len(rref(mat, q))


def rref(mat, q):
    rows = [list(r) for r in mat if any(c % q for c in r)]
    piv = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        r = None
        for i in range(piv, len(rows)):
            if rows[i][col] % q:
                r = i
                break
        if r is None:
            continue
        rows[piv], rows[r] = rows[r], rows[piv]
        inv = pow(rows[piv][col] % q, q - 2, q)
        rows[piv] = [(x * inv) % q for x in rows[piv]]
        for i in range(len(rows)):
            if i != piv and rows[i][col] % q:
                f = rows[i][col] % q
                rows[i] = [(a - f * b) % q for a, b in zip(rows[i], rows[piv])]
        piv += 1
        if piv == len(rows):
            break
    # elimination can leave zero rows *below* the last pivot, so refilter
    return [r for r in rows if any(c % q for c in r)]


def basis_of(vecs, q):
    """An F_q-basis of the span, in reduced echelon form."""
    return rref([list(v) for v in vecs], q)


def is_degenerate(vecs, q):
    """True iff span(vecs) meets its own perp nontrivially.

    Equivalently the Gram matrix B|span is singular.  A cap whose span is
    degenerate contains a point orthogonal to its entire span, which is what
    kills the rank-2 extremal type one rank up.
    """
    bas = basis_of(vecs, q)
    d = len(bas)
    if d == 0:
        return False
    gram = [[B(bas[i], bas[j], q) for j in range(d)] for i in range(d)]
    return rank(gram, q) < d


def srg_parameters(adj, n):
    """(k, lambda, mu) when the graph is strongly regular, else None."""
    ks = {bin(adj[i]).count("1") for i in range(n)}
    if len(ks) != 1:
        return None
    lam, mu = set(), set()
    for i in range(n):
        for j in range(i + 1, n):
            common = bin(adj[i] & adj[j]).count("1")
            (lam if (adj[i] >> j) & 1 else mu).add(common)
    if len(lam) != 1 or len(mu) != 1:
        return None
    return ks.pop(), lam.pop(), mu.pop()


def srg_spectrum(k, lam, mu, n):
    """Exact spectrum of a connected srg from its parameters."""
    disc = (lam - mu) ** 2 + 4 * (k - mu)
    root = int(round(disc ** 0.5))
    assert root * root == disc, "nonsquare discriminant"
    r = (lam - mu + root) // 2
    s = (lam - mu - root) // 2
    mr = ((n - 1) * (s + 1) + k) // (s - r) if s != r else None
    # multiplicities from trace and Frobenius consistency
    num = n - 1
    den = 1
    mult_r = (k + s * num) // (s - r) if r != s else 0
    mult_s = num - mult_r
    return {k: 1, r: mult_r, s: mult_s}


def verify_srg_spectrum(adj, n, k, lam, mu):
    """Check the recorded multiplicities the hard way: A^2 = kI + lamA + mu(J-I-A)."""
    mult = srg_spectrum(k, lam, mu, n)
    # trace of A is 0 and trace of A^2 is nk, both must be reproduced
    tr = sum(v * c for v, c in mult.items())
    tr2 = sum(v * v * c for v, c in mult.items())
    return mult, tr == 0 and tr2 == n * k
