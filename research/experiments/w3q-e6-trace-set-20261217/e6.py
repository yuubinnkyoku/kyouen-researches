"""The Weyl group of E6 acting on the 27 lines of a smooth cubic surface.

Model
-----
NS = Z^7 with basis (l, e_1, ..., e_6) and the symmetric form

    l.l = 1,   e_i.e_i = -1,   l.e_i = 0,   e_i.e_j = 0 (i != j),

which has signature (1,6) and discriminant -1.  The hyperplane (anticanonical)
class is h = 3l - sum e_i, with h.h = 3, and

    h^perp = { v : v.h = 0 } = E6 lattice,   |disc| = 3,   72 roots.

The 27 lines of the cubic surface:

    E_i  = e_i                        (6)
    L_ij = l - e_i - e_j   (i < j)    (15)
    C_i  = 2l - sum_{j != i} e_j      (6)

Each has square -1, each meets exactly 10 others, and the meeting graph is
srg(27,10,1,5).  The 27 classes span NS over Q, and

    sum of the 27 line classes = 9h,

so h lies in their Q-span and every permutation of the 27 lines that comes from
a form-preserving map fixes h.  Hence for every such map U

    tr(U | NS) = 1 + tr(U | h^perp).

Trace computation
-----------------
Let C be the 27x7 integer matrix whose rows are the line classes.  A
permutation p of the 27 lines acts by C -> P C, and the induced map U on
NS (x) Q satisfies  C U^T = P C,  so

    tr(U) = tr( (C^T C)^{-1} C^T P C ).

The trace is therefore a function of the permutation alone -- no faithfulness of
the permutation action is needed for it to be well defined.
"""

from fractions import Fraction

import itertools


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
    v = [0] * 7
    v[0] = 3
    for i in range(1, 7):
        v[i] = -1
    return tuple(v)


def meet_matrix():
    ls = lines()
    return [[dot(a, b) for b in ls] for a in ls]


def srg_check(n=27, k=10, lam=1, mu=5):
    """Return (ok, report) for the srg(27,10,1,5) claim on the meeting graph."""
    m = meet_matrix()
    rep = {}
    rep["size"] = len(m)
    rep["diagonal_all_minus_one"] = all(m[i][i] == -1 for i in range(len(m)))
    adj = [[1 if (i != j and m[i][j] == 1) else 0 for j in range(len(m))] for i in range(len(m))]
    rep["skew_entries_zero"] = all(
        (i == j) or (m[i][j] in (-1, 0, 1)) for i in range(len(m)) for j in range(len(m))
    )
    degs = sorted({sum(row) for row in adj})
    rep["degrees"] = degs
    lam_set = set()
    mu_set = set()
    for i in range(len(m)):
        for j in range(len(m)):
            if i == j:
                continue
            common = sum(adj[i][x] * adj[j][x] for x in range(len(m)))
            if adj[i][j]:
                lam_set.add(common)
            else:
                mu_set.add(common)
    rep["lambda_set"] = sorted(lam_set)
    rep["mu_set"] = sorted(mu_set)
    ok = (
        rep["size"] == n
        and degs == [k]
        and rep["diagonal_all_minus_one"]
        and rep["skew_entries_zero"]
        and sorted(lam_set) == [lam]
        and sorted(mu_set) == [mu]
    )
    return ok, rep


def roots():
    """All 72 roots of the E6 lattice h^perp (vectors of square -2 orthogonal to h).

    Exhaustive bounded search, so the answer does not depend on a guessed list.
    """
    out = []
    seen = set()
    for combo in itertools.product(range(-2, 3), repeat=6):
        for a in range(-2, 3):
            v = (a,) + combo
            if v in seen:
                continue
            if dot(v, h_class()) != 0:
                continue
            if dot(v, v) != -2:
                continue
            seen.add(v)
            out.append(v)
    out.sort()
    return out


def reflect(alpha, v):
    """Reflection in the root alpha (alpha.alpha = -2): v -> v + (v.alpha) alpha."""
    c = dot(v, alpha)
    return tuple(v[i] + c * alpha[i] for i in range(7))


def index_of(class_of_line, v):
    for i, u in enumerate(class_of_line):
        if u == v:
            return i
    return None


def perm_of_map(fn, ls=None):
    """Permutation of the 27 lines induced by fn, or None if fn does not permute them."""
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


def identity(n):
    return tuple(range(n))


def enumerate_group(gens, limit=200000):
    """Breadth-first closure of the given permutations.  Returns dict perm -> True."""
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
    """A small generating set, selected from the computed root set.

    s_{e_i - e_{i+1}} (i = 1..5) generate S_6 (order 720) acting on the e_i; adding
    the reflection in a root of shape l - e_i - e_j - e_k gives the full W(E6) of
    order 51840.  The root 2l - sum e_i is NOT a valid partner: with S_6 it generates
    only a group of order 1440 (measured, see run.py gate GEN_ORDER).  Roots are
    looked up in roots() rather than written down, so no sign is guessed.
    """
    ls = lines()
    rs = sorted(roots())
    chosen = []
    for i in range(1, 6):
        alpha = tuple(0 if k not in (i, i + 1) else (1 if k == i else -1) for k in range(7))
        if alpha not in rs:
            raise RuntimeError("e_%d - e_%d is not a root: %r" % (i, i + 1, alpha))
        chosen.append(alpha)
    extra = [a for a in rs if a[0] == 1]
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


def all_reflections_permute():
    """Every one of the 72 reflections permutes the 27 lines and the 72 roots."""
    ls = lines()
    rs = roots()
    rset = set(rs)
    bad_lines = []
    bad_roots = []
    for a in rs:
        if perm_of_map(lambda v, al=a: reflect(al, v), ls) is None:
            bad_lines.append(a)
        if any(reflect(a, r) not in rset for r in rs):
            bad_roots.append(a)
    return bad_lines, bad_roots, len(rs)


def _gram(mat):
    """C^T C for a list-of-rows matrix (integer)."""
    n = len(mat[0])
    return [[sum(mat[r][i] * mat[r][j] for r in range(len(mat))) for j in range(n)] for i in range(n)]


def _det(mat):
    n = len(mat)
    a = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        det *= a[col][col]
        inv = Fraction(1) / a[col][col]
        for r in range(col + 1, n):
            f = a[r][col] * inv
            if f:
                for c in range(col, n):
                    a[r][c] -= f * a[col][c]
    return det


def _inverse(mat):
    n = len(mat)
    a = [[Fraction(x) for x in row] + [Fraction(1 if i == j else 0) for j in range(n)] for i, row in enumerate(mat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("singular")
        a[col], a[piv] = a[piv], a[col]
        inv = Fraction(1) / a[col][col]
        a[col] = [x * inv for x in a[col]]
        for r in range(n):
            if r != col and a[r][col] != 0:
                f = a[r][col]
                a[r] = [a[r][c] - f * a[col][c] for c in range(2 * n)]
    return [row[n:] for row in a]


class TraceOracle(object):
    """tr(U | NS) for a permutation of the 27 lines, computed exactly.

    tr(U) = tr( (C^T C)^{-1} C^T P C ) with C the 27x7 class matrix.  We work with
    D = det(C^T C) and the integer matrix M = D (C^T C)^{-1} C^T, so that
    D * tr(U) is an integer sum, and check divisibility.
    """

    def __init__(self):
        self.ls = lines()
        c = self.ls
        gram = _gram(c)
        d = _det(gram)
        if d == 0:
            raise ValueError("the 27 line classes do not span a rank 7 lattice")
        inv = _inverse(gram)
        # M = D * (C^T C)^{-1} C^T  is 7 x 27 and integral for a suitable D.
        self.denom = 1
        for row in inv:
            for x in row:
                self.denom = self.denom * x.denominator // _gcd(self.denom, x.denominator)
        m_int = [[0] * 27 for _ in range(7)]
        for i in range(7):
            for j2 in range(27):
                s = Fraction(0)
                for k in range(7):
                    s += Fraction(inv[i][k]) * c[j2][k]
                val = s * self.denom
                if val.denominator != 1:
                    raise ValueError("non-integral scaling")
                m_int[i][j2] = int(val)
        # T[j][j2] = sum_k M[k][j] * C[j2][k]
        t = [[0] * 27 for _ in range(27)]
        for j in range(27):
            for j2 in range(27):
                t[j][j2] = sum(m_int[k][j] * c[j2][k] for k in range(7))
        self.t = t
        self.det_gram = d

    def trace_num(self, perm):
        return sum(self.t[j][perm[j]] for j in range(27))

    def trace(self, perm):
        num = self.trace_num(perm)
        den = self.denom
        if num % den != 0:
            raise ValueError("trace not integral for permutation %r" % (perm,))
        return num // den


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a
