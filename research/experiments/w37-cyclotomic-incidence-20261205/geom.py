"""W(3,7) geometry: 400 points, 400 totally isotropic lines, point-line incidence.

Conventions used across this repo: points of PG(3,7) are normalised 4-vectors over
GF(7); the symplectic form is B(x,y) = x0*y2 - x2*y0 + x1*y3 - x3*y1.  A line is
totally isotropic iff it is spanned by two perpendicular points.
"""

Q = 7


def vadd(a, b):
    return [(a[i] + b[i]) % Q for i in range(4)]


def vscale(c, a):
    return [(c * a[i]) % Q for i in range(4)]


def form_std(a, b):
    """This repo's usual form: pairs the coordinate blocks (0,2) and (1,3)."""
    return (a[0] * b[2] - a[2] * b[0] + a[1] * b[3] - a[3] * b[1]) % Q


def form_fmx(a, b):
    """The form used by the K1692 coordinates: pairs (0,1) and (2,3)."""
    return (a[0] * b[1] - a[1] * b[0] + a[2] * b[3] - a[3] * b[2]) % Q


ACTIVE_FORM = form_std


def set_form(f):
    global ACTIVE_FORM
    ACTIVE_FORM = f


def B(a, b):
    return ACTIVE_FORM(a, b)


def canon(v):
    """Normalise a nonzero 4-vector: first nonzero entry becomes 1."""
    w = [x % Q for x in v]
    for x in w:
        if x % Q:
            inv = pow(x, Q - 2, Q)
            return tuple((inv * y) % Q for y in w)
    raise ValueError("zero vector")


def all_points():
    pts = set()
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                for d in range(Q):
                    if (a, b, c, d) != (0, 0, 0, 0):
                        pts.add(canon((a, b, c, d)))
    pts = sorted(pts)
    assert len(pts) == (Q ** 4 - 1) // (Q - 1)
    return pts


def all_isotropic_lines(points):
    """All totally isotropic lines of PG(3,7) w.r.t. B: the 400 lines of W(3,7)."""
    idx = {p: i for i, p in enumerate(points)}
    lines = {}
    for i, p in enumerate(points):
        for j, q in enumerate(points):
            if j <= i or B(p, q) != 0:
                continue
            members = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    members.add(canon(vadd(vscale(a, p), vscale(b, q))))
            lines[frozenset(members)] = sorted(idx[m] for m in members)
    return lines


def check(points, lines):
    """Assert the defining numeric invariants of W(3,7)."""
    out = {}
    out["num_points"] = len(points)
    out["num_lines"] = len(lines)
    assert len(points) == (Q ** 4 - 1) // (Q - 1), len(points)
    assert len(lines) == (Q + 1) * (Q * Q + 1), len(lines)
    per_point = [0] * len(points)
    for members in lines.values():
        assert len(members) == Q + 1
        for m in members:
            per_point[m] += 1
    assert set(per_point) == {Q + 1}, set(per_point)
    # every perpendicular pair of distinct points lies on exactly one isotropic line
    for i, p in enumerate(points):
        for j, q in enumerate(points):
            if j > i and B(p, q) == 0:
                cands = [L for L in lines.values() if i in L and j in L]
                assert len(cands) == 1, (i, j, len(cands))
    out["per_point"] = Q + 1
    out["per_line"] = Q + 1
    out["perp_pair_on_unique_line"] = True
    return out


class Geometry:
    def __init__(self):
        self.points = all_points()
        self.idx = {p: i for i, p in enumerate(self.points)}
        lmap = all_isotropic_lines(self.points)
        self.lines = [tuple(sorted(set(L))) for L in lmap.values()]
        assert len(self.lines) == len(lmap)
        self.n = len(self.points)
        self.m = len(self.lines)
        self.through = [[] for _ in range(self.n)]
        for lid, L in enumerate(self.lines):
            for p in L:
                self.through[p].append(lid)
        self._line_of_points = {frozenset(L): i for i, L in enumerate(self.lines)}

    def incidence_matrix(self):
        M = [[0] * self.m for _ in range(self.n)]
        for lid, L in enumerate(self.lines):
            for p in L:
                M[p][lid] = 1
        return M

    def image_line(self, perm, lid):
        """Given a point permutation, the image of line lid, as a line id."""
        return self._line_of_points.get(frozenset(perm[p] for p in self.lines[lid]))
