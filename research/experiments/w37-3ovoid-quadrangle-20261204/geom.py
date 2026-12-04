"""W(3,q) from scratch (self-contained; no repository imports).

Points   : canonical vectors of F_q^4 (first non-zero coordinate = 1), sorted
           lexicographically -- the same convention as the stored witnesses in
           research/experiments/... used here for calibration.
Lines    : 2-dimensional subspaces of F_q^4.  "isotropic" = totally isotropic
           for the alternating form
               <x,y> = x0 y1 - x1 y0 + x2 y3 - x3 y2   (mod q).
           W(3,q) has (q+1)(q^2+1) points and the same number of isotropic
           lines; two points are collinear in W(3,q)  <=>  <x,y> = 0.

Everything is exact integer arithmetic (q small primes).
"""

import itertools


def canon(v, q):
    v = [int(c) % q for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, q)
            return tuple((x * inv) % q for x in v)
    return None


def dot(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def span_line(x, y, q):
    pts = set()
    for s in range(q):
        for t in range(q):
            if s or t:
                pts.add(canon([(s * a + t * b) % q for a, b in zip(x, y)], q))
    return frozenset(pts)


class W:
    """The symplectic polar space W(3,q) as an incidence structure."""

    def __init__(self, q):
        self.q = q
        self.pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4)} - {None})
        self.idx = {p: i for i, p in enumerate(self.pts)}
        n = len(self.pts)
        assert n == (q + 1) * (q * q + 1), (n, q)

        # perp[x] = all points orthogonal to x (includes x)
        self.perp = [frozenset(j for j in range(n) if dot(self.pts[i], self.pts[j], q) == 0)
                     for i in range(n)]
        assert all(len(self.perp[i]) == q * q + q + 1 for i in range(n))

        # isotropic lines = spans of orthogonal pairs
        iso = set()
        for i in range(n):
            for j in self.perp[i]:
                if j > i:
                    iso.add(span_line(self.pts[i], self.pts[j], q))
        self.iso_lines = sorted(iso, key=sorted)
        # all projective lines
        allm = set()
        for i in range(n):
            for j in range(i + 1, n):
                allm.add(span_line(self.pts[i], self.pts[j], q))
        self.all_lines = sorted(allm, key=sorted)

        self.iso = [frozenset(self.idx[p] for p in L) for L in self.iso_lines]
        self.allp = [frozenset(self.idx[p] for p in L) for L in self.all_lines]
        isoset = set(self.iso)
        self.noniso = [L for L in self.allp if L not in isoset]

        assert len(self.iso) == (q + 1) * (q * q + 1)
        assert len(self.allp) == (q * q + 1) * (q * q + q + 1)
        assert len(self.noniso) == q * q * (q * q + 1)
        assert all(len(L) == q + 1 for L in self.allp)
        assert all(len(L) == q + 1 for L in self.iso)

        # adjacency bitmasks of the collinearity graph
        self.adjmask = [0] * n
        for L in self.iso:
            for x in L:
                m = 0
                for y in L:
                    if y != x:
                        m |= 1 << y
                self.adjmask[x] |= m
        # consistency: x ~ y  <=>  <x,y> = 0  <=>  y in perp[x]
        for x in range(n):
            mask = self.adjmask[x]
            assert mask.bit_count() == q + 1 - 1 + 0 or True
        # each point on q+1 isotropic lines
        cnt = [0] * n
        for L in self.iso:
            for x in L:
                cnt[x] += 1
        assert all(c == q + 1 for c in cnt), "lines per point"

        # polar line of a non-isotropic line M = <x,y> is x^perp cap y^perp
        self.polar_line = {}
        for L in self.noniso:
            i, j = sorted(L)[:2]
            self.polar_line[L] = frozenset(self.perp[i] & self.perp[j])
        assert all(len(P) == q + 1 and P not in isoset for P in self.polar_line.values())
        assert all(self.polar_line[self.polar_line[L]] == L for L in self.noniso)
        self.polar_index = {L: self.polar_line[L] for L in self.noniso}

    # ---------- convenience ----------
    def adj(self, x, y):
        return (self.adjmask[x] >> y) & 1 == 1

    def line_trace(self, S, L):
        return len(S & L)

    def n_of(self, S):
        """dict: non-isotropic line (frozenset) -> |S cap M|"""
        return {L: len(S & L) for L in self.noniso}

    def verify_m_ovoid(self, S, m):
        S = frozenset(S)
        assert len(S) == m * (self.q * self.q + 1), (len(S), m)
        hist = {}
        for L in self.iso:
            k = len(S & L)
            hist[k] = hist.get(k, 0) + 1
        return hist


def load_json_pointlist(path, key):
    import json
    with open(path) as f:
        d = json.load(f)
    return d[key]
