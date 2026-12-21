"""Fresh, independent W(3,q) model for audit104 (written from scratch).

Points  : canonical 1-space reps (first nonzero coord = 1), sorted tuples  -> index = position.
Form    : B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2   (alternating, non-degenerate).
GQ lines: 2-spaces that are totally isotropic  (equivalently a line all of whose point pairs are perp).
Noniso  : the other PG(3,q) lines.
"""
from __future__ import annotations
import itertools
from math import comb


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero")


class Board:
    def __init__(self, q):
        self.q = q
        pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        n = len(pts)

        def B(x, y):
            return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

        self.B = B
        self.perp = [frozenset(j for j in range(n) if B(pts[i], pts[j]) == 0) for i in range(n)]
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
        iso, non = [], []
        for L in self.all_lines:
            (iso if set(L) <= self.perp[L[0]] else non).append(L)
        self.iso_lines = iso
        self.noniso_lines = non
        self.np = n
        self.nl_iso = len(iso)
        self.nl_non = len(non)
        # bitmasks
        self.iso_mask = [sum(1 << p for p in L) for L in iso]
        self.non_mask = [sum(1 << p for p in L) for L in non]
        # incidence (iso lines per point)
        self.inc = [[] for _ in range(n)]
        for li, L in enumerate(iso):
            for p in L:
                self.inc[p].append(li)
        # unique iso line through a pair (or -1)
        self.iso_line_of = [[-1] * n for _ in range(n)]
        for li, L in enumerate(iso):
            for a in L:
                for b in L:
                    self.iso_line_of[a][b] = li
        self.adj = [set(L) - {p} for p in range(n) for L in [()]]  # placeholder
        adj = [set() for _ in range(n)]
        for L in iso:
            for p in L:
                adj[p] |= set(L)
        for p in range(n):
            adj[p].discard(p)
        self.adj = adj

    # ---------------------------------------------------------------- checks
    def sanity(self):
        q, n = self.q, self.np
        exp_pts = q ** 3 + q ** 2 + q + 1
        exp_iso = (q + 1) * (q ** 2 + 1)
        exp_non = q * q * (q ** 2 + 1)
        exp_all = (q ** 2 + 1) * (q ** 2 + q + 1)
        return {
            "q": q, "points": n, "points_ok": n == exp_pts,
            "iso": self.nl_iso, "iso_ok": self.nl_iso == exp_iso,
            "noniso": self.nl_non, "noniso_ok": self.nl_non == exp_non,
            "all_lines": len(self.all_lines), "all_ok": len(self.all_lines) == exp_all,
            "per_point_iso": sorted({len(t) for t in self.inc}),
            "perp_size": sorted({len(s) for s in self.perp}),
        }

    def counts(self, S, which="iso"):
        masks = self.iso_mask if which == "iso" else self.non_mask
        m = 0
        for p in S:
            m |= 1 << p
        out = []
        for lm in masks:
            out.append(bin(lm & m).count("1"))
        return out

    def nj(self, S):
        h = {}
        for c in self.counts(S, "noniso"):
            h[c] = h.get(c, 0) + 1
        return dict(sorted(h.items()))

    def moments(self, S, kmax=5):
        h = self.nj(S)
        return {k: sum(comb(j, k) * c for j, c in h.items()) for k in range(1, kmax + 1)}

    def is_movoid(self, S, m):
        return all(c == m for c in self.counts(S, "iso"))


def load_raw_board(path):
    """Load a raw board: first line 'npoints nlines', then one line per line with q+1 point ids."""
    with open(path, "r", encoding="utf-8") as f:
        toks = f.read().split()
    np_, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    per = len(vals) // nl
    lines = [tuple(sorted(vals[i * per:(i + 1) * per])) for i in range(nl)]
    return np_, lines
