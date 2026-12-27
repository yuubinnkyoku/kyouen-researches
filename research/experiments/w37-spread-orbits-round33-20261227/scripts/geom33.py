"""Self-contained clean-room W(3,7) isotropic-line geometry for round33.

Definition copied/adapted from the tracked read-only round30 clean-room file
research/experiments/w37-global-spreads-round30-20261227/geom30.py.

Points are canonical projective vectors in PG(3,7), with
    B(x,y) = x0*y2 - x2*y0 + x1*y3 - x3*y1  (mod 7).
Lines are the totally isotropic projective lines, in the same sorted order
used by tracked wplane.build(7).  The main round33 script cross-checks this
ordering against tracked wplane.build(7) without importing it here.
"""
import itertools

Q = 7


def canon(v, q=Q):
    v = [int(c) % q for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, q)
            return tuple((x * inv) % q for x in v)
    return None


def symp(x, y, q=Q):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def build(q=Q):
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4)} - {None})
    n = len(pts)
    assert n == (q + 1) * (q * q + 1) == 400
    pidx = {p: i for i, p in enumerate(pts)}
    for p in pts:
        assert symp(p, p, q) == 0
    perp = [[j for j, y in enumerate(pts) if symp(pts[i], y, q) == 0] for i in range(n)]
    assert all(len(p) == q * q + q + 1 == 57 for p in perp)
    line_sets = set()
    for i in range(n):
        xi = pts[i]
        for j in perp[i]:
            if j <= i:
                continue
            xj = pts[j]
            L = set()
            for s in range(q):
                for t in range(q):
                    if s == 0 and t == 0:
                        continue
                    L.add(pidx[canon([(s * a + t * b) % q for a, b in zip(xi, xj)], q)])
            for a in L:
                for b in L:
                    assert symp(pts[a], pts[b], q) == 0
            assert len(L) == q + 1 == 8
            line_sets.add(frozenset(L))
    lines = sorted((tuple(sorted(L)) for L in line_sets), key=lambda t: list(t))
    assert len(lines) == 400 and len(set(lines)) == 400
    through = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)
    assert all(len(t) == q + 1 == 8 for t in through)
    for p in range(n):
        covered = set()
        for li in through[p]:
            others = set(lines[li]) - {p}
            assert not (covered & others)
            covered |= others
        assert covered == set(perp[p]) - {p}
    for a in range(400):
        for b in range(a + 1, 400):
            assert len(set(lines[a]) & set(lines[b])) <= 1
    return {"pts": pts, "lines": lines, "through": through, "perp": perp}
