"""Independent audit 106 -- fresh code.

Model: W(3,q) = symplectic polar space of PG(3,q), B(x,y)=x0y1-x1y0+x2y3-x3y2.
Everything recomputed from scratch; no import of prior experiment code.
"""
import itertools
import numpy as np

J4 = np.array([[0, 1, 0, 0],
               [-1, 0, 0, 0],
               [0, 0, 0, 1],
               [0, 0, -1, 0]], dtype=np.int64)


class W3q:
    def __init__(self, q):
        self.q = q
        # all nonzero vectors, canonical representative: first nonzero coord == 1
        pts = []
        for v in itertools.product(range(q), repeat=4):
            if all(c == 0 for c in v):
                continue
            first = next(c for c in v if c != 0)
            inv = pow(first, q - 2, q) if q > 2 else 1
            w = tuple((c * inv) % q for c in v)
            if w not in pts:
                pts.append(w)
        pts.sort()
        self.pts = pts
        self.n = len(pts)
        self.pidx = {p: i for i, p in enumerate(pts)}
        self.X = np.array(pts, dtype=np.int64)
        self.B = (self.X @ J4 @ self.X.T) % q          # B[i,j]==0 <=> perpendicular
        self.perp = [[j for j in range(self.n) if self.B[i, j] == 0] for i in range(self.n)]
        # totally isotropic lines
        seen = {}
        for i in range(self.n):
            for j in range(i + 1, self.n):
                if self.B[i, j] % q:
                    continue
                span = set()
                for a in range(q):
                    for b in range(q):
                        if a == 0 and b == 0:
                            continue
                        v = (a * self.X[i] + b * self.X[j]) % q
                        first = next(c for c in v if c != 0)
                        inv = pow(int(first), q - 2, q) if q > 2 else 1
                        span.add(tuple(int(c) * inv % q for c in v))
                key = frozenset(self.pidx[t] for t in span)
                if key not in seen:
                    seen[key] = None
        self.lines = [sorted(s) for s in seen]
        self.nlines = len(self.lines)
        self.lset = {frozenset(L): k for k, L in enumerate(self.lines)}
        # line index through a pair / through a point
        self.line_of = {}
        for k, L in enumerate(self.lines):
            for a, b in itertools.combinations(L, 2):
                self.line_of[(a, b)] = k
                self.line_of[(b, a)] = k
        self.lines_at = [[] for _ in range(self.n)]
        for k, L in enumerate(self.lines):
            for p in L:
                self.lines_at[p].append(k)
        # point/line incidence
        self.inc = np.zeros((self.nlines, self.n), dtype=np.int64)
        for k, L in enumerate(self.lines):
            self.inc[k, L] = 1
        # collinearity graph adjacency (= perpendicularity for q odd)
        self.A = np.zeros((self.n, self.n), dtype=np.int64)
        for i in range(self.n):
            for j in self.perp[i]:
                if i != j:
                    self.A[i, j] = 1
        self.plane = self.perp                      # pole i -> plane perp(i)
        self.noniso_lines = None

    # ---------- line traces ----------
    def trace(self, T):
        """|S cap L| for every totally isotropic line."""
        v = np.zeros(self.n, dtype=np.int64)
        v[list(T)] = 1
        return self.inc @ v

    def is_movoid(self, T, m):
        t = self.trace(T)
        return bool(np.all(t == m))

    def perp_counts(self, T):
        v = np.zeros(self.n, dtype=np.int64)
        v[list(T)] = 1
        return self.A @ v + v        # |perp(p) cap T| including p itself

    def is_itight(self, T, i):
        """BKL 2007 Def (two-sided), specialised to r=2:
        |P^perp cap T| = i + q  if P in T,   = i  if P not in T.
        Also requires |T| = i(q+1) (follows from the definition; checked separately)."""
        T = set(T)
        q = self.q
        c = self.perp_counts(T)
        ok = True
        bad = []
        for p in range(self.n):
            want = i + q if p in T else i
            if c[p] != want:
                ok = False
                if len(bad) < 5:
                    bad.append((p, int(c[p]), want, p in T))
        size_ok = (len(T) == i * (q + 1))
        return ok, size_ok, bad

    def tight_index(self, T):
        """Return i if T is i-tight (two-sided def), else None."""
        T = set(T)
        size = len(T)
        if size % (self.q + 1):
            return None
        i = size // (self.q + 1)
        ok, _, _ = self.is_itight(T, i)
        return i if ok else None

    def spectrum(self, M):
        ev = np.linalg.eigvalsh(np.array(M, dtype=float))
        return ev


def partial_spread(w, k, seed):
    """greedily pick k pairwise disjoint totally isotropic lines (random order)."""
    rng = np.random.default_rng(seed)
    order = rng.permutation(w.nlines)
    used = set()
    chosen = []
    for kk in order:
        L = w.lines[kk]
        if used.isdisjoint(L):
            chosen.append(kk)
            used.update(L)
            if len(chosen) == k:
                return chosen
    return chosen
