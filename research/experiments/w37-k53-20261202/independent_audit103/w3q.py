"""Fresh, independent W(3,q) model for audit 103 (written from scratch).

Points : 1-dim subspaces of F_q^4; canonical representative = first nonzero entry 1;
         points sorted lexicographically (this ordering is asserted to match the
         shared board file by an explicit line-set comparison in a5_board.py).
Lines  : totally isotropic 2-spaces (the lines of the GQ W(3,q)).
Form   : B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2  (mod q), alternating.
Polarity: L |-> L^perp on projective lines; fixed-point free exactly on
          non-isotropic lines (checked, not assumed).
"""
from __future__ import annotations

import itertools


def canon(v, q):
    for x in v:
        if int(x) % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * int(y)) % q for y in v)
    raise ValueError("zero vector")


class W3Q:
    def __init__(self, q):
        self.q = q

        def B(x, y):
            return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

        self.B = B
        pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        n = len(pts)
        self.n = n

        def span2(i, j):
            pi, pj = pts[i], pts[j]
            s = {i, j}
            for a in range(1, q):
                s.add(self.idx[canon(tuple((a * pi[k] + pj[k]) % q for k in range(4)), q)])
            return tuple(sorted(s))

        all_lines = set()
        for i in range(n):
            for j in range(i + 1, n):
                all_lines.add(span2(i, j))
        self.all_lines = sorted(all_lines)
        # totally isotropic  <=> every pair of its points is orthogonal
        iso, noniso = [], []
        for L in self.all_lines:
            ok = all(B(pts[a], pts[b]) == 0 for a, b in itertools.combinations(L, 2))
            (iso if ok else noniso).append(L)
        self.iso_lines = iso
        self.noniso_lines = noniso
        self.iso_set = set(iso)

        # incidence: lines (of the GQ) x points
        self.through = [[] for _ in range(n)]
        for li, L in enumerate(iso):
            for p in L:
                self.through[p].append(li)

        # perp point sets (planes of PG(3,q)); nbr = collinearity graph
        self.perp = [frozenset(j for j in range(n) if B(pts[i], pts[j]) == 0) for i in range(n)]
        self.nbr = [set(self.perp[i]) - {i} for i in range(n)]

    # ------------------------------------------------------------------ basics
    def sanity(self):
        q = self.q
        return dict(
            q=q, points=self.n, lines=len(self.iso_lines), all_pg_lines=len(self.all_lines),
            noniso_lines=len(self.noniso_lines),
            points_expected=q ** 3 + q ** 2 + q + 1,
            lines_expected=(q + 1) * (q ** 2 + 1),
            noniso_expected=q ** 2 * (q ** 2 + 1),
            all_pg_expected=(q ** 2 + 1) * (q ** 2 + q + 1),
            per_point=sorted({len(t) for t in self.through}),
            perp_sizes=sorted({len(s) for s in self.perp}),
            line_sizes=sorted({len(L) for L in self.iso_lines}),
        )

    def line_vec(self, S):
        S = set(S)
        return [len(S & set(L)) for L in self.iso_lines]

    def noniso_vec(self, S):
        S = set(S)
        return [len(S & set(L)) for L in self.noniso_lines]

    def hist(self, v):
        h = {}
        for c in v:
            h[c] = h.get(c, 0) + 1
        return dict(sorted(h.items()))

    def is_movoid(self, S, m):
        return all(c == m for c in self.line_vec(S))

    # ---------------------------------------------------------------- polarity
    def polar_line(self, L):
        acc = None
        for p in L:
            acc = self.perp[p] if acc is None else (acc & self.perp[p])
        return tuple(sorted(acc))

    # ---------------------------------------------------------------- spectra/ILP
    def adjacency(self, verts=None):
        import numpy as np
        verts = list(range(self.n)) if verts is None else list(verts)
        pos = {v: i for i, v in enumerate(verts)}
        A = np.zeros((len(verts), len(verts)))
        for i, u in enumerate(verts):
            for w in self.nbr[u]:
                j = pos.get(w)
                if j is not None:
                    A[i, j] = 1.0
        return A

    def incidence_matrix(self):
        import numpy as np
        from scipy import sparse
        rows, cols = [], []
        for li, L in enumerate(self.iso_lines):
            for p in L:
                rows.append(li)
                cols.append(p)
        data = np.ones(len(rows), dtype=float)
        return sparse.csr_matrix((data, (rows, cols)), shape=(len(self.iso_lines), self.n))

    def find_movoid(self, m, forbid=(), time_limit=120.0, seed=0):
        """Exact feasibility ILP: 1^T x on every line = m, x binary, x=0 on `forbid`."""
        import numpy as np
        from scipy.optimize import milp, LinearConstraint, Bounds
        A = self.incidence_matrix()
        con = [LinearConstraint(A, np.full(A.shape[0], float(m)), np.full(A.shape[0], float(m)))]
        lb = np.zeros(self.n)
        ub = np.ones(self.n)
        for p in forbid:
            ub[p] = 0.0
        res = milp(
            c=np.zeros(self.n),
            constraints=con,
            integrality=np.ones(self.n),
            bounds=Bounds(lb, ub),
            options=dict(time_limit=time_limit, mip_rel_gap=0.0, presolve=True, disp=False),
        )
        if res.x is None:
            return None, res
        S = [i for i in range(self.n) if res.x[i] > 0.5]
        return S, res
