"""Self-contained W(3,q) model: points, totally isotropic lines, symplectic form.

Points : 1-dim subspaces of F_q^4, canonical rep = first nonzero coordinate 1,
         points sorted lexicographically (matches the shared w37_board.txt).
Lines  : totally isotropic 2-spaces (q+1 points, q+1 lines per point).
Form   : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod q).

Also the polarity: perp(x) = {y : B(x,y)=0} is a plane (q^2+q+1 points), and
perp(L) for a line L is either L itself (L isotropic) or a skew line (L not
isotropic).  The line polarity is exposed as `polar_line`.
"""
from __future__ import annotations

import itertools


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


class Board:
    def __init__(self, q):
        self.q = q

        def B(x, y):
            return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

        self.B = B
        pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        n = len(pts)
        lines = set()
        for i in range(n):
            pi = pts[i]
            for j in range(i + 1, n):
                if B(pi, pts[j]) != 0:
                    continue
                span = {i, j}
                for a in range(1, q):
                    span.add(self.idx[canon(tuple((a * pi[k] + pts[j][k]) % q for k in range(4)), q)])
                if len(span) == q + 1:
                    lines.add(tuple(sorted(span)))
        self.lines = sorted(lines)
        self.np = n
        self.nl = len(self.lines)
        self.through = [[] for _ in range(n)]
        for li, L in enumerate(self.lines):
            for p in L:
                self.through[p].append(li)
        self.nbr = [set() for _ in range(n)]
        for L in self.lines:
            for p in L:
                self.nbr[p] |= set(L)
        for p in range(n):
            self.nbr[p].discard(p)
        self.lineset = {L: i for i, L in enumerate(self.lines)}
        # ---- all projective lines of PG(3,q), classified isotropic / not ----
        all_lines = set()
        for i in range(n):
            pi = pts[i]
            for j in range(i + 1, n):
                span = {i, j}
                for a in range(1, q):
                    span.add(self.idx[canon(tuple((a * pi[k] + pts[j][k]) % q for k in range(4)), q)])
                if len(span) == q + 1:
                    all_lines.add(tuple(sorted(span)))
        self.all_lines = sorted(all_lines)
        self.iso_lines = [L for L in self.all_lines if L in self.lineset]
        self.noniso_lines = [L for L in self.all_lines if L not in self.lineset]
        # perp(x) as a bitmask-ish frozenset of point indices
        self.perp = [frozenset(j for j in range(n) if B(pts[i], pts[j]) == 0) for i in range(n)]

    # ---------------------------------------------------------------- sanity
    def sanity(self):
        q = self.q
        return {
            "q": q,
            "points": self.np,
            "lines": self.nl,
            "expected_points": q ** 3 + q ** 2 + q + 1,
            "expected_lines": (q + 1) * (q ** 2 + 1),
            "points_per_line": sorted({len(L) for L in self.lines}),
            "lines_per_point": sorted({len(t) for t in self.through}),
            "perp_size": sorted({len(p) for p in self.perp}),
        }

    # ---------------------------------------------------------------- counts
    def line_counts(self, S):
        S = set(S)
        return [len(S & set(L)) for L in self.lines]

    def hist(self, S):
        h = {}
        for c in self.line_counts(S):
            h[c] = h.get(c, 0) + 1
        return dict(sorted(h.items()))

    def is_movoid(self, S, m):
        return all(c == m for c in self.line_counts(S))

    # ---------------------------------------------------------------- polarity
    def polar_line(self, L):
        """Polar line of the line L (tuple of point indices).

        L isotropic  -> polar_line(L) == tuple(sorted(L))
        L not isotropic -> a line skew to L.
        """
        inter = None
        for p in L:
            inter = self.perp[p] if inter is None else (inter & self.perp[p])
        # intersection of the q+1 perp-planes = the polar 2-space L^perp, i.e. a line
        return tuple(sorted(inter))

    def is_isotropic_line(self, L):
        return self.polar_line(L) == tuple(sorted(L))

    # ---------------------------------------------------------------- spectra
    def adjacency(self, verts=None):
        import numpy as np
        verts = list(range(self.np)) if verts is None else list(verts)
        pos = {v: i for i, v in enumerate(verts)}
        A = np.zeros((len(verts), len(verts)), dtype=float)
        for i, u in enumerate(verts):
            for w in self.nbr[u]:
                if w in pos:
                    A[i, pos[w]] = 1.0
        return A


def selfcheck(q):
    b = Board(q)
    s = b.sanity()
    ok = (s["points"] == s["expected_points"] and s["lines"] == s["expected_lines"]
          and s["points_per_line"] == [q + 1] and s["lines_per_point"] == [q + 1]
          and s["perp_size"] == [q ** 2 + q + 1])
    return ok, s


if __name__ == "__main__":
    for q in (2, 3, 5):
        ok, s = selfcheck(q)
        print(q, "OK" if ok else "FAIL", s)
