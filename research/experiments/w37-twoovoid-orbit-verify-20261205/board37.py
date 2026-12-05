"""Independent from-scratch model of W(3,7) for the verification lane.

No module of any other lane is imported; every object here is rebuilt from the
definition.  The *point labelling* is, however, deliberately the documented one
of the artifact under test, because otherwise the stored index lists would be
unreadable:

    points  = 1-dimensional subspaces of F_7^4, represented by the unique
              non-zero vector whose FIRST non-zero coordinate equals 1,
              sorted lexicographically as 4-tuples.
    lines   = 2-dimensional totally isotropic subspaces of the alternating form
              B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod 7).

That labelling is not a free choice: s02 re-derives it and then *tests* the
stored 100-index list against the 400 line constraints, which is a
vanishingly-unlikely event for a wrong labelling.

Run `python board37.py` for the parameter dump.
"""

Q = 7
NVEC = Q ** 4                      # 2400 non-zero vectors
NPOINTS = (Q + 1) * (Q * Q + 1)    # 400
NLINES = (Q + 1) * (Q * Q + 1)     # 400
K_LINE = Q + 1                     # 8 points on a line


def form(x, y):
    """The alternating form.  Indices are taken mod 7 by the caller/below."""
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def reduce_scalar(v):
    """The representative of the 1-space spanned by v: first non-zero entry 1."""
    for c in v:
        c %= Q
        if c:
            inv = pow(c, -1, Q)
            return tuple((t * inv) % Q for t in v)
    raise ValueError("zero vector has no 1-space")


def nonzero_vectors():
    out = []
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                for d in range(Q):
                    v = (a, b, c, d)
                    if any(v):
                        out.append(v)
    return out


def build_points():
    """The 400 one-dimensional subspaces, in the canonical sorted labelling."""
    # Deduplicate through the set of representatives -- a *different* code path
    # than "keep the vector that is already normalised".
    reps = {reduce_scalar(v) for v in nonzero_vectors()}
    assert len(reps) == NPOINTS, len(reps)
    return sorted(reps)


def build_lines(points):
    """The 400 totally isotropic 2-spaces, as sorted tuples of point indices."""
    idx = {p: i for i, p in enumerate(points)}
    spans = {}
    n = len(points)
    for i in range(n):
        x = points[i]
        for j in range(i + 1, n):
            y = points[j]
            if form(x, y) != 0:
                continue            # not a totally isotropic pair
            members = set()
            for a in range(Q):
                for b in range(Q):
                    if a or b:
                        v = tuple((a * x[k] + b * y[k]) % Q for k in range(4))
                        members.add(reps_lookup(v))
            key = frozenset(members)
            assert len(key) == K_LINE
            spans[key] = None
    lines = sorted(tuple(sorted(idx[v] for v in key)) for key in spans)
    return lines


def reps_lookup(v):
    return reduce_scalar(v)


class Board37:
    def __init__(self, verbose=False):
        self.points = build_points()
        self.lines = build_lines(self.points)
        self.point_index = {p: i for i, p in enumerate(self.points)}
        self.point_lines = [[] for _ in self.points]
        for li, L in enumerate(self.lines):
            for p in L:
                self.point_lines[p].append(li)
        self.line_masks = [sum(1 << p for p in L) for L in self.lines]
        self.point_masks = [1 << p for p in range(len(self.points))]
        if verbose:
            import json
            print(json.dumps(self.parameters(), indent=1))

    # ------------------------------------------------------------------ masks
    def mask(self, S):
        m = 0
        for p in S:
            m |= 1 << p
        return m

    def line_histogram(self, S):
        """|S cap L| for every isotropic line, by set intersection."""
        Sset = set(S)
        hist = {}
        for L in self.lines:
            c = len(Sset.intersection(L))
            hist[c] = hist.get(c, 0) + 1
        return hist

    def line_histogram_mask(self, mask):
        """Same thing by bit-mask popcount -- an independent second code path."""
        hist = {}
        for lm in self.line_masks:
            c = bin(lm & mask).count("1")
            hist[c] = hist.get(c, 0) + 1
        return hist

    def is_m_ovoid(self, S, m):
        """An m-ovoid: |S| = 50 m and every isotropic line meets S in exactly m.

        (Double counting: v*m = 400*m = |S|*(q+1) = |S|*8, so |S| = 50 m.)
        """
        S = set(S)
        expected = NPOINTS * m // K_LINE          # 400*m/8 = 50 m
        if len(S) != expected:
            return False, {"reason": "size", "size": len(S), "expected": expected}
        h = self.line_histogram(S)
        return h == {m: NLINES}, {"size": len(S), "histogram": h}

    # ------------------------------------------------------------- invariants
    def collinearity_graph(self):
        """Symmetric 0/1 adjacency of the point graph (adjacent = on a line)."""
        n = len(self.points)
        A = [[0] * n for _ in range(n)]
        for L in self.lines:
            for a in L:
                for b in L:
                    if a != b:
                        A[a][b] = 1
        return A

    def parameters(self):
        pts, lines = self.points, self.lines
        per_point = [len(self.point_lines[i]) for i in range(len(pts))]
        pair_line = {}
        multi = 0
        for L in lines:
            for a in range(len(L)):
                for b in range(a + 1, len(L)):
                    key = (L[a], L[b])
                    if key in pair_line:
                        multi += 1
                    pair_line[key] = L
        return {
            "q": Q,
            "nonzero_vectors": len(nonzero_vectors()),
            "points": len(pts),
            "expected_points": NPOINTS,
            "lines": len(lines),
            "expected_lines": NLINES,
            "points_per_line": sorted({len(L) for L in lines}),
            "lines_per_point": sorted(set(per_point)),
            "total_incidences": sum(len(L) for L in lines),
            "collinear_pairs": len(pair_line),
            "expected_collinear_pairs": NPOINTS * Q * (Q + 1) // 2,
            "pairs_on_two_lines": multi,
            "all_points_isotropic": all(form(p, p) == 0 for p in pts),
            "each_line_totally_isotropic": all(
                form(pts[a], pts[b]) == 0 for L in lines for a in L for b in L),
            "orthogonal_nonzero_vectors_per_point": sorted({
                len([1 for y in pts if form(pts[p], y) == 0]) for p in range(len(pts))}),
        }  # every point is orthogonal to itself + 7*7 = 49 others -> 50 including itself


if __name__ == "__main__":
    Board37(verbose=True)
