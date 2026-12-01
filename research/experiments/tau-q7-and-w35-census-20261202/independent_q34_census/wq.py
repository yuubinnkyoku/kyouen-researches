"""Exact combinatorics of the symplectic generalised quadrangle W(3,q), q in {3,4}.

Points  : 1-dimensional subspaces of F_q^4
Form    : B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2   (non-degenerate alternating)
Lines   : totally isotropic 2-spaces  (q+1 points each)
Spread  : q^2+1 pairwise disjoint lines covering all points (found by exact cover)
Census  : enumeration of transversals (one point per spread class) that meet every
          non-spread line, by depth-first search with constraint propagation.

Only standard library is used.  q=3 uses F_3, q=4 uses F_4 = F_2[t]/(t^2+t+1)
with elements 0,1,2=t,3=t+1 (addition = xor).
"""

from __future__ import annotations

import time


# --------------------------------------------------------------------------- field
def make_field(q):
    """Return (add, mul, neg, inv) tables for F_q, q in {3,4}.  Tables are lists of lists."""
    if q == 3:
        add = [[(a + b) % 3 for b in range(3)] for a in range(3)]
        mul = [[(a * b) % 3 for b in range(3)] for a in range(3)]
        neg = [0, 2, 1]
        inv = [None, 1, 2]
    elif q == 4:

        def _mul(a, b):
            r, x, y = 0, a, b
            while y:
                if y & 1:
                    r ^= x
                x <<= 1
                y >>= 1
            while r & 4:      # t^2 = t + 1
                r ^= 7
            return r

        add = [[a ^ b for b in range(4)] for a in range(4)]
        mul = [[_mul(a, b) for b in range(4)] for a in range(4)]
        neg = [0, 1, 2, 3]
        inv = [None, 1, 3, 2]
    else:
        raise ValueError("q must be 3 or 4")
    return add, mul, neg, inv


# --------------------------------------------------------------------------- geometry
class W3:
    def __init__(self, q: int):
        self.q = q
        self.add, self.mul, self.neg, self.inv = make_field(q)
        self._build_points()
        self._build_lines()

    # ---- basic linear algebra over F_q
    def norm(self, v):
        for c in v:
            if c:
                ic = self.inv[c]
                return tuple(self.mul[c2][ic] for c2 in v)
        raise ValueError("zero vector")

    def b(self, x, y):
        add, mul, neg = self.add, self.mul, self.neg
        t1 = mul[x[0]][y[1]]
        t2 = mul[x[1]][y[0]]
        t3 = mul[x[2]][y[3]]
        t4 = mul[x[3]][y[2]]
        return add[add[t1][neg[t2]]][add[t3][neg[t4]]]

    def _build_points(self):
        q = self.q
        pts = []
        seen = set()
        for v in _all_vectors(q, 4):
            if not any(v):
                continue
            w = self.norm(v)
            if w not in seen:
                seen.add(w)
                pts.append(w)
        pts.sort()
        self.points = pts
        self.pidx = {p: i for i, p in enumerate(pts)}

    def _build_lines(self):
        q = self.q
        pts, idx = self.points, self.pidx
        n = len(pts)
        lines = set()
        for i in range(n):
            xi = pts[i]
            for j in range(i + 1, n):
                if self.b(xi, pts[j]) != 0:
                    continue
                xj = pts[j]
                s = {i, j}
                for t in range(1, q):
                    v = tuple(self.add[xi[k]][self.mul[t][xj[k]]] for k in range(4))
                    s.add(idx[self.norm(v)])
                fs = frozenset(s)
                assert len(fs) == q + 1, (fs, len(fs))
                lines.add(fs)
        self.lines = sorted(lines, key=lambda L: tuple(sorted(L)))
        self.lines_of_point = [[] for _ in range(n)]
        for li, L in enumerate(self.lines):
            for p in L:
                self.lines_of_point[p].append(li)

    # ---- spread
    def find_spread(self, seed=None):
        """A spread: q^2+1 pairwise disjoint lines covering all points (exact cover).

        seed=None gives the canonical (deterministic) spread; any other value gives a
        pseudo-random spread, used to re-run the census on an independent spread."""
        import random
        rng = random.Random(seed)
        n = len(self.points)
        line_list = [tuple(sorted(L)) for L in self.lines]
        point_lines = self.lines_of_point
        covered = [False] * n
        chosen = []

        def available(p):
            cand = [li for li in point_lines[p]
                    if not any(covered[x] for x in line_list[li])]
            if seed is not None:
                rng.shuffle(cand)
            return cand

        def rec():
            best, bestc = None, None
            for p in range(n):
                if covered[p]:
                    continue
                cand = available(p)
                if bestc is None or len(cand) < bestc:
                    best, bestc = p, len(cand)
                    if bestc <= 1:
                        break
            if best is None:
                return True
            for li in available(best):
                for x in line_list[li]:
                    covered[x] = True
                chosen.append(li)
                if rec():
                    return True
                chosen.pop()
                for x in line_list[li]:
                    covered[x] = False
            return False

        assert rec(), "no spread found"
        spread = [self.lines[li] for li in chosen]
        assert len(spread) == self.q * self.q + 1
        assert len(set().union(*spread)) == n
        return spread

    # ---- transversals
    def transversals(self, spread, forbidden=frozenset(), collect=True, limit=None):
        """All transversals of `spread` (exactly one point per class, none in `forbidden`)
        meeting every non-spread line.  Returns a list of tuples of point indices
        (one entry per spread class) when collect, else the number found."""
        q = self.q
        classes = [tuple(sorted(L)) for L in spread]
        ncls = len(classes)
        spread_set = set(spread)
        cons = [L for L in self.lines
                if L not in spread_set and not (L & forbidden)]
        rem = [len([p for p in L if p not in forbidden]) for L in cons]
        cons_of = [[] for _ in range(len(self.points))]
        for ci, L in enumerate(cons):
            for p in L:
                cons_of[p].append(ci)
        domains = [[p for p in L if p not in forbidden] for L in classes]
        chosen = [-1] * ncls
        sols = []
        count = 0

        def rec(ci):
            nonlocal count
            if ci == ncls:
                count += 1
                if collect:
                    sols.append(tuple(chosen))
                return
            if limit is not None and count >= limit:
                return
            for p in domains[ci]:
                chosen[ci] = p
                ok = True
                touched = []
                for p2 in classes[ci]:
                    if p2 == p or p2 in forbidden:
                        continue
                    for k in cons_of[p2]:
                        rem[k] -= 1
                        touched.append(k)
                        if rem[k] == 0:
                            ok = False
                if ok:
                    rec(ci + 1)
                for k in touched:
                    rem[k] += 1
                chosen[ci] = -1
                if limit is not None and count >= limit:
                    return

        rec(0)
        return sols if collect else count

    def transversals_fast(self, spread, fixed=frozenset()):
        """All transversals (one point per class) that meet every non-spread line, with
        pairwise non-collinearity used as propagation.

        Sound for the m = 0 case (|C| = q^2+1): a full solution meets all q^3+q^2+q+1
        lines and has (q^2+1)(q+1) incidences, i.e. exactly one point per line, so two
        chosen points can never be collinear, and pruning collinear partial choices
        loses no solution.  Much faster than transversals() because every chosen point
        kills its q(q+1) collinear partners."""
        q = self.q
        n = len(self.points)
        classes = [tuple(sorted(L)) for L in spread]
        ncls = len(classes)
        spread_set = set(spread)
        clmask = [0] * n
        for p in range(n):
            m = 0
            for z in range(n):
                if z != p and self.b(self.points[p], self.points[z]) == 0:
                    m |= 1 << z
            clmask[p] = m
        cons = [L for L in self.lines if L not in spread_set]
        poss = [len(L) for L in cons]
        cons_of = [[] for _ in range(n)]
        for ci, L in enumerate(cons):
            for p in L:
                cons_of[p].append(ci)
        alive = [True] * n
        chosen = []
        sols = []

        def kill(p):
            """mark p dead; returns list of (line, 1) decrements for undo"""
            alive[p] = False
            touched = []
            for k in cons_of[p]:
                poss[k] -= 1
                touched.append(k)
            return touched

        def revive(p, touched):
            alive[p] = True
            for k in touched:
                poss[k] += 1

        def rec(ci):
            if ci == ncls:
                sols.append(tuple(chosen))
                return
            cand = classes[ci]
            if fixed:
                f = [p for p in cand if p in fixed]
                if f:
                    cand = f
            for p in cand:
                if not alive[p]:
                    continue
                undo = []
                bad = False
                # kill the other points of this class
                for p2 in classes[ci]:
                    if p2 != p and alive[p2]:
                        undo.append((p2, kill(p2)))
                # kill collinear partners
                m = clmask[p]
                while m:
                    low = m & -m
                    z = low.bit_length() - 1
                    m ^= low
                    if alive[z]:
                        undo.append((z, kill(z)))
                for k in cons_of[p]:
                    if poss[k] == 0:
                        bad = True
                        break
                if not bad:
                    for k, v in enumerate(poss):
                        if v == 0:
                            bad = True
                            break
                if not bad:
                    chosen.append(p)
                    rec(ci + 1)
                    chosen.pop()
                for z, touched in reversed(undo):
                    revive(z, touched)
        rec(0)
        return sols

    def all_spreads(self, max_count=None):
        """All spreads of the GQ (partitions of the point set into lines), by exact cover.

        Independent of transversals(): used as a cross-check, since for q even the GQ
        W(3,q) is self-dual (W(3,q) = Q(4,q)), so ovoids of W(3,q) correspond to spreads
        of W(3,q) and the two counts must agree."""
        n = len(self.points)
        lmask = [sum(1 << p for p in L) for L in self.lines]
        plines = self.lines_of_point
        allpts = (1 << n) - 1
        out = []
        chosen = []

        def rec(cov):
            if cov == allpts:
                out.append(tuple(chosen))
                return max_count is None or len(out) < max_count
            bestc, bestcand = None, None
            r = allpts & ~cov
            while r:
                low = r & -r
                p = low.bit_length() - 1
                r ^= low
                cand = [li for li in plines[p] if not (lmask[li] & cov)]
                if bestc is None or len(cand) < bestc:
                    bestc, bestcand = len(cand), cand
                    if bestc <= 1:
                        break
            if bestc == 0:
                return True
            for li in bestcand:
                chosen.append(li)
                cont = rec(cov | lmask[li])
                chosen.pop()
                if not cont:
                    return False
            return True

        rec(0)
        return out

    # ---- helpers
    def projective_line(self, a, b):
        """The PG(3,q)-line spanned by two points (indices) -- not necessarily isotropic.
        Returns a frozenset of point indices of size q+1 (or {a} if a == b)."""
        if a == b:
            return frozenset({a})
        va, vb = self.points[a], self.points[b]
        out = {a, b}
        for t in range(1, self.q):
            w = tuple(self.add[va[k]][self.mul[t][vb[k]]] for k in range(4))
            out.add(self.pidx[self.norm(w)])
        return frozenset(out)

    def add_points(self, a, b):
        """Sum of two point vectors, normalised back to a point index."""
        va, vb = self.points[a], self.points[b]
        w = tuple(self.add[va[k]][vb[k]] for k in range(4))
        return self.pidx[self.norm(w)]

    def perp(self, x):
        """Polar hyperplane of a point: {z : B(x,z)=0}; a 3-space with q^2+q+1 points."""
        return frozenset(z for z in range(len(self.points))
                         if self.b(self.points[x], self.points[z]) == 0)

    def line_histogram(self, C):
        """Counter-free histogram: tuple (n1,n2,...) of |C cap L| over all lines (0 if non-blocking)."""
        h = [0] * (self.q + 2)
        for L in self.lines:
            k = len(L & C)
            h[k] += 1
        return tuple(h)

    def is_blocking(self, C):
        return all(len(L & C) >= 1 for L in self.lines)


def _all_vectors(q, n):
    if n == 0:
        yield ()
        return
    for head in range(q):
        for tail in _all_vectors(q, n - 1):
            yield (head,) + tail


# --------------------------------------------------------------------------- report helpers
def spread_lines_as_points(G, spread):
    return [[G.points[p] for p in sorted(L)] for L in spread]


def describe_point(G, p):
    return G.points[p]


if __name__ == "__main__":
    for q in (3, 4):
        t0 = time.perf_counter()
        G = W3(q)
        sp = G.find_spread()
        t1 = time.perf_counter()
        print(f"q={q}: #points={len(G.points)} #lines={len(G.lines)} "
              f"#spread={len(sp)} classes={sorted(len(L) for L in sp)[:1]}.."
              f" ({t1 - t0:.2f}s)")
        print("  spread stabiliser check: disjoint =",
              sum(len(L) for L in sp) == len(G.points))
