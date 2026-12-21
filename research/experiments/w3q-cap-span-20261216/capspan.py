"""Round 121 engine: caps as Gram matrices.

The cap complex of a rank-2 polar space has faces = caps = sets of pairwise
non-collinear points.  Collinearity in these geometries *is* orthogonality for an
explicit sesquilinear form on a 4-dimensional vector space:

    W(3,q)     symplectic form, points = all 1-spaces
    H(3,q^2)   Hermitian form, points = isotropic 1-spaces
    GQ(2,4)    the dual of H(3,4): points = its 27 lines, collinear = meeting

So a cap is exactly a set S of points whose Gram matrix G_S = (<s_i,s_j>) has all
off-diagonal entries non-zero, and the structure of a cap is the structure of the
restriction of the form to its span U:

    rank G_S = dim U - dim rad(U) = dim(U / rad U)          (Rank Lemma)

because S spans U, so G_S and the Gram matrix of any basis of U represent the same
form on U, and the rank of a form equals dim U minus the dimension of its radical.
Consequently the reduction S -> PG(U/rad U) is injective (two vectors with the same
image differ by an element of the radical, hence are orthogonal), so |S| is at most
the number of 1-spaces of U/rad U.
"""
import hashlib
import itertools
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


# ------------------------------------------------------------------ finite fields
class Prime(object):
    """F_q for prime q."""

    def __init__(self, q):
        self.q = q
        self.name = "F_%d" % q

    def add(self, a, b):
        return (a + b) % self.q

    def sub(self, a, b):
        return (a - b) % self.q

    def mul(self, a, b):
        return (a * b) % self.q

    def neg(self, a):
        return (-a) % self.q

    def inv(self, a):
        return pow(a, self.q - 2, self.q)

    def conj(self, a):
        return a

    def elements(self):
        return list(range(self.q))


class GF4(object):
    """F_4 = F_2[w]/(w^2 + w + 1).  Elements are ints a0 + 2*a1, i.e. bit pairs."""

    q = 4
    name = "F_4"
    _MUL = (
        (0, 0, 0, 0),
        (0, 1, 2, 3),
        (0, 2, 3, 1),
        (0, 3, 1, 2),
    )

    def add(self, a, b):
        return a ^ b

    def sub(self, a, b):
        return a ^ b

    def mul(self, a, b):
        return self._MUL[a][b]

    def neg(self, a):
        return a

    def inv(self, a):
        return (0, 1, 3, 2)[a]

    def conj(self, a):
        # a0 + a1 w  ->  a0 + a1 w^2 = (a0 + a1) + a1 w
        return (a ^ (a >> 1)) | ((a >> 1) << 1)

    def elements(self):
        return [0, 1, 2, 3]


# ------------------------------------------------------------------ vector helpers
def normalise(f, v):
    """Rescale v so its first non-zero entry is 1.  Zero vector -> None."""
    for c in v:
        if c != 0:
            iv = f.inv(c)
            return tuple(f.mul(iv, x) for x in v)
    return None


def rref(f, rows, n=4):
    """Reduced row echelon form; zero rows dropped.  Canonical key of a subspace."""
    rows = [list(r) for r in rows]
    r = 0
    for c in range(n):
        p = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        iv = f.inv(rows[r][c])
        rows[r] = [f.mul(iv, x) for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [f.sub(rows[i][j], f.mul(fac, rows[r][j])) for j in range(n)]
        r += 1
    return tuple(tuple(x) for x in rows if any(y != 0 for y in x))


def rank(f, mat):
    """Rank over the field of a list of rows."""
    if not mat:
        return 0
    rows = [list(r) for r in mat]
    r = 0
    width = len(rows[0])
    for c in range(width):
        p = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        iv = f.inv(rows[r][c])
        rows[r] = [f.mul(iv, x) for x in rows[r]]
        for i in range(r + 1, len(rows)):
            if rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [f.sub(rows[i][j], f.mul(fac, rows[r][j])) for j in range(width)]
        r += 1
    return r


# ------------------------------------------------------------------ geometries
SYMPLECTIC = "symplectic"
HERMITIAN = "hermitian"


def bilinear(kind, f, x, y):
    """<x,y> for the standard rank-2 form in 4 variables."""
    if kind == SYMPLECTIC:
        return f.sub(
            f.add(f.mul(x[0], y[1]), f.mul(x[2], y[3])),
            f.add(f.mul(x[1], y[0]), f.mul(x[3], y[2])),
        )
    # Hermitian, hyperbolic pairs (0,1) and (2,3): h(x,y) = sum x_i conj(y_j)
    return f.add(
        f.add(f.mul(x[0], f.conj(y[1])), f.mul(x[1], f.conj(y[0]))),
        f.add(f.mul(x[2], f.conj(y[3])), f.mul(x[3], f.conj(y[2]))),
    )


def build_space(kind, f):
    """Points (1-spaces; isotropic only for Hermitian), the form matrix, lines."""
    pts = []
    for v in itertools.product(f.elements(), repeat=4):
        if all(c == 0 for c in v):
            continue
        w = normalise(f, v)
        if kind == HERMITIAN and bilinear(kind, f, w, w) != 0:
            continue
        if w not in pts:
            pts.append(w)
    pts.sort()
    index = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    orth = [[bilinear(kind, f, p, q) == 0 for q in pts] for p in pts]
    # non-collinearity graph: adjacency without the diagonal
    noncol = [0] * n
    for i in range(n):
        mask = 0
        for j in range(n):
            if i != j and not orth[i][j]:
                mask |= 1 << j
        noncol[i] = mask
    col = [0] * n
    for i in range(n):
        mask = 0
        for j in range(n):
            if i != j and orth[i][j]:
                mask |= 1 << j
        col[i] = mask
    lines = find_lines(f, pts, orth)
    return {
        "kind": kind,
        "field": f,
        "points": pts,
        "index": index,
        "orth": orth,
        "noncollinear": noncol,
        "collinear": col,
        "lines": lines,
    }


def find_lines(f, pts, orth):
    """Totally isotropic 2-spaces: the lines of the generalized quadrangle."""
    index = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if not orth[i][j]:
                continue
            row = rref(f, [pts[i], pts[j]])
            if len(row) == 2:
                lines.add(row)
    # every point of the totally isotropic 2-space must be in the point set
    out = []
    for basis in lines:
        members = []
        # enumerate the 1-spaces of span(basis)
        for coeffs in itertools.product(f.elements(), repeat=len(basis)):
            if all(c == 0 for c in coeffs):
                continue
            v = [0, 0, 0, 0]
            for c, b in zip(coeffs, basis):
                for k in range(4):
                    v[k] = f.add(v[k], f.mul(c, b[k]))
            w = normalise(f, v)
            if w in index and index[w] not in members:
                members.append(index[w])
        out.append(sorted(members))
    out.sort()
    return out


def dual_board(board, f):
    """Dual generalized quadrangle: points are lines, collinear = meeting.

    The lines of the dual are the STARS of the primal: the set of primal lines
    through a primal point.  They are not the (s+1)-cliques of the collinearity
    graph -- in a generalized quadrangle three pairwise collinear points need not be
    on a common line, so maximal-clique enumeration would over-count (73 vs 45 on
    dual(H(3,4))).
    """
    lines = board["lines"]
    n = len(lines)
    sets = [set(L) for L in lines]
    col = [0] * n
    noncol = [0] * n
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if sets[i] & sets[j]:
                col[i] |= 1 << j
            else:
                noncol[i] |= 1 << j
    stars = []
    for p in range(len(board["points"])):
        star = sorted(j for j in range(n) if p in sets[j])
        if len(star) >= 2:
            stars.append(star)
    stars.sort()
    return {
        "kind": "dual",
        "field": f,
        "points": lines,
        "orth": None,
        "noncollinear": noncol,
        "collinear": col,
        "lines": stars,
        "dual_of": board,
    }


# ------------------------------------------------------------------ cap enumeration
def enumerate_caps(noncollinear, n, limit_size=None):
    """All caps as bitmasks, grouped by size.  Depth-first with a candidate mask."""
    full = (1 << n) - 1
    by_size = {}

    def rec(mask, cands, size):
        by_size.setdefault(size, []).append(mask)
        if limit_size is not None and size >= limit_size:
            return
        c = cands
        while c:
            low = c & -c
            c ^= low
            v = low.bit_length() - 1
            rec(mask | low, c & noncollinear[v], size + 1)

    rec(0, full, 0)
    return by_size


def maximal_caps(caps):
    """Caps not properly contained in another cap."""
    all_caps = [m for size in caps for m in caps[size]]
    all_caps.sort(key=lambda m: -bin(m).count("1"))
    kept = []
    for m in all_caps:
        if not any((m & k) == m for k in kept):
            kept.append(m)
    return kept


def span_data(f, points, mask, kind=SYMPLECTIC):
    """dim span, dim radical, rank of the Gram matrix, for a cap given as a mask."""
    idx = [i for i in range(len(points)) if mask >> i & 1]
    vecs = [points[i] for i in idx]
    basis = rref(f, vecs)
    dim_u = len(basis)
    gram = [[bilinear(kind, f, a, b) for b in basis] for a in basis]
    r = rank(f, gram)
    return dim_u, dim_u - r, r


def gram_rank(f, points, mask, kind):
    idx = [i for i in range(len(points)) if mask >> i & 1]
    vecs = [points[i] for i in idx]
    gram = [[bilinear(kind, f, a, b) for b in vecs] for a in vecs]
    return rank(f, gram)


def hist_pairs(masks, n):
    """Histogram of |X cap Y| over unordered pairs."""
    out = {}
    for i in range(len(masks)):
        a = masks[i]
        for j in range(i + 1, len(masks)):
            k = bin(a & masks[j]).count("1")
            out[k] = out.get(k, 0) + 1
    return out


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()
