"""W(3,4) over GF(4) = GF(2)[a]/(a^2+a+1), elements 0,1,2=a,3=a+1.

Only what verify_constrained.run_q4 needs: same attribute surface as gq.Board
(pts, idx, B, lines, through, np, nl, lineset, plane_pts, blocks, hist,
line_id, canon).  Addition is XOR; multiplication from the table below.
"""
from __future__ import annotations

import itertools

ADD = [[i ^ j for j in range(4)] for i in range(4)]
# multiplication table
MUL = [[0] * 4 for _ in range(4)]
_rows = {0: [0, 0, 0, 0], 1: [0, 1, 2, 3], 2: [0, 2, 3, 1], 3: [0, 3, 1, 2]}
for i in range(4):
    for j in range(4):
        MUL[i][j] = _rows[i][j]
INV = [None, 1, 3, 2]          # 2*3 = 1


class BoardGF4:
    q = 4

    def __init__(self):
        q = 4
        self.q = q

        def canon(v):
            for x in v:
                if x:
                    c = INV[x]
                    return tuple(MUL[c][y] for y in v)
            raise ValueError("zero vector")

        def B(x, y):
            s = 0
            s ^= MUL[x[0]][y[1]]
            s ^= MUL[x[1]][y[0]]
            s ^= MUL[x[2]][y[3]]
            s ^= MUL[x[3]][y[2]]
            return s

        self.canon = canon
        self.B = B
        pts = sorted({canon(v) for v in itertools.product(range(4), repeat=4)
                      if any(v)})
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        n = len(pts)
        assert n == 85, n
        lines = set()
        for i in range(n):
            pi = pts[i]
            for j in range(i + 1, n):
                if B(pi, pts[j]) != 0:
                    continue
                span = [i, j]
                for a in range(1, 4):
                    w = tuple(ADD[MUL[a][pi[k]]][pts[j][k]] for k in range(4))
                    span.append(self.idx[canon(w)])
                s = tuple(sorted(set(span)))
                assert len(s) == q + 1, s
                lines.add(s)
        self.lines = sorted(lines)
        self.np = n
        self.nl = len(lines)
        self.through = [[] for _ in range(n)]
        for li, L in enumerate(self.lines):
            for p in L:
                self.through[p].append(li)
        self.lineset = {L: i for i, L in enumerate(self.lines)}
        assert self.nl == (q + 1) * (q ** 2 + 1), self.nl

    def line_id(self, a, b):
        if a == b or self.B(self.pts[a], self.pts[b]) != 0:
            return None
        span = [a, b]
        for x in range(1, self.q):
            w = tuple(ADD[MUL[x][self.pts[a][k]]][self.pts[b][k]]
                      for k in range(4))
            span.append(self.idx[self.canon(w)])
        return self.lineset[tuple(sorted(set(span)))]

    def plane_pts(self, p):
        return {i for i in range(self.np) if self.B(self.pts[p], self.pts[i]) == 0}

    def blocks(self, S):
        S = set(S)
        return all(S & set(L) for L in self.lines)

    def hist(self, S):
        S = set(S)
        h = {}
        for L in self.lines:
            k = len(S & set(L))
            h[k] = h.get(k, 0) + 1
        return dict(sorted(h.items()))

    def uncovered(self, S):
        S = set(S)
        return [li for li, L in enumerate(self.lines) if not S & set(L)]
