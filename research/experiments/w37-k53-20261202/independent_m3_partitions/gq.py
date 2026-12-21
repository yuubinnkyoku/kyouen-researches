"""W(3,q) = symplectic polar space GQ(q,q), self-contained coordinate model.

Points : 1-dim subspaces of F_q^4, canonical rep = first nonzero coord 1.
Lines  : totally isotropic 2-spaces (q+1 points, q+1 lines per point).
Form   : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod q).
"""
from __future__ import annotations

import itertools


class Board:
    def __init__(self, q):
        self.q = q

        def canon(v):
            for x in v:
                if x % q:
                    inv = pow(x, -1, q)
                    return tuple((inv * y) % q for y in v)
            raise ValueError("zero vector")

        def B(x, y):
            return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

        self.canon = canon
        self.B = B
        pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4) if any(v)})
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        n = len(pts)
        lines = set()
        for i in range(n):
            pi = pts[i]
            for j in range(i + 1, n):
                if B(pi, pts[j]) != 0:
                    continue
                span = [i, j]
                for a in range(1, q):
                    w = tuple((a * pi[k] + pts[j][k]) % q for k in range(4))
                    span.append(self.idx[canon(w)])
                s = tuple(sorted(set(span)))
                assert len(s) == q + 1
                lines.add(s)
        self.lines = sorted(lines)
        self.np = n
        self.nl = len(lines)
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
        }

    def hist(self, S):
        S = set(S)
        return {k: sum(1 for L in self.lines if len(S & set(L)) == k)
                for k in sorted({len(S & set(L)) for L in self.lines})}

    def verify_movoid(self, S, m):
        """Return (ok, histogram, bad lines)."""
        S = set(S)
        h = self.hist(S)
        bad = [li for li, L in enumerate(self.lines) if len(S & set(L)) != m]
        return (len(bad) == 0, h, bad)
