"""W(3,q) from scratch: projective points, totally isotropic lines, polar form.

Written independently for the local-search attack on Q9.1 (3-ovoid in W(3,7)).
Nothing is imported from other experiment directories.

Conventions
-----------
* points of W(3,q) = all points of PG(3,q), i.e. 1-dimensional subspaces of F_q^4,
  represented by the canonical tuple whose first nonzero entry is 1
  (q must be prime so that 1/c = c^(-1) exists via pow()).
* polar form <x,y> = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod q).
* a line is *totally isotropic* when it is the span of two orthogonal
  independent points, equivalently <p,p> = 0 for every p on it.
* Vectors are indexed 0..3 in the order (x0,x1,x2,x3) matching the form.

Everything is deterministic: points are sorted lexicographically, lines are
sorted by their sorted point tuples.
"""

from __future__ import annotations

import numpy as np


def _canon(q: int, v) -> tuple:
    """Canonical representative of the projective point spanned by v."""
    r = (v[0] % q, v[1] % q, v[2] % q, v[3] % q)
    for c in r:
        if c:
            inv = pow(c, -1, q)
            return ((r[0] * inv) % q, (r[1] * inv) % q,
                    (r[2] * inv) % q, (r[3] * inv) % q)
    raise ValueError("zero vector")


def polar(q: int, x, y) -> int:
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


class W:
    """The symplectic polar space W(3,q) as an incidence structure."""

    def __init__(self, q: int):
        self.q = q
        self._build_points()
        self._build_form()
        self._build_lines()
        self._build_structures()

    # -- points ---------------------------------------------------------
    def _build_points(self):
        q = self.q
        seen = set()
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    for d in range(q):
                        if a or b or c or d:
                            seen.add(_canon(q, (a, b, c, d)))
        self.points = sorted(seen)
        self.pidx = {p: i for i, p in enumerate(self.points)}
        self.n = len(self.points)

    # -- polar form -----------------------------------------------------
    def _build_form(self):
        q = self.q
        X = np.array(self.points, dtype=np.int64)
        self.X = X
        F = (
            np.outer(X[:, 0], X[:, 1])
            - np.outer(X[:, 1], X[:, 0])
            + np.outer(X[:, 2], X[:, 3])
            - np.outer(X[:, 3], X[:, 2])
        ) % q
        self.form_mat = F
        # collinear (on a common totally isotropic line) iff <x,y> = 0, x != y
        self.col = (F == 0)
        np.fill_diagonal(self.col, False)

    # -- isotropic lines ------------------------------------------------
    def _span(self, p, r):
        """Point set of the projective line spanned by p and r."""
        q = self.q
        out = {p, r}
        for t in range(q):
            out.add(_canon(q, tuple((p[i] + t * r[i]) % q for i in range(4))))
        return frozenset(out)

    def _build_lines(self):
        q = self.q
        n = self.n
        seen = {}
        for i in range(n):
            p = self.points[i]
            for j in range(i + 1, n):
                if not self.col[i, j]:
                    continue
                key = self._span(p, self.points[j])
                if key not in seen:
                    seen[key] = len(seen)
        self.line_sets = list(seen.keys())
        self.nlines = len(seen)

    def _build_structures(self):
        order = sorted(range(self.nlines), key=lambda k: tuple(sorted(self.line_sets[k])))
        self.line_sets = [self.line_sets[k] for k in order]
        self.line_points = np.array(
            [[self.pidx[p] for p in sorted(s)] for s in self.line_sets], dtype=np.int64
        )
        self.nl_per_point = np.zeros(self.n, dtype=np.int64)
        rows = [[] for _ in range(self.n)]
        for li in range(self.nlines):
            for p in self.line_points[li]:
                rows[int(p)].append(li)
                self.nl_per_point[int(p)] += 1
        self.pt_lines = np.array([sorted(r) for r in rows], dtype=np.int64)

    # -- misc -----------------------------------------------------------
    def loads(self, S) -> np.ndarray:
        """Line loads |S cap L| for a 0/1 vector S over points."""
        return S[self.line_points].sum(axis=1)

    def defect(self, S) -> int:
        m = self._target
        k = self.loads(S)
        return int(((k - m) ** 2).sum())

    def add_target(self, m: int):
        self._target = m
        self.target_size = m * (self.q * self.q + 1)
        return self


def pg_line_census(q: int, points, canonical=True):
    """Enumerate *all* lines of PG(3,q) and count them per point.

    Used only for the sanity claim "57 lines through a point, 8 of them
    isotropic".  Independent of the isotropic construction above.
    """
    n = len(points)
    seen = set()
    per_point = [0] * n
    pidx = {p: i for i, p in enumerate(points)}
    for i in range(n):
        p = points[i]
        for j in range(i + 1, n):
            r = points[j]
            span = set()
            for t in range(q):
                span.add(_canon(q, tuple((p[a] + t * r[a]) % q for a in range(4))))
            span.add(r)
            key = frozenset(span)
            if key not in seen:
                seen.add(key)
                for s in key:
                    per_point[pidx[s]] += 1
    return len(seen), per_point


def sanity(q: int, verbose: bool = True) -> dict:
    """Hard sanity checks on the W(3,q) construction.  Raises on failure."""
    Wq = W(q)
    n = Wq.n
    q2 = q * q
    checks = {}

    checks["points"] = n
    assert n == (q + 1) * (q2 + 1), (n, (q + 1) * (q2 + 1))
    checks["lines"] = Wq.nlines
    assert Wq.nlines == (q + 1) * (q2 + 1), Wq.nlines

    # 8 points per line / 8 isotropic lines per point / incidence count
    per_line = Wq.line_points.shape[1]
    checks["points_per_line"] = int(per_line)
    assert per_line == q + 1
    assert (Wq.nl_per_point == q + 1).all(), Wq.nl_per_point.min()
    checks["isotropic_lines_per_point"] = int(Wq.nl_per_point.min())
    checks["incidences"] = int(Wq.line_points.size)
    assert Wq.line_points.size == (q + 1) * (q2 + 1) * (q + 1)

    # every pair of points on a common isotropic line is orthogonal, and
    # conversely any orthogonal pair is on such a line
    pidx = Wq.pidx
    bad = 0
    for li in range(Wq.nlines):
        pts = [Wq.points[i] for i in Wq.line_points[li]]
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                if polar(q, pts[a], pts[b]) != 0:
                    bad += 1
                if not Wq.col[pidx[pts[a]], pidx[pts[b]]]:
                    bad += 1
    assert bad == 0
    checks["lines_all_totally_isotropic"] = True

    # two points share at most one line; every collinear pair shares one
    pair_count = np.zeros((n, n), dtype=np.int64)
    for li in range(Wq.nlines):
        pts = Wq.line_points[li]
        pair_count[np.ix_(pts, pts)] += 1
    diag = np.diag(pair_count).copy()
    pair_count[np.diag_indices(n)] = 0
    assert (pair_count[Wq.col] == 1).all()
    assert (pair_count[~Wq.col] == 0).all()
    checks["collinear_pairs"] = int(Wq.col.sum() // 2)
    checks["pair_uniqueness"] = True
    checks["line_through_point"] = int(diag.min())

    # lines are maximal totally isotropic: L^perp = L (as a point set)
    maximal = True
    for li in range(min(Wq.nlines, 40)):
        pts = Wq.line_points[li]
        common = np.ones(n, dtype=bool)
        for p in pts:
            common &= Wq.col[p]
        common[pts] = False
        if common.any():
            maximal = False
    assert maximal
    checks["lines_maximal_is_isotropic"] = True

    # radical lemma: the q+1 isotropic lines through x partition x^perp \ {x}
    x = 0
    nb = np.zeros(n, dtype=bool)
    nb[Wq.col[x]] = True
    covered = np.zeros(n, dtype=np.int64)
    for L in Wq.pt_lines[x]:
        for z in Wq.line_points[L]:
            covered[z] += 1
    covered[x] = 0
    assert covered.sum() == q * (q + 1)
    assert ((covered == 1) == nb).all()
    checks["radical_lemma"] = True
    checks["tangent_plane_size"] = int(nb.sum()) + 1
    assert checks["tangent_plane_size"] == q2 + q + 1

    if verbose:
        print(f"sanity q={q}: points={n} lines={Wq.nlines} "
              f"per_line={per_line} per_point={q + 1} incidences={Wq.line_points.size}")
    return checks


def pg_census_check(q: int, verbose: bool = True) -> dict:
    Wq = W(q)
    nlines, per_point = pg_line_census(q, Wq.points)
    q2 = q * q
    expected = ((q ** 4 - 1) * (q ** 3 - 1)) // ((q2 - 1) * (q - 1))
    assert nlines == expected, (nlines, expected)
    assert len(set(per_point)) == 1, sorted(set(per_point))
    if verbose:
        print(f"PG({q}) lines: {nlines} == [4 choose 2]_q ; per point {per_point[0]}")
    iso = np.zeros(nlines, dtype=bool)
    return {
        "q": q,
        "pg_lines": nlines,
        "pg_lines_expected_gaussian": int(expected),
        "lines_per_point": int(per_point[0]),
        "isotropic_lines": Wq.nlines,
    }


if __name__ == "__main__":
    for q in (3, 5, 7):
        sanity(q)
    print(pg_census_check(7))
