"""The incidence census of a set of lines on a cubic surface.

For a set of lines on a surface in PG(3,q) this records, at every F_q-rational
point of the surface that carries more than one of the lines, how many lines
pass through it.  A point carrying three or more of the 27 lines is an
Eckardt point.  The census also records the triangles of the meeting graph
and the planes that contain three of the lines, because the classical theory
says the 45 tritangent planes are the triangles and the question of this
round is whether the 45 triple points are the same triangles.

Enumerating every plane of PG(3,q) costs O(q^8) and is not needed: a plane
that carries two of the lines is spanned by them, so the 135 meeting pairs
give every candidate plane at once.
"""

import itertools

import pg3


def incidence(lines_on):
    """point -> set of indices of the lines through it."""
    inc = {}
    for idx, L in enumerate(lines_on):
        for p in L:
            inc.setdefault(p, set()).add(idx)
    return inc


def census(lines_on):
    n = len(lines_on)
    inc = incidence(lines_on)
    degrees = [0] * n
    edges = []
    for a, b in itertools.combinations(range(n), 2):
        common = lines_on[a] & lines_on[b]
        if common:
            assert len(common) == 1, "two distinct lines met in two points"
            edges.append((a, b, next(iter(common))))
            degrees[a] += 1
            degrees[b] += 1
    m_P = {p: len(s) - 1 for p, s in inc.items() if len(s) >= 2}
    histogram = {}
    for v in m_P.values():
        histogram[v] = histogram.get(v, 0) + 1
    per_line = [sorted(m_P.get(p, 0) for p in L) for L in lines_on]
    triangles = set()
    for a, b, c in itertools.combinations(range(n), 3):
        if (lines_on[a] & lines_on[b]) and (lines_on[b] & lines_on[c]) \
                and (lines_on[a] & lines_on[c]):
            triangles.add((a, b, c))
    concurrent = set()
    for p, s in inc.items():
        if len(s) >= 3:
            for tri in itertools.combinations(sorted(s), 3):
                concurrent.add(tri)
    deg_hist = {}
    for d in degrees:
        deg_hist[d] = deg_hist.get(d, 0) + 1
    adj = [set() for _ in range(n)]
    for a, b, _ in edges:
        adj[a].add(b)
        adj[b].add(a)
    lam = {}
    for a, b, _ in edges:
        k = len(adj[a] & adj[b])
        lam[k] = lam.get(k, 0) + 1
    return {
        "lines": n,
        "edges": len(edges),
        "degrees": degrees,
        "degree_histogram": deg_hist,
        "m_histogram": histogram,
        "triple_points": sum(1 for v in m_P.values() if v >= 2),
        "quadruple_points": sum(1 for v in m_P.values() if v >= 3),
        "m_values": m_P,
        "per_line": per_line,
        "triangles": triangles,
        "concurrent_triples": concurrent,
        "lambda_histogram": lam,
        "points_on_two_or_more": len(m_P),
        "incidences": sum(len(s) for s in inc.values()),
    }


def nullspace_one(F, rows):
    """The canonical nonzero vector u with u . row = 0 for every row, when the
    kernel is one dimensional."""
    m = [list(r) + [F.one if i == j else F.zero for j in range(len(rows))]
         for i, r in enumerate(rows)]
    nrow, ncol = len(rows), 4
    pivot_row = 0
    for col in range(ncol):
        piv = None
        for r in range(pivot_row, nrow):
            if m[r][col]:
                piv = r
                break
        if piv is None:
            continue
        m[pivot_row], m[piv] = m[piv], m[pivot_row]
        inv = F.inv(m[pivot_row][col])
        m[pivot_row] = [F.mul(x, inv) for x in m[pivot_row]]
        for r in range(nrow):
            if r != pivot_row and m[r][col]:
                f = m[r][col]
                m[r] = [F.sub(m[r][c], F.mul(f, m[pivot_row][c])) for c in range(len(m[r]))]
        pivot_row += 1
        if pivot_row == nrow:
            break
    pivot_cols = []
    for r in range(pivot_row):
        for c in range(ncol):
            if m[r][c]:
                pivot_cols.append(c)
                break
    free = [c for c in range(ncol) if c not in pivot_cols]
    assert len(free) == 1, "kernel is not one dimensional: %r" % (free,)
    u = [F.zero] * ncol
    u[free[0]] = F.one
    for r, c in enumerate(pivot_cols):
        u[c] = F.neg(m[r][free[0]])
    return pg3.canonical(F, tuple(u))


def line_planes(F, lines_on, all_points=None):
    """The planes carrying at least two of the lines, and the lines they carry.

    A plane carrying two meeting lines is the span of their union, so the
    candidates are exactly the spans of the meeting pairs.
    """
    if all_points is None:
        all_points = pg3.points(F)
    candidates = set()
    for a, b, point in _meeting_pairs(lines_on):
        others = [p for p in lines_on[a] if p != point][:1] + \
                 [p for p in lines_on[b] if p != point][:1]
        rows = [point] + others
        u = nullspace_one(F, rows)
        candidates.add(u)
    out = {}
    for u in candidates:
        plane = frozenset(p for p in all_points if pg3._dot(F, u, p) == F.zero)
        members = tuple(i for i, L in enumerate(lines_on) if L <= plane)
        if len(members) >= 2:
            out[u] = members
    return out


def _meeting_pairs(lines_on):
    for a, b in itertools.combinations(range(len(lines_on)), 2):
        common = lines_on[a] & lines_on[b]
        if common:
            yield a, b, next(iter(common))
