"""Why the diagonal tritangent planes are Eckardt exactly in characteristic 2.

The Fermat cubic F = x0^3 + x1^3 + x2^3 + x3^3 carries the 27 lines

    {x_a = z x_b,  x_c = z' x_d}    with z^3 = z'^3 = -1

for the three pairings {(a,b), (c,d)} of the four variables and the three
possible twists z, z'.  The module holds the statements that turn the observed
counts into a reason, plus the code that checks them against the enumeration.

  * The 45 tritangent planes split as 18 + 27 by the number of zero
    coefficients.  The 18 are {x_i = z x_j}, the *edge* planes, and each of
    them carries the three lines {x_i = z x_j, x_k = z' x_l}: one single
    pairing, all three through the point with x_i = z, x_j = 1 and the other
    two coordinates zero.  So an edge plane is Eckardt in every
    characteristic, with no computation.

  * The 27 with no zero coefficient are the orbit of {x0+x1+x2+x3 = 0} under
    the diagonal maps x_i -> c_i x_i with c_i^3 = 1, a group that preserves F
    and therefore permutes the lines and the tritangent planes.  Their three
    lines do come from the three different pairings.

  * For such a triple, with twists (z, z'), (e, e'), (t, t'), the intersection
    of the first two is [z e' : e' : z' : 1] and the intersection of the first
    and the third is [t : t' z' : z' : 1].  They coincide exactly when
    t = z e' and t' z' = e'.

  * The representative plane {x0+x1+x2+x3 = 0} carries the three lines
    {x_a + x_b = 0, x_c + x_d = 0}, whose twists are all s = -1.  The
    criterion then reads s = s^2, that is s = 1, that is -1 = 1: the plane is
    Eckardt exactly in characteristic 2.

So the dichotomy is not a property of q.  It is the identity 1 = -1, and the
orbit in the second point carries it to all 27 diagonal planes at once.
"""

import itertools

import census
import pg3


PAIRINGS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))


def twist(F, i):
    """The i-th cube root of -1, namely -w^i for a nontrivial cube root w."""
    w = pg3.cube_root_unity(F)
    if w is None:
        raise AssertionError("no nontrivial cube root of unity")
    return F.neg([F.one, w, F.mul(w, w)][i])


def twists_of(F, index):
    """(pairing, z, z') of a line in the closed-form ordering of pg3."""
    return index // 9, twist(F, (index % 9) // 3), twist(F, index % 3)


def check_ordering(F, lines_on):
    """The closed-form ordering, verified on the points of every line."""
    out = []
    for index, line in enumerate(lines_on):
        pairing, z, zz = twists_of(F, index)
        (a, b), (c, d) = PAIRINGS[pairing]
        for p in line:
            assert F.mul(z, p[b]) == p[a], "line %d is not {x_a = z x_b}" % index
            assert F.mul(zz, p[d]) == p[c], "line %d is not {x_c = z' x_d}" % index
        out.append((pairing, z, zz))
    return out


def vertex_ab(F, z, zz, e, ee):
    """The point [z e' : e' : z' : 1] where the first two lines would meet."""
    return pg3.canonical(F, (F.mul(z, ee), ee, zz, F.one))


def vertex_ac(F, z, zz, t, tt):
    """The point [t : t' z' : z' : 1] where the first and third would meet."""
    return pg3.canonical(F, (t, F.mul(tt, zz), zz, F.one))


def criterion_holds(F, first, second, third):
    """t = z e' and t' z' = e' for twists (z,z'), (e,e'), (t,t')."""
    z, zz = first[1], first[2]
    e, ee = second[1], second[2]
    t, tt = third[1], third[2]
    return F.mul(z, ee) == t and F.mul(tt, zz) == ee


def diagonal_orbit(F):
    """The 27 projective covectors whose four coefficients are cube roots of 1."""
    w = pg3.cube_root_unity(F)
    powers = [F.one, w, F.mul(w, w)]
    seen = set()
    for vec in itertools.product(powers, repeat=4):
        seen.add(pg3.canonical(F, vec))
    assert len(seen) == 27, len(seen)
    return sorted(seen)


def edge_planes(F):
    """The 18 covectors of the planes {x_i = z x_j} with z^3 = -1."""
    roots = [twist(F, i) for i in range(3)]
    out = set()
    for i, j in itertools.combinations(range(4), 2):
        for z in roots:
            u = [F.zero] * 4
            u[i] = F.one
            u[j] = F.neg(z)
            out.add(pg3.canonical(F, tuple(u)))
    assert len(out) == 18, len(out)
    return sorted(out)


def _two_planes(F, rows):
    """The line cut out by two plane covectors, as (covector, covector)."""
    return rows


def representative_vertices(F):
    """The three pairwise intersections of the section lines of {1,1,1,1}.

    The plane x0+x1+x2+x3 = 0 meets the surface in the three lines
    {x_a + x_b = 0, x_c + x_d = 0}.  Each line is the intersection of two
    planes, so a vertex is the common point of four plane equations.
    The three coincide exactly when 1 + 1 = 0.
    """
    s = twist(F, 0)
    lines = []
    for (a, b), (c, d) in PAIRINGS:
        first = [F.zero] * 4
        first[a] = F.one
        first[b] = F.one
        second = [F.zero] * 4
        second[c] = F.one
        second[d] = F.one
        lines.append([first, second])
    points = []
    for x, y in ((0, 1), (1, 2), (0, 2)):
        points.append(census.nullspace_one(F, lines[x] + lines[y]))
    return s, points


def solve_two_lines(F, line_x, line_y):
    """The common point of two lines, each given as two plane covectors."""
    return census.nullspace_one(F, list(line_x) + list(line_y))
