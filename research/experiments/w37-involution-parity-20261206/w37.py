"""Self-contained W(3,q) for odd q, its involutions, and the two eigenspace caps.

Independent implementation: nothing is shared with any other experiment
directory, so objects built here can be used as a cross-check on the parity
theorem without importing the assumptions of an earlier lane.

Geometry
--------
V = F_q^4,  B(x,y) = x0*y2 - x2*y0 + x1*y3 - x3*y1   (non-degenerate alternating).
Points = the (q+1)(q^2+1) one-dimensional subspaces of V.
Lines  = the totally isotropic 2-dimensional subspaces; each carries q+1 points,
         each point lies on q+1 lines, two points lie on at most one line.

Involutions
-----------
For q odd every non-central involution of Sp(4,q) is +1 on a hyperbolic plane W
and -1 on W^perp, which is again a hyperbolic plane (the eigenspaces of a
self-adjoint involution are orthogonal, and each is non-degenerate).  Hence
involutions correspond bijectively to the non-isotropic 2-spaces, of which there
are q^2(q^2+1): 2450 at q=7, 650 at q=5, 90 at q=3.  The projective fixed points
of sigma are exactly A = P(W) and C = P(W^perp), q+1 points each, and A is
orthogonal to C pointwise.
"""

from itertools import product


class GFq:
    def __init__(self, q):
        self.q = q
        self._inv = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if (a * b) % q == 1:
                    self._inv[a] = b

    def inv(self, a):
        a %= self.q
        if a == 0:
            raise ZeroDivisionError("0 has no inverse")
        return self._inv[a]


def canon(v, F):
    q = F.q
    for x in v:
        x %= q
        if x:
            f = F.inv(x)
            return tuple((y * f) % q for y in v)
    raise ValueError("zero vector")


def rref2(u, v, F):
    """Canonical basis of span(u,v): the unique reduced row echelon form.

    RREF depends only on the row space, so it is invariant under swapping or
    rescaled combinations of the two input vectors; that is what makes it a hash
    key for a 2-space.
    """
    q = F.q
    rows = [[x % q for x in u], [x % q for x in v]]
    rank = 0
    for c in range(4):
        piv = next((r for r in range(rank, 2) if rows[r][c] % q), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        f = F.inv(rows[rank][c])
        rows[rank] = [(x * f) % q for x in rows[rank]]
        for r in range(2):
            if r != rank and rows[r][c] % q:
                g = rows[r][c]
                rows[r] = [(rows[r][k] - g * rows[rank][k]) % q for k in range(4)]
        rank += 1
        if rank == 2:
            break
    assert rank == 2, (u, v)
    return tuple(map(tuple, rows))


def mat_mul(a, b, q):
    n, m, p = len(a), len(b), len(b[0])
    out = [[0] * p for _ in range(n)]
    for i in range(n):
        ai, oi = a[i], out[i]
        for k in range(m):
            if ai[k]:
                aik, bk = ai[k], b[k]
                for j in range(p):
                    oi[j] = (oi[j] + aik * bk[j]) % q
    return out


def mat_vec(a, x, q):
    return [sum(a[i][j] * x[j] for j in range(len(x))) % q for i in range(len(a))]


def mat_inv(a, F):
    q, n = F.q, len(a)
    aug = [list(a[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next((r for r in range(c, n) if aug[r][c] % q), None)
        if piv is None:
            raise AssertionError("singular matrix")
        aug[c], aug[piv] = aug[piv], aug[c]
        f = F.inv(aug[c][c])
        aug[c] = [(x * f) % q for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c] % q:
                g = aug[r][c]
                aug[r] = [(aug[r][k] - g * aug[c][k]) % (q) for k in range(2 * n)]
    return [[x % q for x in row[n:]] for row in aug]


def mat_order(m, F, limit=2000):
    q, n = F.q, len(m)
    ident = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    cur = ident
    for k in range(1, limit + 1):
        cur = mat_mul(cur, m, q)
        if cur == ident:
            return k
    return None


class W3q:
    def __init__(self, q):
        self.q = q
        self.F = F = GFq(q)
        raw = [v for v in product(range(q), repeat=4) if any(v)]
        self.points = sorted({canon(v, F) for v in raw})
        self.pidx = {p: i for i, p in enumerate(self.points)}
        self.expected_points = (q + 1) * (q * q + 1)
        assert len(self.points) == self.expected_points, (len(self.points), self.expected_points)
        self.invtab = F._inv

        # all 2-spaces, canonicalised by rref, tagged isotropic or not
        spaces = {}
        n = len(self.points)
        for i in range(n):
            u = self.points[i]
            for j in range(i + 1, n):
                v = self.points[j]
                key = rref2(u, v, F)
                if key in spaces:
                    continue
                spaces[key] = self.bform(u, v) == 0
        self.iso_lines = [self.span_of(k) for k, deg in spaces.items() if deg]
        self.hyp_lines = [self.span_of(k) for k, deg in spaces.items() if not deg]
        assert len(self.iso_lines) == self.expected_points
        assert len(self.hyp_lines) == q * q * (q * q + 1), len(self.hyp_lines)
        self.iso_lines.sort()
        self.hyp_lines.sort()
        # line -> its point indices
        self.iso_pt_lines = [sorted(self.pidx[p] for p in L) for L in self.iso_lines]

    # -- basic arithmetic ----------------------------------------------
    def bform(self, x, y):
        return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % self.q

    def span_of(self, key):
        """The q+1 projective points of the 2-space with rref basis key."""
        q, F = self.q, self.F
        u, v = key
        pts = set()
        for a in range(q):
            for b in range(q):
                if a or b:
                    pts.add(canon([(a * u[k] + b * v[k]) % q for k in range(4)], F))
        assert len(pts) == q + 1, len(pts)
        return tuple(sorted(pts))

    # -- involutions ---------------------------------------------------
    def involution(self, W):
        """sigma = +1 on W, -1 on W^perp; returns (matrix, A, C)."""
        q, F = self.q, self.F
        u, v = W[0], W[1]                     # distinct points of a 2-space are a basis
        assert self.bform(u, v) != 0, "W must be non-isotropic"
        perp = [x for x in self.points
                if self.bform(x, u) == 0 and self.bform(x, v) == 0]
        assert len(perp) == q + 1, len(perp)
        # W^perp is a hyperbolic plane and W is non-degenerate, so W^perp misses W
        # entirely and any two of its points span it.
        a1, basis2 = perp[0], perp[1]
        M = [[u[k], v[k], a1[k], basis2[k]] for k in range(4)]
        Minv = mat_inv(M, F)
        E = [[u[k], v[k], 0, 0] for k in range(4)]
        Pplus = mat_mul(E, Minv, q)
        sigma = [[(2 * Pplus[i][j] - (1 if i == j else 0)) % q for j in range(4)] for i in range(4)]
        # sigma must be an involution in Sp
        assert mat_mul(sigma, sigma, q) == [[1 if i == j else 0 for j in range(4)] for i in range(4)]
        for x in self.points[:20]:
            for y in self.points[:20]:
                assert self.bform(mat_vec(sigma, x, q), mat_vec(sigma, y, q)) == self.bform(x, y)
        A = tuple(sorted(self.span_of((u, v))))
        C = tuple(sorted(self.span_of((a1, basis2))))
        return sigma, A, C

    def sigma_perm(self, sigma):
        q = self.q
        perm = []
        for p in self.points:
            img = canon(mat_vec(sigma, p, q), self.F)
            perm.append(self.pidx[img])
        return perm

    # -- group elements ------------------------------------------------
    def transvection(self, w):
        """tau_w : x -> x + B(x,w) w, of order q."""
        q = self.q
        col = [self.bform(_e(j), w) for j in range(4)]
        return [[((1 if i == j else 0) + w[i] * col[j]) % q for j in range(4)]
                for i in range(4)]

    def random_element(self, rng, length=40):
        q = self.q
        m = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
        for _ in range(length):
            w = rng.choice(self.points)
            m = mat_mul(self.transvection(w), m, q)
        return m

    def orbits(self, perm):
        seen = [False] * len(perm)
        out = []
        for i in range(len(perm)):
            if seen[i]:
                continue
            orb, j = [], i
            while not seen[j]:
                seen[j] = True
                orb.append(j)
                j = perm[j]
            out.append(tuple(orb))
        return sorted(out, key=lambda o: (len(o), o))



def _e(j):
    v = [0, 0, 0, 0]
    v[j] = 1
    return v
