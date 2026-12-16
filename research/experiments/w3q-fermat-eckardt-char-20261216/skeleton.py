"""The multiplicity skeleton of a set of lines on a cubic surface.

A point of the surface carries a *multiplicity*: the number of the given lines
that pass through it.  This module computes, for a set of lines on a surface in
PG(3,q),

  * the tritangent planes, that is, the planes carrying exactly three lines,
  * for each of them whether the three lines are concurrent (an *Eckardt
    plane*) or form a triangle,
  * the multiplicity of every point that carries at least two lines,
  * the sorted multiplicity multiset along each line.

The plane census never enumerates the planes of PG(3,q), which would cost
O(q^8).  A plane carrying two meeting lines is spanned by their union, so the
meeting pairs give every candidate at once, and a line lies in a plane exactly
when two of its points do.
"""

import itertools

import census
import pg3


def zero_count(u):
    """How many of the four coefficients of the plane covector vanish."""
    return sum(1 for c in u if c == 0)


def line_in_plane(F, u, line):
    """Whether the whole line lies in the plane u . x = 0.

    A line is determined by any two of its points, so testing two is exact;
    enumerating the plane's q^2+q+1 points instead would dominate the cost.
    """
    two = list(line)[:2]
    assert len(two) == 2
    return all(pg3._dot(F, u, p) == F.zero for p in two)


def tritangent_planes(F, lines_on):
    """Plane covector -> the tuple of line indices it carries, for exactly three."""
    out = {}
    for a, b in itertools.combinations(range(len(lines_on)), 2):
        common = lines_on[a] & lines_on[b]
        if not common:
            continue
        point = next(iter(common))
        rest = [p for p in lines_on[a] if p != point][:1] + \
               [p for p in lines_on[b] if p != point][:1]
        u = census.nullspace_one(F, [point] + rest)
        if u in out:
            continue
        members = tuple(i for i, L in enumerate(lines_on) if line_in_plane(F, u, L))
        if len(members) == 3:
            out[u] = members
        elif len(members) > 3:
            raise AssertionError("a plane carries %d lines" % len(members))
    return out


def plane_kind(lines_on, members):
    """("concurrent", point) or ("triangle", (v1, v2, v3)), for a tritangent plane."""
    a, b, c = members
    vertices = []
    for x, y in ((a, b), (b, c), (a, c)):
        common = lines_on[x] & lines_on[y]
        assert common, "two lines of a plane do not meet"
        vertices.append(next(iter(common)))
    if len(set(vertices)) == 1:
        return "concurrent", vertices[0]
    assert len(set(vertices)) == 3, "three lines in a plane gave two vertices"
    return "triangle", tuple(sorted(vertices))


def profile(lines_on):
    """Per-line sorted multiplicity multiset and the global point -> multiplicity map."""
    inc = census.incidence(lines_on)
    m_P = {p: len(s) - 1 for p, s in inc.items() if len(s) >= 2}
    per_line = [tuple(sorted(m_P.get(p, 0) for p in L)) for L in lines_on]
    return per_line, m_P


def skeleton(F, lines_on):
    """Everything this round measures about one set of lines."""
    planes = tritangent_planes(F, lines_on)
    per_line, m_P = profile(lines_on)
    by_zeros = {}
    kinds = {}
    plane_rows = []
    for u in sorted(planes):
        members = planes[u]
        kind, where = plane_kind(lines_on, members)
        z = zero_count(u)
        by_zeros[z] = by_zeros.get(z, 0) + 1
        kinds[(z, kind)] = kinds.get((z, kind), 0) + 1
        plane_rows.append((u, members, z, kind, where))
    profiles = set(per_line)
    return {
        "lines": len(lines_on),
        "tritangent_planes": len(planes),
        "planes_by_zero_coefficients": {str(k): v for k, v in sorted(by_zeros.items())},
        "planes_by_zero_coefficients_and_kind": {
            "%d/%s" % k: v for k, v in sorted(kinds.items())},
        "planes": plane_rows,
        "eckardt_points": sum(1 for v in m_P.values() if v >= 2),
        "double_points": sum(1 for v in m_P.values() if v == 1),
        "multiple_points": len(m_P),
        "points_on_lines": len(set().union(*lines_on)),
        "incidences": sum(len(L) for L in lines_on),
        "per_line_profile": sorted(profiles),
        "per_line_is_uniform": len(profiles) == 1,
        "per_line_first": list(per_line[0]) if per_line else [],
        "m_values": m_P,
    }


def cap_polynomial(adjacency, max_size=6):
    """Independent sets of the 27-vertex meeting graph, by size.

    Pairwise non-meeting lines are pairwise skew, so these are the "caps" of the
    line system: the polynomial K1865 and K1867 record for GQ(2,4).
    """
    n = len(adjacency)
    counts = [0] * (max_size + 1)

    def extend(candidates, size):
        counts[size] += 1
        if size == max_size:
            return
        for idx, v in enumerate(candidates):
            extend([w for w in candidates[idx + 1:] if w not in adjacency[v]], size + 1)

    extend(list(range(n)), 0)
    return counts


def meeting_graph(lines_on):
    n = len(lines_on)
    adj = [set() for _ in range(n)]
    for a, b in itertools.combinations(range(n), 2):
        if lines_on[a] & lines_on[b]:
            adj[a].add(b)
            adj[b].add(a)
    return adj


def surface_points(F):
    """The number of F_q-rational points of x0^3+x1^3+x2^3+x3^3 = 0.

    A cube table turns the naive q^4 search into q^3: for each triple the
    required cube of the last coordinate is known, and the table gives every
    element that has it.
    """
    q = F.q
    cube = [F.cube(a) for a in range(q)]
    pre = {}
    for a, c in enumerate(cube):
        pre.setdefault(c, []).append(a)
    total = 0
    for x0 in range(q):
        c0 = cube[x0]
        for x1 in range(q):
            c01 = F.add(c0, cube[x1])
            for x2 in range(q):
                s = F.neg(F.add(c01, cube[x2]))
                total += len(pre.get(s, ()))
    assert total >= 1
    return (total - 1) // (q - 1)
