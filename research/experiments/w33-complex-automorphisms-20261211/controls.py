"""Complexes whose automorphism group is known independently.

Every number here is quotable without any code from this round: the symmetry
groups of the platonic boundaries, of a cycle, of a disjoint union and of a
complete bipartite graph are textbook.  They are the calibration that has to
pass before any board is measured; a single failure would mean the refinement
is unsound (group too small) or the search incomplete (group too small) or the
leaf verification missing (group too large).
"""

import itertools


def _all_subsets(vertices, size):
    for combo in itertools.combinations(sorted(vertices), size):
        yield frozenset(combo)


def simplex(n):
    """The full simplex on n vertices: Aut = S_n, flag."""
    faces = []
    for k in range(n + 1):
        faces.extend(_all_subsets(range(n), k))
    return n, faces


def simplex_boundary(n):
    """The boundary of the (n-1)-simplex: Aut = S_n, not flag for n >= 4."""
    faces = []
    for k in range(n):
        faces.extend(_all_subsets(range(n), k))
    return n, faces


def cross_polytope(m):
    """The boundary of the m-dimensional cross-polytope (= 2^m-cell).

    Vertices are pairs (i, eps) for i < m, eps in {0,1}.  A face is any set
    containing at most one of {2i, 2i+1} for each i, of dimension <= m-1.
    Aut = C_2 wr S_m of order 2^m m!.
    """
    n = 2 * m
    faces = []
    for size in range(m + 1):
        for blocks in itertools.combinations(range(m), size):
            for signs in itertools.product((0, 1), repeat=size):
                faces.append(frozenset(2 * b + s for b, s in zip(blocks, signs)))
    return n, faces


def cycle(n):
    """The n-cycle as a 1-complex: Aut = D_2n of order 2n (n >= 3)."""
    faces = [frozenset((i,)) for i in range(n)]
    faces += [frozenset((i, (i + 1) % n)) for i in range(n)]
    return n, faces


def disjoint_union(parts):
    """Disjoint union: Aut = product of the parts' groups, permuted by ties."""
    faces = []
    offset = 0
    for n, part in parts:
        faces.extend(frozenset(v + offset for v in face) for face in part)
        offset += n
    return offset, faces


def complete_bipartite(a, b):
    """K_{a,b} as a 1-complex: Aut = S_a x S_b, times 2 when a == b."""
    n = a + b
    faces = [frozenset((i,)) for i in range(n)]
    faces += [frozenset((i, a + j)) for i in range(a) for j in range(b)]
    return n, faces


def icosahedron():
    """The boundary of the icosahedron: 12 vertices, 20 faces, Aut = A_5 x C_2."""
    phi = (1 + 5 ** 0.5) / 2
    verts = []
    for s1 in (1, -1):
        for s2 in (1, -1):
            verts.append((0.0, s1 * 1.0, s2 * phi))
            verts.append((s1 * 1.0, s2 * phi, 0.0))
            verts.append((s2 * phi, 0.0, s1 * 1.0))
    # Deduplicate and take the convex hull's triangular faces by distance: two
    # vertices are adjacent at the minimum distance.
    uniq = sorted(set(verts))
    n = len(uniq)
    assert n == 12, n

    def d2(p, q):
        return sum((x - y) ** 2 for x, y in zip(p, q))

    dists = sorted({round(d2(uniq[i], uniq[j]), 9)
                    for i in range(n) for j in range(i + 1, n)})
    edge_len = dists[0]
    edges = {(i, j) for i in range(n) for j in range(i + 1, n)
             if abs(d2(uniq[i], uniq[j]) - edge_len) < 1e-6}
    faces = [frozenset((i,)) for i in range(n)]
    faces += [frozenset(e) for e in edges]
    triangles = []
    for i, j, k in itertools.combinations(range(n), 3):
        if ((i, j) in edges or (j, i) in edges) and \
           ((i, k) in edges or (k, i) in edges) and \
           ((j, k) in edges or (k, j) in edges):
            triangles.append(frozenset((i, j, k)))
    assert len(triangles) == 20, len(triangles)
    faces += triangles
    return n, faces


def controls():
    """Name, (n, faces), known |Aut|, and why the number is known."""
    out = []
    out.append(("simplex4", simplex(4), 24, "S_4 on the 4 vertices"))
    out.append(("boundary_tetrahedron", simplex_boundary(4), 24, "S_4; not a flag complex"))
    out.append(("boundary_4simplex", simplex_boundary(5), 120, "S_5; not flag"))
    out.append(("cross_polytope_3", cross_polytope(3), 48, "C_2^3 x S_3 = 48"))
    out.append(("cross_polytope_4", cross_polytope(4), 384, "C_2^4 x S_4 = 384"))
    out.append(("cycle5", cycle(5), 10, "D_10"))
    out.append(("cycle7", cycle(7), 14, "D_14"))
    out.append(("two_cycles5", disjoint_union([cycle(5), cycle(5)]), 200,
                "2 x 10 x 10 = 200 (equal parts may be swapped)"))
    out.append(("cycle5_plus_cycle7", disjoint_union([cycle(5), cycle(7)]), 140,
                "10 x 14, no swap: the parts differ"))
    out.append(("K33", complete_bipartite(3, 3), 72, "S_3 x S_3 x 2 = 72"))
    out.append(("K34", complete_bipartite(3, 4), 144, "S_3 x S_4 = 144"))
    out.append(("icosahedron", icosahedron(), 120, "A_5 x C_2"))
    return out
