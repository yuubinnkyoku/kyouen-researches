"""The isometry of a smooth cubic surface's 27 lines, and its characteristic polynomial.

Why this module exists
----------------------
Round 131 established the trace law: for a smooth cubic surface X over F_q (p != 3)

    #X(F_q) = 1 + q^2 + q * t,     t = tr(U | NS),

where U is the isometry of the Neron-Severi lattice NS induced by the permutation
of the 27 lines, and t takes only the nine values {-2,-1,0,1,2,3,4,5,7}.

The trace is the *first* moment.  The whole arithmetic is the class of U:

    #X(F_{q^n}) = 1 + q^{2n} + q^n * tr(U^n | NS)      for every n >= 1,

so the entire point-count sequence, and with it the zeta function

    Z(X, T) = 1 / ( (1-T)(1-q^2 T) Q(qT) ),    Q(z) = -z^7 * chi_U(1/z),

is a class function of U.  Two surfaces have the same zeta function exactly when
their isometries have the same characteristic polynomial chi_U.  This module
computes chi_U exactly for the genuine conjugacy classes of W(E6), which is what
that question needs.

Model
-----
NS = Z^7 with basis (l, e_1..e_6) and form diag(1, -1, ..., -1); h = 3l - sum e_i
has h.h = 3 and h^perp is the E6 root lattice with 72 roots.  The 27 lines are

    E_i = e_i (6),  L_ij = l - e_i - e_j (15),  C_i = 2l - sum_{j != i} e_j (6).

Because sum of the 27 line classes = 9h, h lies in their rational span and every
form-preserving map that permutes the 27 lines fixes h, so U = 1 (+) U|h^perp and
tr(U) = 1 + tr(U|h^perp).  This module does not assume that: it *measures* the
matrix of U on NS and gates that h is an eigenvector with eigenvalue 1.

Conventions
-----------
A permutation p of the 27 lines acts on the class matrix C (27x7, rows = line
classes) by C U^T = P C, i.e. (P C)[i] = C[p[i]].  Hence

    U = (C^T C)^{-1} C^T P C,

which is computed here with integer arithmetic only: with G = C^T C, D = det(G),
and G* = D * G^{-1} the adjugate, U = (G* (C^T P C)) / D, and every entry must be
divisible by D.  That divisibility is a gate, not an assumption.
"""

from fractions import Fraction

import itertools

# --------------------------------------------------------------------------
# The lattice
# --------------------------------------------------------------------------


def dot(a, b):
    """Intersection form on NS = Z^7 (basis l, e_1, ..., e_6)."""
    return a[0] * b[0] - sum(a[i] * b[i] for i in range(1, 7))


def lines():
    """The 27 line classes, in a fixed order."""
    out = []
    for i in range(1, 7):
        v = [0] * 7
        v[i] = 1
        out.append(tuple(v))
    for i in range(1, 7):
        for j in range(i + 1, 7):
            v = [0] * 7
            v[0] = 1
            v[i] = -1
            v[j] = -1
            out.append(tuple(v))
    for i in range(1, 7):
        v = [0] * 7
        v[0] = 2
        for j in range(1, 7):
            if j != i:
                v[j] = -1
        out.append(tuple(v))
    return out


def h_class():
    """The hyperplane (anticanonical) class h = 3l - sum e_i."""
    v = [0] * 7
    v[0] = 3
    for i in range(1, 7):
        v[i] = -1
    return tuple(v)


def roots():
    """The 72 roots of h^perp: vectors of square -2 orthogonal to h.

    Exhaustive bounded search, so the list is not a guess.
    """
    out = []
    seen = set()
    hv = h_class()
    for combo in itertools.product(range(-2, 3), repeat=6):
        for a in range(-2, 3):
            v = (a,) + combo
            if v in seen:
                continue
            if dot(v, hv) != 0:
                continue
            if dot(v, v) != -2:
                continue
            seen.add(v)
            out.append(v)
    out.sort()
    return out


def reflect(alpha, v):
    """Reflection in a root alpha (alpha.alpha = -2): v -> v + (v.alpha) alpha."""
    c = dot(v, alpha)
    return tuple(v[i] + c * alpha[i] for i in range(7))


# --------------------------------------------------------------------------
# Permutations
# --------------------------------------------------------------------------


def perm_of_map(fn, ls=None):
    """The permutation of the 27 lines induced by fn, or None."""
    if ls is None:
        ls = lines()
    idx = {}
    for i, u in enumerate(ls):
        idx[u] = i
    out = []
    for u in ls:
        w = fn(u)
        j = idx.get(w)
        if j is None:
            return None
        out.append(j)
    return tuple(out)


def compose(p, q):
    """(p o q)(i) = p[q[i]]."""
    return tuple(p[q[i]] for i in range(len(q)))


def inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def conjugate(g, p):
    """g p g^-1."""
    return compose(compose(g, p), inverse(g))


def identity(n):
    return tuple(range(n))


def enumerate_group(gens, limit=200000):
    """Breadth-first closure of permutations.  Returns dict perm -> True."""
    ident = identity(len(gens[0]))
    seen = {ident: True}
    frontier = [ident]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in seen:
                    seen[y] = True
                    new.append(y)
                    if len(seen) > limit:
                        raise RuntimeError("group larger than limit")
        frontier = new
    return seen


def generators():
    """A 6-element generating set of W(E6), selected from the computed roots.

    s_{e_i - e_{i+1}} for i = 1..5 generate S_6; adding the reflection in a root
    of shape l - e_i - e_j - e_k gives all 51,840.  Roots are looked up in
    roots() rather than written down, so no sign is guessed.  Round 131 measured
    that the root 2l - sum e_i is NOT a valid partner (it generates only 1440).
    """
    ls = lines()
    rs = sorted(roots())
    chosen = []
    for i in range(1, 6):
        alpha = tuple(0 if k not in (i, i + 1) else (1 if k == i else -1) for k in range(7))
        if alpha not in rs:
            raise RuntimeError("e_%d - e_%d is not a root" % (i, i + 1))
        chosen.append(alpha)
    extra = sorted(a for a in rs if a[0] == 1)
    if not extra:
        raise RuntimeError("no root of shape l - e_i - e_j - e_k found")
    chosen.append(extra[0])
    gens = []
    for alpha in chosen:
        p = perm_of_map(lambda v, a=alpha: reflect(a, v), ls)
        if p is None:
            raise RuntimeError("reflection in %r does not permute the 27 lines" % (alpha,))
        gens.append(p)
    return gens


def cycle_type(p):
    """Cycle type of a permutation, as a sorted tuple (descending)."""
    n = len(p)
    seen = [False] * n
    lengths = []
    for i in range(n):
        if seen[i]:
            continue
        j = i
        length = 0
        while not seen[j]:
            seen[j] = True
            j = p[j]
            length += 1
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def perm_order(p):
    """Order of a permutation."""
    from math import gcd

    o = 1
    for length in cycle_type(p):
        o = o * length // gcd(o, length)
    return o


# --------------------------------------------------------------------------
# Exact integer linear algebra
# --------------------------------------------------------------------------


def mat_mul(A, B):
    n, m, k = len(A), len(B[0]), len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def mat_vec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def mat_identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def mat_sub(A, B):
    return [[a - b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def bareiss_det(M):
    """Determinant by the fraction-free Bareiss algorithm (exact integers)."""
    A = [row[:] for row in M]
    n = len(A)
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    A[k], A[i] = A[i], A[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]


def adjugate(M):
    """D * M^{-1} for M integral with det D != 0 (cofactor matrix)."""
    n = len(M)
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [[M[r][c] for c in range(n) if c != i] for r in range(n) if r != j]
            out[j][i] = ((-1) ** (i + j)) * bareiss_det(minor)
    return out


def gram_of_lines():
    """G = C^T C for the 27x7 class matrix C."""
    ls = lines()
    return [[sum(ls[k][i] * ls[k][j] for k in range(27)) for j in range(7)] for i in range(7)]


def cross_of_perm(p, ls=None):
    """Q = C^T (P C), where (P C)[i] = C[p[i]]."""
    if ls is None:
        ls = lines()
    return [[sum(ls[k][i] * ls[p[k]][j] for k in range(27)) for j in range(7)] for i in range(7)]


def isometry_matrix(p, ctx=None):
    """The integral matrix of the isometry U induced by the permutation p.

    The permutation acts by U C[i] = C[p[i]] on the line classes, i.e.
    U C^T = C^T P^T.  Solving with the right inverse C (C^T C)^{-1} of C^T gives

        U = C^T P^T C G^{-1} = (G^{-1} C^T P C)^T,

    so the geometric U is the TRANSPOSE of G^{-1} C^T P C.  Round 131 computed
    G^{-1} C^T P C and used only its trace, which the transpose does not change;
    the transpose matters here because this round needs the matrix itself (to test
    that h is an eigenvector and to read off the characteristic polynomial, which
    is also transpose-invariant, but the eigenvector statement is not).

    Raises if U is not integral, which would mean the permutation does not come
    from a form-preserving map of the lattice.
    """
    if ctx is None:
        ctx = isometry_context()
    Gs, D = ctx["adj"], ctx["det"]
    Q = cross_of_perm(p, ctx["lines"])
    num = mat_mul(Gs, Q)
    out = []
    for row in num:
        r = []
        for x in row:
            if x % D != 0:
                raise RuntimeError("induced isometry is not integral: %d / %d" % (x, D))
            r.append(x // D)
        out.append(r)
    n = len(out)
    return [[out[j][i] for j in range(n)] for i in range(n)]


_CTX = {}


def isometry_context():
    if "adj" not in _CTX:
        G = gram_of_lines()
        _CTX["det"] = bareiss_det(G)
        _CTX["adj"] = adjugate(G)
        _CTX["lines"] = lines()
    return _CTX


def trace_int(M):
    return sum(M[i][i] for i in range(len(M)))


def mat_pow(M, k):
    R = mat_identity(len(M))
    for _ in range(k):
        R = mat_mul(R, M)
    return R


def mat_is_identity(M):
    return all(M[i][j] == (1 if i == j else 0) for i in range(len(M)) for j in range(len(M)))


def matrix_order(M, limit=64):
    """Smallest k >= 1 with M^k = I, or None."""
    R = mat_identity(len(M))
    for k in range(1, limit + 1):
        R = mat_mul(R, M)
        if mat_is_identity(R):
            return k
    return None


def char_poly(M):
    """Characteristic polynomial of an integral matrix, by Faddeev-LeVerrier.

    Returns [c_0, ..., c_n] with chi(x) = c_0 x^n + c_1 x^{n-1} + ... + c_n,
    c_0 = 1.  Every c_k is checked to be an integer.
    """
    n = len(M)
    Mf = [[Fraction(x) for x in row] for row in M]
    Mk = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    cs = [Fraction(1)]
    for k in range(1, n + 1):
        T = mat_mul(Mf, Mk)
        c = -sum(T[i][i] for i in range(n)) / k
        cs.append(c)
        T = [row[:] for row in T]
        for i in range(n):
            T[i][i] += c
        Mk = T
    out = []
    for c in cs:
        if c.denominator != 1:
            raise RuntimeError("characteristic polynomial has a non-integer coefficient: %r" % (c,))
        out.append(int(c))
    return out


def char_poly_holds(M, cs):
    """Cayley-Hamilton check: sum_k cs[k] * M^(n-k) == 0.

    The exponents must run DESCENDING with k, because cs[0] is the coefficient of
    x^n.  Writing the sum ascending instead silently checks the reciprocal
    polynomial, which for these matrices annihilates M as well -- the characteristic
    polynomial is anti-palindromic (see chi_is_reciprocal), so an ascending check
    passes without testing anything.  This gate is written descending on purpose.
    """
    n = len(M)
    acc = [[0] * n for _ in range(n)]
    P = mat_identity(n)
    for k in range(n, -1, -1):
        coef = cs[n - k]
        for i in range(n):
            for j in range(n):
                acc[i][j] += coef * P[i][j]
        if k > 0:
            P = mat_mul(P, M)
    return all(acc[i][j] == 0 for i in range(n) for j in range(n))


def chi_is_reciprocal(cs, det):
    """Whether x^n chi(1/x) = -det * chi(x), n = degree.

    This is Poincare duality on H^2 in coefficient form: the eigenvalue multiset of
    an integral matrix is stable under Galois, hence under lambda -> 1/lambda, so the
    reciprocal polynomial is chi up to the sign (-1)^n det.
    """
    return list(cs)[::-1] == [-det * c for c in cs]


def det_one_minus_x_times(M):
    """det(I - x M) as a polynomial in x, coefficient list low to high.

    Computed by cofactor expansion, which is a different algorithm from the
    Faddeev-LeVerrier recursion used by char_poly, so comparing the two is a real
    cross-check rather than a restatement.
    """
    n = len(M)
    P = []
    for i in range(n):
        row = []
        for j in range(n):
            e = [1 if i == j else 0]
            row.append(e if M[i][j] == 0 else [1 if i == j else 0, -M[i][j]])
        P.append(row)
    return _det_rec(P)


def _poly_mul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return out


def _poly_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        out[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    while out and out[-1] == 0:
        out.pop()
    return out


def _det_rec(P):
    n = len(P)
    if n == 1:
        return list(P[0][0])
    total = []
    for j in range(n):
        minor = [[P[i][k] for k in range(n) if k != j] for i in range(1, n)]
        term = _poly_mul(P[0][j], _det_rec(minor))
        if j % 2:
            term = [-c for c in term]
        total = _poly_add(total, term)
    return total


def power_sums(M, count):
    """[tr(M^1), ..., tr(M^count)]."""
    out = []
    P = mat_identity(len(M))
    for _ in range(count):
        P = mat_mul(P, M)
        out.append(trace_int(P))
    return out


def char_poly_from_power_sums(p, n=None):
    """Recover the characteristic polynomial from the power sums by Newton's identities.

    p[k-1] = tr(M^k) for k = 1..n; c_0 = 1 and
        k * c_k = -sum_{j=1..k} p[j-1] * c_{k-j}.
    """
    if n is None:
        n = len(p)
    cs = [Fraction(1)]
    for k in range(1, n + 1):
        s = sum(p[j - 1] * cs[k - j] for j in range(1, k + 1))
        cs.append(-s / k)
    out = []
    for c in cs:
        if c.denominator != 1:
            raise RuntimeError("Newton recovery gave a non-integer coefficient")
        out.append(int(c))
    return out


def zeta_numerator(cs):
    """Q with P_2(T) = Q(qT), where P_2(T) = det(1 - T F | H^2) and F|H^2 = q U.

    Q(z) = det(I - zU) = z^7 chi_U(1/z) = sum_k c_k z^k, so Q is exactly the
    coefficient vector of chi in its given (descending) order.  The identity
    P_2(T) = Q(qT) is what turns a characteristic polynomial into a zeta function

        Z(X,T) = 1 / ((1 - T)(1 - q^2 T) Q(qT)),

    and it gives sum_i (q lambda_i)^n = q^n t_n, which is the trace law K2537.
    """
    return list(cs)


# --------------------------------------------------------------------------
# Conjugacy classes
# --------------------------------------------------------------------------


def conjugacy_classes(gens):
    """Genuine conjugacy classes of the generated group, as a list of lists.

    The class of p is the orbit of p under conjugation by the group; it suffices
    to expand by the generators and their inverses, because they generate the
    action.  This is a graph search on the group, so it costs O(|G| * |gens|)
    permutation compositions rather than O(|G|^2).
    """
    G = enumerate_group(gens)
    elements = list(G)
    index = {p: i for i, p in enumerate(elements)}
    # The conjugation steps, as (s, s^-1) pairs; both are needed because the
    # orbit graph is undirected only when the inverse action is available.
    steps = [(g, inverse(g)) for g in gens]
    seen = [False] * len(elements)
    classes = []
    for start in range(len(elements)):
        if seen[start]:
            continue
        seen[start] = True
        comp = [start]
        stack = [start]
        while stack:
            x = stack.pop()
            px = elements[x]
            for s, si in steps:
                y = index[compose(compose(s, px), si)]
                if not seen[y]:
                    seen[y] = True
                    comp.append(y)
                    stack.append(y)
        classes.append(sorted(comp))
    classes.sort(key=lambda c: (-len(c), c[0]))
    return classes, elements, G


# --------------------------------------------------------------------------
# Polynomials in one variable, coefficient lists low to high
# --------------------------------------------------------------------------


def poly_strip(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_divmod_int(a, b):
    """Exact division of integer polynomials; b must have leading coefficient 1."""
    a = poly_strip(a)
    b = poly_strip(b)
    if not b:
        raise ZeroDivisionError
    if b[-1] != 1:
        raise ValueError("divisor is not monic")
    q = [0] * max(0, len(a) - len(b) + 1)
    while len(a) >= len(b) and a:
        shift = len(a) - len(b)
        c = a[-1]
        q[shift] = c
        for i in range(len(b)):
            a[shift + i] -= c * b[i]
        a = poly_strip(a)
    return poly_strip(q), a


def poly_mul_int(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return poly_strip(out)


def poly_mod_int(a, m):
    return poly_divmod_int(a, m)[1]


def char_poly_supported_on_order_th_roots(cs, order):
    """Whether every eigenvalue of U is an order-dividing-`order` root of unity.

    Two tempting criteria are BOTH wrong here, and both were measured on the
    order-3 class with chi = x^7 - 3x^6 + x^5 + 5x^4 - 5x^3 - x^2 + 3x - 1:

      * "chi divides x^order - 1" fails, because chi has degree 7 > 3 and repeated
        roots; it also demands multiplicity one (chi(omega) = 9(omega - 1) != 0);
      * "x^order = x mod chi" fails for the same degree reason, since it would
        require chi to divide x^order - x, of degree 3.

    The statement that is actually equivalent to "every root of chi satisfies
    lambda^order = 1" is that chi divides (x^order - 1)^deg(chi): the right-hand
    side has every order-th root of unity with multiplicity 7, which is at least the
    multiplicity any degree-7 polynomial can give it.
    """
    m = list(cs)[::-1]
    if not m or m[-1] != 1:
        raise ValueError("chi is not monic")
    b = [-1] + [0] * (order - 1) + [1]
    big = [1]
    for _ in range(len(m) - 1):
        big = poly_mul_int(big, b)
    # chi divides big means big = q * chi, i.e. big reduced modulo chi is zero.
    # Writing poly_mod_int(chi, big) instead returns chi itself, because chi has the
    # smaller degree, and that reported "not divisible" for all 25 classes -- the
    # direction of the reduction matters and was measured wrong first.
    return poly_mod_int(big, m) == []


def minimal_period(seq):
    """The least p > 0 with seq[i] == seq[i % p] for every i, or len(seq) if none."""
    n = len(seq)
    for k in range(1, n + 1):
        if all(seq[i] == seq[i % k] for i in range(n)):
            return k
    return n
