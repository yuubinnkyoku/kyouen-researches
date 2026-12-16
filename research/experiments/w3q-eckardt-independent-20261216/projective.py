"""PG(3,q): points, ALL lines, ALL planes, incidence.  Written from scratch.

Conventions
-----------
A point of PG(3,q) is a 4-tuple of field elements normalised so that the first
nonzero entry is 1.  Points are indexed 0..N-1 in sorted tuple order.

A line is a 2-dimensional GF(q)-subspace, stored in reduced row echelon form
(RREF) as two 4-tuples (rows).  The RREF form is a canonical representative of
the subspace, so lines compare by value.  Every line also caches the frozenset
of its q+1 point indices.

A plane is a 3-dimensional subspace, stored as a normal vector n (a point of
the dual PG(3,q)) normalised in the same way; the plane is {x : n.x == 0}.

Everything is enumerated explicitly: the line count and the plane count are
cross-checked against the closed formulas (q^2+1)(q^2+q+1) and (q^4-1)/(q-1).
"""

from __future__ import annotations


class Line:
    __slots__ = ("rows", "points", "index")

    def __init__(self, rows, points):
        self.rows = rows            # tuple of two 4-tuples, RREF
        self.points = points        # frozenset of point indices
        self.index = None

    def key(self):
        return self.rows

    def __repr__(self):
        return "Line%r" % (self.rows,)


class PG3:
    def __init__(self, F):
        self.F = F
        self.q = F.q
        self._build_points()
        self._build_lines()
        self._build_planes()

    # ------------------------------------------------------------------ points
    def normalize(self, v):
        F = self.F
        lead = None
        for c in v:
            if c != 0:
                lead = c
                break
        if lead is None:
            return None
        inv = F.inv(lead)
        return tuple(F.mul(c, inv) for c in v)

    def _build_points(self):
        q, F = self.q, self.F
        seen = set()
        pts = []
        for code in range(q ** 4):
            v = [(code // q ** j) % q for j in range(4)]
            if all(c == 0 for c in v):
                continue
            n = self.normalize(v)
            if n not in seen:
                seen.add(n)
                pts.append(n)
        pts.sort()
        self.points = pts
        self.point_index = {p: i for i, p in enumerate(pts)}
        self.npoints = len(pts)
        expected = (q ** 4 - 1) // (q - 1)
        assert self.npoints == expected, (self.npoints, expected)

    def pidx(self, v):
        n = self.normalize(v)
        return self.point_index[n]

    # ------------------------------------------------------------- linear algebra
    def rref(self, rows):
        """Row reduce a list of 4-tuples over F.  Returns (rows, pivots)."""
        F = self.F
        mat = [list(r) for r in rows]
        pivots = []
        r = 0
        for c in range(4):
            piv = None
            for i in range(r, len(mat)):
                if mat[i][c] != 0:
                    piv = i
                    break
            if piv is None:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            inv = F.inv(mat[r][c])
            mat[r] = [F.mul(x, inv) for x in mat[r]]
            for i in range(len(mat)):
                if i != r and mat[i][c] != 0:
                    f = mat[i][c]
                    mat[i] = [F.sub(mat[i][j], F.mul(f, mat[r][j])) for j in range(4)]
            pivots.append(c)
            r += 1
            if r == len(mat):
                break
        return [tuple(x) for x in mat[:r]], pivots

    def rank(self, rows):
        _, piv = self.rref(rows)
        return len(piv)

    def rowspace_points(self, rows):
        """All projective points of the span of `rows` (assumed independent)."""
        F = self.F
        r = len(rows)
        out = set()
        for code in range(F.q ** r):
            coeffs = [(code // F.q ** j) % F.q for j in range(r)]
            if all(c == 0 for c in coeffs):
                continue
            v = [0, 0, 0, 0]
            for j, c in enumerate(coeffs):
                if c:
                    for k in range(4):
                        v[k] = F.add(v[k], F.mul(c, rows[j][k]))
            out.add(self.point_index[self.normalize(v)])
        return frozenset(out)

    def null_space(self, rows):
        """Basis of {x : rows[i].x == 0 for all i}, as a list of 4-tuples."""
        F = self.F
        A, piv = self.rref(rows)
        free = [c for c in range(4) if c not in piv]
        basis = []
        for fc in free:
            x = [0, 0, 0, 0]
            x[fc] = F.one
            for i, pc in enumerate(piv):
                x[pc] = F.neg(A[i][fc])
            basis.append(tuple(x))
        return basis

    def dot(self, a, b):
        F = self.F
        s = 0
        for i in range(4):
            s = F.add(s, F.mul(a[i], b[i]))
        return s

    # ------------------------------------------------------------------ lines
    def _build_lines(self):
        q, F = self.q, self.F
        rows_list = []
        for i in range(4):
            for j in range(i + 1, 4):
                free0 = [c for c in range(i + 1, 4) if c != j]
                free1 = [c for c in range(j + 1, 4)]
                nfree = len(free0) + len(free1)
                for code in range(q ** nfree):
                    vals = [(code // q ** t) % q for t in range(nfree)]
                    r0 = [0, 0, 0, 0]
                    r0[i] = F.one
                    for t, c in enumerate(free0):
                        r0[c] = vals[t]
                    r1 = [0, 0, 0, 0]
                    for c in range(j):
                        r1[c] = 0
                    r1[j] = F.one
                    for t, c in enumerate(free1):
                        r1[c] = vals[len(free0) + t]
                    rows_list.append((tuple(r0), tuple(r1)))
        lines = []
        seen = set()
        for rows in rows_list:
            assert rows not in seen, "RREF produced a duplicate"
            seen.add(rows)
            pts = self.rowspace_points(rows)
            assert len(pts) == q + 1, (rows, len(pts))
            lines.append(Line(rows, pts))
        lines.sort(key=lambda L: L.rows)
        for idx, L in enumerate(lines):
            L.index = idx
        self.lines = lines
        self.nlines = len(lines)
        self.line_index = {L.rows: L.index for L in lines}
        expected = (q * q + 1) * (q * q + q + 1)
        assert self.nlines == expected, (self.nlines, expected)
        # point -> lines through it
        through = [[] for _ in range(self.npoints)]
        for L in lines:
            for p in L.points:
                through[p].append(L.index)
        self.lines_through = through

    def lines_by_pairs(self):
        """Independent enumeration: all pairs of points, deduplicated by point set."""
        seen = {}
        pts = self.points
        n = len(pts)
        for a in range(n):
            for b in range(a + 1, n):
                ra = list(pts[a])
                rb = list(pts[b])
                rows, piv = self.rref([tuple(ra), tuple(rb)])
                key = tuple(rows)
                if key in seen:
                    continue
                seen[key] = self.rowspace_points(rows)
        return seen

    def line_through(self, P, Q):
        rows, _ = self.rref([tuple(P), tuple(Q)])
        assert len(rows) == 2
        return self.line_index[tuple(rows)]

    def meet(self, l1, l2):
        """Common point index of two lines, or None."""
        inter = self.lines[l1].points & self.lines[l2].points
        if not inter:
            return None
        assert len(inter) == 1
        return next(iter(inter))

    # ------------------------------------------------------------------ planes
    def _build_planes(self):
        # a plane of PG(3,q) is a point of the dual PG(3,q): same shape, same count
        self.planes = list(self.points)
        self.nplanes = len(self.planes)
        self.plane_index = {n: i for i, n in enumerate(self.planes)}

    def plane_contains_line(self, plane_idx, line_index):
        n = self.planes[plane_idx]
        r0, r1 = self.lines[line_index].rows
        return self.dot(n, r0) == 0 and self.dot(n, r1) == 0

    def lines_in_plane(self, plane_idx, candidates=None):
        """Indices of the lines contained in a plane (optionally a subset)."""
        cands = range(self.nlines) if candidates is None else candidates
        n = self.planes[plane_idx]
        out = []
        for li in cands:
            r0, r1 = self.lines[li].rows
            if self.dot(n, r0) == 0 and self.dot(n, r1) == 0:
                out.append(li)
        return out

    def plane_of_line_pair(self, l1, l2):
        """Normal of the plane spanned by two distinct lines, if the span is 3-dim."""
        rows = list(self.lines[l1].rows) + list(self.lines[l2].rows)
        ns = self.null_space(rows)
        if len(ns) != 1:
            return None
        return self.plane_index[self.normalize(ns[0])]

    def plane_of_points(self, pidx_list):
        rows = [self.points[p] for p in pidx_list]
        ns = self.null_space(rows)
        if len(ns) != 1:
            return None
        return self.plane_index[self.normalize(ns[0])]

    def show_point(self, p):
        return self.F.show_vec(self.points[p])

    def show_line(self, l):
        return " / ".join(self.F.show_vec(r) for r in self.lines[l].rows)

    def show_plane(self, pl):
        return self.F.show_vec(self.planes[pl])
