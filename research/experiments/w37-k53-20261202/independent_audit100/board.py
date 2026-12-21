"""Fresh W(3,q) board, written from the definition only.

points  = 1-dimensional subspaces of F_q^4
form    B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (alternating, non-degenerate)
lines   = totally isotropic 2-dimensional subspaces (projective lines)

No code from the audited artifacts is imported or copied.
"""

from itertools import product


def _inv(a, q):
    """inverse of a in F_q, q prime (Fermat)."""
    return pow(a % q, q - 2, q)


def canon(v, q):
    """canonical representative of the 1-space spanned by v: first nonzero entry = 1."""
    for c in v:
        if c % q:
            ic = _inv(c, q)
            return tuple((x * ic) % q for x in v)
    raise ValueError("zero vector has no 1-space")


def form(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2])


def normalize(v, q):
    return tuple(x % q for x in v)


def span_points(basis, q, idx, points):
    """set of point indices of the projective span of the given vectors."""
    out = set()
    k = len(basis)
    for coeffs in product(range(q), repeat=k):
        if not any(coeffs):
            continue
        v = [0, 0, 0, 0]
        for c, b in zip(coeffs, basis):
            if c:
                for i in range(4):
                    v[i] += c * b[i]
        out.add(idx[canon(normalize(v, q), q)])
    return frozenset(out)


class Board:
    def __init__(self, q, verbose=False):
        self.q = q
        pts = set()
        for v in product(range(q), repeat=4):
            if any(v):
                pts.add(canon(v, q))
        self.points = sorted(pts)
        self.n = len(self.points)
        self.idx = {p: i for i, p in enumerate(self.points)}
        assert self.n == q ** 3 + q ** 2 + q + 1, (self.n, q)

        # lines: totally isotropic 2-spaces, built as spans of isotropic pairs
        lines = {}
        P = self.points
        for i in range(self.n):
            pi = P[i]
            for j in range(i + 1, self.n):
                pj = P[j]
                if form(pi, pj) % q:
                    continue
                s = span_points([pi, pj], q, self.idx, P)
                if s not in lines:
                    lines[s] = len(lines)
        self.lines = [None] * len(lines)
        for s, li in lines.items():
            self.lines[li] = tuple(sorted(s))
        self.nlines = len(self.lines)
        assert self.nlines == q ** 3 + q ** 2 + q + 1, (self.nlines, q)

        self.point_lines = [[] for _ in range(self.n)]
        for li, L in enumerate(self.lines):
            for p in L:
                self.point_lines[p].append(li)
        # adjacency (collinearity) as sorted lists
        self.adj = []
        for p in range(self.n):
            nb = set()
            for li in self.point_lines[p]:
                nb.update(self.lines[li])
            nb.discard(p)
            self.adj.append(sorted(nb))

        # structural self-checks: GQ(3,q)-ish srg parameters
        qq = q
        assert all(len(L) == q + 1 for L in self.lines)
        assert all(len(self.point_lines[p]) == q + 1 for p in range(self.n))
        # every pair of collinear points on exactly one line
        seen = set()
        for L in self.lines:
            for a in range(len(L)):
                for b in range(a + 1, len(L)):
                    key = (L[a], L[b])
                    assert key not in seen, ("pair on two lines", key)
                    seen.add(key)
        assert len(seen) == self.n * q * (q + 1) // 2
        self.npairs = len(seen)
        if verbose:
            print(f"q={q}: {self.n} points, {self.nlines} lines, "
                  f"{len(seen)} collinear pairs")

    # ---------- helpers ----------
    def point_of(self, v):
        return self.idx[canon(normalize(v, self.q), self.q)]

    def perp_plane(self, p):
        """P_p = {u : B(u, point_p) = 0}: the polar plane of p (q^2+q+1 points)."""
        pp = self.points[p]
        q = self.q
        out = []
        for u in range(self.n):
            if form(self.points[u], pp) % q == 0:
                out.append(u)
        return out

    def line_through(self, a, b):
        """index of the unique line through the collinear pair a,b."""
        for li in self.point_lines[a]:
            if b in self.lines[li]:
                return li
        raise ValueError("not collinear")

    def line_points(self, a, b):
        return self.lines[self.line_through(a, b)]

    def polar_line(self, L):
        """orthogonal complement of a projective line (a 2-space) -> point set or None."""
        q = self.q
        basis = [self.points[p] for p in list(L)[:2]]
        # solve B(v, r) = 0 for r in basis
        sols = []
        for v in product(range(q), repeat=4):
            if not any(v):
                continue
            if all(form(v, r) % q == 0 for r in basis):
                sols.append(self.idx[canon(v, q)])
        return frozenset(sols)

    def line_by_points(self, pts):
        s = frozenset(pts)
        for li in self.point_lines[next(iter(s))]:
            if frozenset(self.lines[li]) == s:
                return li
        return None

    def collinear(self, a, b):
        return b in self.adj[a]


def block(board, C):
    """is C a blocking set (meets every line)?"""
    covered = [False] * board.nlines
    for p in C:
        for li in board.point_lines[p]:
            covered[li] = True
    return all(covered)
