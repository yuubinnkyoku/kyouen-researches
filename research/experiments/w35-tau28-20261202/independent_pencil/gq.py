"""W(3,q) = symplectic polar space GQ(q,q) built from coordinates.

Points : 1-dim subspaces of F_q^4 (canonical rep: first nonzero coord = 1),
         ordered exactly like w35-close-k1-tau-20261201/independent_tau/board.py
         (sorted canonical tuples), so point ids agree with board.txt for q=5.
Lines  : totally isotropic 2-spaces = {u,v} with B(u,v)=0, q+1 points each.
Form   : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod q).

Nothing outside this directory is written.  Independent of board.py's code
(only the point *ordering convention* is reused so ids line up).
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
        # incidence
        self.through = [[] for _ in range(n)]  # point -> line ids
        for li, L in enumerate(self.lines):
            for p in L:
                self.through[p].append(li)
        # collinearity matrix as sets of neighbours
        self.nbr = [set() for _ in range(n)]
        for L in self.lines:
            for p in L:
                self.nbr[p] |= set(L)
        for p in range(n):
            self.nbr[p].discard(p)
        self.lineset = {L: i for i, L in enumerate(self.lines)}

    # ---------- basic accessors ----------
    def line_id(self, a, b):
        """id of the line through two collinear points, else None."""
        if a == b or self.B(self.pts[a], self.pts[b]) != 0:
            return None
        return self.lineset[tuple(sorted((a, b) + tuple(
            self.idx[self.canon(tuple((x * self.pts[a][k] + self.pts[b][k]) % self.q
                                     for k in range(4)))] for x in range(1, self.q))))]

    def plane_pts(self, p):
        """perp(p) = p^perp as a set of point ids (a projective plane, q^2+q+1 pts)."""
        return {i for i in range(self.np) if self.B(self.pts[p], self.pts[i]) == 0}

    def proj_line(self, a, b):
        """The whole projective line <a,b> as a set of point ids (q+1 pts).
        Works for ANY two distinct points (not necessarily GQ-collinear)."""
        q = self.q
        out = {a, b}
        for x in range(1, q):
            w = tuple((x * self.pts[a][k] + self.pts[b][k]) % q for k in range(4))
            out.add(self.idx[self.canon(w)])
        assert len(out) == q + 1
        return out

    def is_proj_line(self, S):
        S = set(S)
        if len(S) != self.q + 1:
            return False
        it = iter(S)
        a = next(it)
        b = next(it)
        return self.proj_line(a, b) == S

    def hist(self, S):
        S = set(S)
        h = {}
        for L in self.lines:
            k = len(S.intersection(L))
            h[k] = h.get(k, 0) + 1
        return dict(sorted(h.items()))

    def blocks(self, S):
        S = set(S)
        return all(S.intersection(L) for L in self.lines)

    def uncovered(self, S):
        S = set(S)
        return [li for li, L in enumerate(self.lines) if not S.intersection(L)]

    def coords(self, ids):
        return [self.pts[i] for i in ids]

    def sanity(self):
        q = self.q
        return {
            "q": q,
            "points": self.np,
            "lines": self.nl,
            "points_per_line": sorted({len(L) for L in self.lines}),
            "lines_per_point": sorted({len(t) for t in self.through}),
            "expected_points": q ** 3 + q ** 2 + q + 1,
            "expected_lines": (q ** 2 + 1) * (q ** 2 + q + 1),
            "collinear_pairs": self.np * (q + 1) * q // 2,
            "total_pairs": self.np * (self.np - 1) // 2,
            "B_zero_iff_line": all(
                (self.line_id(a, b) is not None)
                == (self.B(self.pts[a], self.pts[b]) == 0 and a != b)
                for a in range(self.np) for b in range(a + 1, self.np)),
        }


def read_board_txt(path):
    with open(path, encoding="utf-8") as f:
        head = f.readline().split()
        np_, nl_ = int(head[0]), int(head[1])
        lines = [tuple(sorted(int(x) for x in f.readline().split())) for _ in range(nl_)]
    return np_, nl_, lines
