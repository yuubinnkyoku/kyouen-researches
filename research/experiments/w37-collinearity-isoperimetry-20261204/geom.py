"""W(3,q) built from scratch: points, isotropic lines, all lines, the polarity.

Conventions
-----------
Points are the projective points of PG(3,q), represented by canonical vectors
(first non-zero coordinate equal to 1).  Two enumeration orders are provided
because the stored witnesses in this repository were produced by another
script and we refuse to assume an index convention (see `load_witness`).

The symplectic form is

    <x, y> = x0 y1 - x1 y0 + x2 y3 - x3 y2   (mod q),

non-degenerate and alternating, so W(3,q) is the polar space of totally
isotropic lines for this form.  Every point is isotropic (x . x = 0) -- the
point set of W(3,q) is all of PG(3,q); only the *lines* are restricted.

Vocabulary used below
---------------------
isotropic line   : a 2-dimensional totally isotropic subspace (a line of W).
non-isotropic    : a line of PG(3,q) that is not totally isotropic.  For such
                   a line M the restricted form is non-degenerate, so
                   F^4 = M (+) M^perp and M^perp is again non-isotropic.
                   Moreover M^perp != M and the map is fixed-point free.
"""

import itertools


def canon(v, q):
    """Canonical representative of the projective point spanned by v."""
    v = [int(c) % q for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, q)
            return tuple((x * inv) % q for x in v)
    return None


def dot(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def points_lex(q):
    """Canonical points sorted lexicographically as tuples."""
    return sorted({canon(v, q) for v in itertools.product(range(q), repeat=4)} - {None})


def points_first_seen(q):
    """Canonical points in order of first appearance in a lexicographic scan."""
    seen, out = set(), []
    for v in itertools.product(range(q), repeat=4):
        c = canon(v, q)
        if c is not None and c not in seen:
            seen.add(c)
            out.append(c)
    return out


def span_line(x, y, q):
    """The projective line through two independent points, as a frozenset."""
    pts = set()
    for s in range(q):
        for t in range(q):
            if s or t:
                pts.add(canon([(s * a + t * b) % q for a, b in zip(x, y)], q))
    return frozenset(pts)


class W:
    def __init__(self, q, order="lex"):
        self.q = q
        self.pts = points_lex(q) if order == "lex" else points_first_seen(q)
        self.idx = {p: i for i, p in enumerate(self.pts)}
        n = len(self.pts)
        assert n == (q + 1) * (q * q + 1), (n, q)

        # perp[x] = every point orthogonal to x, including x
        self.perp = [[j for j in range(n) if dot(self.pts[i], self.pts[j], q) == 0]
                     for i in range(n)]

        # isotropic lines: spans of orthogonal pairs
        iso = set()
        for i in range(n):
            for j in self.perp[i]:
                if j > i:
                    iso.add(span_line(self.pts[i], self.pts[j], q))
        self.iso_lines = sorted(iso, key=sorted)
        # all lines of PG(3,q)
        allm = set()
        for i in range(n):
            for j in range(i + 1, n):
                allm.add(span_line(self.pts[i], self.pts[j], q))
        self.all_lines = sorted(allm, key=sorted)

        # index versions
        self.iso_idx = [frozenset(self.idx[p] for p in L) for L in self.iso_lines]
        self.all_idx = [frozenset(self.idx[p] for p in L) for L in self.all_lines]
        iso_set = set(self.iso_idx)
        self.noniso_idx = [L for L in self.all_idx if L not in iso_set]

        self.lines_through = [[] for _ in range(n)]
        for li, L in enumerate(self.iso_idx):
            for p in L:
                self.lines_through[p].append(li)

        self._build_perp_lines()

    def _build_perp_lines(self):
        """perp of every line, as a frozenset of point indices.

        For a line M = span(x, y) we have M^perp = x^perp cap y^perp as point
        sets, so two 57-element intersections give the answer without solving
        a linear system.
        """
        perp_sets = [set(v) for v in self.perp]
        self.perp_line = {}
        for L in self.all_idx:
            i, j = sorted(L)[:2]
            self.perp_line[L] = frozenset(perp_sets[i] & perp_sets[j])

    def sanity(self):
        """The structural facts the theory rests on.  Raises on failure."""
        q = self.q
        out = {}
        out["points"] = len(self.pts)
        out["iso_lines"] = len(self.iso_idx)
        out["all_lines"] = len(self.all_idx)
        out["noniso_lines"] = len(self.noniso_idx)
        assert out["points"] == (q + 1) * (q * q + 1)
        assert out["iso_lines"] == (q + 1) * (q * q + 1)
        assert out["all_lines"] == (q * q + 1) * (q * q + q + 1)
        assert out["noniso_lines"] == out["all_lines"] - out["iso_lines"]
        for L in self.all_idx:
            assert len(L) == q + 1
        for p in range(out["points"]):
            assert len(self.lines_through[p]) == q + 1
            # the q+1 isotropic lines through p partition perp[p] - {p}
            covered = set()
            for li in self.lines_through[p]:
                s = set(self.iso_idx[li]) - {p}
                assert not (covered & s), "lines through p overlap"
                covered |= s
            assert covered == set(self.perp[p]) - {p}, "lines through p do not cover perp"
            out["perp_size"] = len(self.perp[p])
        # the radical lemma: every isotropic line inside p^perp passes through p
        for p in range(out["points"]):
            sup = set(self.perp[p])
            for L in self.iso_idx:
                if L <= sup:
                    assert p in L, ("isotropic line in p^perp avoiding p", p, sorted(L))
        # the polarity is a fixed-point-free involution on non-isotropic lines
        seen = set()
        pairs = 0
        for L in self.noniso_idx:
            M = self.perp_line[L]
            assert len(M) == q + 1, (len(M), "perp is not a line")
            assert M in set(self.noniso_idx), "perp of non-isotropic line is isotropic"
            assert M != L, "fixed point"
            assert self.perp_line[M] == L, "not an involution"
            if L not in seen:
                seen.add(L)
                seen.add(M)
                pairs += 1
        assert pairs * 2 == out["noniso_lines"]
        out["noniso_pairs"] = pairs
        # perp of a non-isotropic line meets it in nothing (disjoint in points)
        for L in self.noniso_idx:
            assert not (L & self.perp_line[L])
        return out


def k_distribution(w, S):
    """k_M = |S cap M| over non-isotropic lines, and the pair structure."""
    S = set(S)
    dist = {}
    for L in w.noniso_idx:
        k = len(L & S)
        dist[k] = dist.get(k, 0) + 1
    return dist


def check_polar_pair(w, S, m):
    """Theorem PP on non-isotropic lines: |S cap M| + |S cap M^perp| = 2m."""
    S = set(S)
    bad = []
    for L in w.noniso_idx:
        k = len(L & S)
        kk = len(w.perp_line[L] & S)
        if k + kk != 2 * m:
            bad.append((sorted(L), k, sorted(w.perp_line[L]), kk))
    return bad


def is_m_ovoid(w, S, m):
    S = set(S)
    if len(S) != m * (w.q * w.q + 1):
        return False
    return all(len(L & S) == m for L in w.iso_idx)
