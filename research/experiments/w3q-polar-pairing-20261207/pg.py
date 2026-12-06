"""Self-contained PG(3,q) model, its symplectic polarity on lines, and m-ovoids of W(3,q).

Nothing here is imported from another experiment, so that the polar-pairing identity
can be tested against a geometry built only from the definitions.

    V = F_q^4,  B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (non-degenerate alternating)
    W(3,q):  points = all projective points (B(x,x) = 0 always),
             lines  = 2-spaces that are totally isotropic (B vanishes identically).

The polarity of the *projective space* is  L -> L^perp  on lines: dim L = 2 and
dim V = 4, so L^perp is again a line.  A line is isotropic iff L = L^perp
("self-polar"); otherwise L and L^perp are disjoint lines whose points are pairwise
orthogonal.
"""

import itertools


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), q - 2, q)
            return tuple((y * inv) % q for y in v)
    raise ValueError("zero vector")


def B(u, v, q):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % q


def gauss_binom(n, k, q):
    num = den = 1
    for i in range(k):
        num *= q ** (n - i) - 1
        den *= q ** (k - i) - 1
    return num // den


class Geometry:
    """Points, all lines of PG(3,q), and the polarity L -> L^perp."""

    def __init__(self, q):
        self.q = q
        pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4)
                      if any(v)})
        assert len(pts) == (q ** 4 - 1) // (q - 1)
        self.pts = pts
        self.index = {p: i for i, p in enumerate(pts)}
        n = len(pts)

        # orthogonal-point masks, so that L^perp is an intersection
        self.orth = []
        for u in pts:
            m = 0
            for i, w in enumerate(pts):
                if B(u, w, q) == 0:
                    m |= 1 << i
            self.orth.append(m)

        # all 2-spaces, listed by spanning pairs
        lines = set()
        for i in range(n):
            for j in range(i + 1, n):
                lines.add(self.span(pts[i], pts[j]))
        assert len(lines) == gauss_binom(4, 2, q), (len(lines), gauss_binom(4, 2, q))
        self.lines = sorted(lines)
        self.line_of = {L: li for li, L in enumerate(self.lines)}

        # isotropic (W-) lines: B vanishes on the span
        iso = []
        for li, L in enumerate(self.lines):
            gens = [pts[i] for i in L]
            if all(B(a, b, q) == 0 for a, b in itertools.combinations(gens, 2)):
                iso.append(li)
        self.iso = iso
        self.iso_set = set(iso)
        self.noniso = [li for li in range(len(self.lines)) if li not in self.iso_set]
        assert all(len(self.lines[li]) == q + 1 for li in iso)
        assert len(iso) == (q + 1) * (q * q + 1), (len(iso), (q + 1) * (q * q + 1))

        # polarity on lines: L^perp is the intersection of the orthogonal masks
        perp = {}
        for li, L in enumerate(self.lines):
            mask = (1 << n) - 1
            for i in L:
                mask &= self.orth[i]
            cand = frozenset(i for i in range(n) if mask >> i & 1)
            assert len(cand) == q + 1, (li, len(cand))
            perp[li] = self.line_of[cand]
        self.perp = perp

        # structural checks
        for li in range(len(self.lines)):
            assert perp[perp[li]] == li, "the polarity is an involution"
        for li in iso:
            assert perp[li] == li, "isotropic lines are self-polar"
        for li in self.noniso:
            assert perp[li] != li
            assert not (self.lines[li] & self.lines[perp[li]]), "L and L^perp are disjoint"
            for a in self.lines[li]:
                for b in self.lines[perp[li]]:
                    assert B(pts[a], pts[b], q) == 0, "L is orthogonal to L^perp"
        assert len(self.noniso) % 2 == 0
        reps = {min(li, perp[li]) for li in self.noniso}
        assert len(reps) * 2 == len(self.noniso), "non-isotropic lines pair up"
        self.pairs = sorted(reps)

        # incidence bitmasks
        self.masks = [sum(1 << i for i in L) for L in self.lines]
        self.iso_masks = [self.masks[li] for li in iso]

    def span(self, p, r):
        q = self.q
        out = set()
        for a, b in itertools.product(range(q), repeat=2):
            if a or b:
                out.add(self.index[canon(tuple((a * p[k] + b * r[k]) % q
                                               for k in range(4)), q)])
        return frozenset(out)

    def defect(self, S, m):
        return sum((bin(S & mk).count("1") - m) ** 2 for mk in self.iso_masks)

    def is_movoid(self, S, m):
        return all(bin(S & mk).count("1") == m for mk in self.iso_masks)

    def line_counts(self, S):
        return [bin(S & mk).count("1") for mk in self.masks]

    def verify_pairing(self, S, m):
        """Polar-pairing identity on every line; returns (bad, nonisotropic histogram)."""
        k = self.line_counts(S)
        bad = [(li, k[li], k[self.perp[li]]) for li in range(len(self.lines))
               if k[li] + k[self.perp[li]] != 2 * m]
        hist = {}
        for li in self.noniso:
            hist[k[li]] = hist.get(k[li], 0) + 1
        return bad, hist
