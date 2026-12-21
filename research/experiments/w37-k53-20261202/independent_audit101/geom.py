"""Independent, from-scratch model of the symplectic polar space W(3,q).

No code is imported from any other experiment directory.  Everything here is
written for audit 101 and is used by audit_A.py / census_B.py / audit_movoid.py.

Model
-----
V = F_q^4 with the alternating form
    B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2      (mod q)
The points of W(3,q) are *all* projective points of PG(3,q) (every 1-space is
totally isotropic for an alternating form), i.e. the canonical representatives
with first non-zero entry 1.  The lines are the spans of pairs x,y with
B(x,y)=0 (totally isotropic 2-spaces); each has q+1 points.
Counts: (q+1)(q^2+1) points and the same number of lines.

Conventions
-----------
* point id = index in the sorted list of canonical vectors
* ``perp[i]`` = bitmask of {j : B(pts[i],pts[j]) == 0}   (includes i; |perp|=q^2+q+1)
* x ~ y (collinear)  <=>  x != y and B(x,y) == 0
* every mask is a python int whose bit p is point p
"""

import itertools


class W3q:
    def __init__(self, q):
        assert q >= 2
        self.q = q
        inv_cache = {}

        def normalize(v):
            for c in v:
                if c:
                    if c not in inv_cache:
                        inv_cache[c] = pow(c, -1, q)
                    ic = inv_cache[c]
                    return tuple((x * ic) % q for x in v)
            raise ValueError("zero vector")

        pts = set()
        for v in itertools.product(range(q), repeat=4):
            if any(v):
                pts.add(normalize(v))
        self.pts = sorted(pts)
        self.n = len(self.pts)
        self.idx = {p: i for i, p in enumerate(self.pts)}
        assert self.n == (q + 1) * (q * q + 1), (self.n, (q + 1) * (q * q + 1))
        self.full = (1 << self.n) - 1

        # B matrix
        n = self.n
        B = [[0] * n for _ in range(n)]
        for i, x in enumerate(self.pts):
            x0, x1, x2, x3 = x
            for j, y in enumerate(self.pts):
                B[i][j] = (x0 * y[1] - x1 * y[0] + x2 * y[3] - x3 * y[2]) % q
        self.B = B

        # perp masks
        perp = [0] * n
        for i in range(n):
            m = 0
            Bi = B[i]
            for j in range(n):
                if Bi[j] == 0:
                    m |= 1 << j
            perp[i] = m
        self.perp = perp

        # lines: spans of collinear pairs, deduplicated
        lineset = {}
        for i in range(n):
            for j in range(i + 1, n):
                if B[i][j] != 0:
                    continue
                u, v = self.pts[i], self.pts[j]
                lm = 1 << i
                for t in range(q):
                    w = tuple((v[k] + t * u[k]) % q for k in range(4))
                    lm |= 1 << self.idx[normalize(w)]
                lineset.setdefault(lm, None)
        self.lines = sorted(lineset)
        self._lineset = set(self.lines)
        self.nlines = len(self.lines)
        assert self.nlines == (q + 1) * (q * q + 1), (self.nlines,)
        self.line_of = {}
        self.lines_at = {}
        for li, lm in enumerate(self.lines):
            for p in bits(lm):
                self.lines_at.setdefault(p, []).append(li)
        for p in self.lines_at:
            assert len(self.lines_at[p]) == q + 1, (p, len(self.lines_at[p]))
        # pair -> line id
        for li, lm in enumerate(self.lines):
            pl = bits(lm)
            for a in range(len(pl)):
                for b in range(a + 1, len(pl)):
                    self.line_of[(pl[a], pl[b])] = li

    # ---------------------------------------------------------------- helpers
    def line_mask(self, p, r):
        return self.lines[self.line_of[(min(p, r), max(p, r))]]

    def collinear_pairs(self):
        out = []
        for i in range(self.n):
            Bi = self.B[i]
            for j in range(i + 1, self.n):
                if Bi[j] == 0:
                    out.append((i, j))
        return out

    def cap_bound_table(self, mask):
        """k_L for every line of W(3,q), as a list of length nlines."""
        return [(mask & lm).bit_count() for lm in self.lines]

    def hist_of(self, mask):
        h = {}
        for lm in self.lines:
            k = (mask & lm).bit_count()
            h[k] = h.get(k, 0) + 1
        return h

    def E_of_hist(self, h):
        return sum(k * (k - 1) // 2 * c for k, c in h.items())

    def E_direct(self, mask):
        """Number of collinear (unordered) pairs inside mask -- independent route."""
        tot = 0
        for p in bits(mask):
            tot += (mask & self.perp[p]).bit_count() - 1  # exclude p itself
        assert tot % 2 == 0
        return tot // 2

    def is_blocking(self, mask):
        return all(mask & lm for lm in self.lines)

    # ---------------------------------------------------------------- spreads
    def spread_through(self, li, seed_order=None):
        """Exact-cover search for a spread (q^2+1 pairwise disjoint lines
        covering all points) that contains line ``li``.  Returns list of line ids."""
        q = self.q
        Lm = self.lines[li]
        universe = self.full & ~Lm
        cand = [k for k, lm in enumerate(self.lines) if not (lm & Lm)]
        pof = {}
        for k in cand:
            for p in bits(self.lines[k]):
                pof.setdefault(p, []).append(k)
        assert len(cand) > 0
        return self._cover(universe, pof, [li], seed_order)

    def any_spread(self, seed_line=0):
        """A spread with no prescribed line (forced first line = seed_line)."""
        universe = self.full
        pof = {}
        for k, lm in enumerate(self.lines):
            for p in bits(lm):
                pof.setdefault(p, []).append(k)
        return self._cover(universe, pof, [], seed_line)

    def _cover(self, universe, pof, chosen, _seed):
        lines = self.lines

        def rec(covered, chosen):
            rem = universe & ~covered
            if rem == 0:
                return list(chosen)
            # pick uncovered point with fewest still-allowed lines
            best_p, best_opts = -1, None
            m = rem
            while m:
                b = m & -m
                p = b.bit_length() - 1
                m ^= b
                opts = [k for k in pof[p] if not (lines[k] & covered)]
                if best_opts is None or len(opts) < len(best_opts):
                    best_p, best_opts = p, opts
                    if len(opts) <= 1:
                        break
            if not best_opts:
                return None
            for k in best_opts:
                r = rec(covered | lines[k], chosen + [k])
                if r is not None:
                    return r
            return None

        start = self.full & ~universe  # points already covered by forced lines
        return rec(start, chosen)


def bits(mask):
    out = []
    m = mask
    while m:
        b = m & -m
        out.append(b.bit_length() - 1)
        m ^= b
    return out


def verify_spread(W, spread):
    """A spread must be q^2+1 pairwise disjoint lines covering every point."""
    q = W.q
    assert len(spread) == q * q + 1, (len(spread), q * q + 1)
    seen = 0
    for li in spread:
        lm = W.lines[li]
        assert lm & seen == 0, "spread lines meet"
        assert lm.bit_count() == q + 1
        seen |= lm
    assert seen == W.full, "spread does not cover all points"
    return True
