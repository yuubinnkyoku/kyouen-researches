"""Round 119: complexes whose facets meet pairwise in at most one vertex.

``Lambda(G)``, the collinearity complex of a generalized quadrangle, has the lines as its
facets, and two lines meet in at most one point.  That single observation decides the shape
of its homology.

Two halves, and they need different arguments.

*Nothing above degree one.*  Facets meeting pairwise in at most one vertex is the same as
saying every edge lies in at most one facet.  A face of degree ``d >= 2`` contains an edge,
so it too lies in at most one facet; hence ``C_d = sum over facets F of C_d(F)`` and the
boundary ``d_d`` is block diagonal for ``d >= 2``.  Each block is the boundary of a single
simplex, so ``H_d = sum over F of H_d(F) = 0``.  That is ``unique_membership`` below.

*``H_1`` is free.*  ``C_0`` is shared between facets, so the block argument stops one degree
short.  Order the facets instead: a new facet meets the earlier union in a set of vertices
that is *discrete* -- two of its points joined by an edge of the earlier union would put that
edge inside another facet, and the two facets would then share two vertices.  Mayer-Vietoris
for such a gluing adds only a free summand to ``H_1``, and van Kampen turns the same step into
``X`` being homotopy equivalent to a graph.  That is ``gluing_profile`` below, and it is what
allows the rank ``b_1 = sum (r_i - 1)`` to be read off directly.

What does *not* work, and is recorded because it is the first thing one tries: the claim that
distinct ``d``-faces have disjoint ``(d-1)``-faces.  Inside one facet, distinct faces share
faces freely, so the claim fails as soon as a facet has four vertices -- see ``naive_support``
and the ``solid3`` control, where ``ker d_2`` is ``Z``.

Nor does ``X`` collapse to its 1-skeleton: three triangles in a cycle have ``b_1 = 1`` while
their 1-skeleton has ``b_1 = 4``.  The conclusion is homotopy equivalence to *some* graph.

Attribution: folklore.  Corollary of the good-cover (Borsuk-Leray) nerve theorem plus
Mayer-Vietoris gluing; nearest explicit published special case, Goyal-Shukla-Singh on clique
complexes of line graphs (arXiv:2009.12130); Adamaszek shows flagness alone does not prevent
torsion, so linearity is doing the work; ``b_1 = s^2 t^2`` is Euler characteristic together
with Tits' chamber count.  Nothing here is claimed as new.
"""

import importlib.util
import itertools
import os
import random
import sys

EXP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

COL = None
LK = None
INT = None


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


COL = _load("collinearity119", os.path.join(EXP, "w3q-collinearity-complex-20261216",
                                            "collinearity.py"))
LK = COL.LK
INT = _load("integral119", os.path.join(EXP, "w3q-coinvariant-integral-20261211",
                                        "integral.py"))

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)", "W(3,4)")
# Round 116 computed these by Smith normal form.  They are gates, never inputs.
PUBLISHED_B1 = {"doily": 16, "GQ(2,4)": 64, "W(3,3)": 81, "H(3,4)": 64, "W(3,4)": 256}
# Round 116 reached this board's collapse by search (594 of 747 faces removed).  The
# criterion has to reproduce it without a search.
SEARCH_BOARD = "H(3,4)"


# ---------------------------------------------------------------------------- face helpers
def _bits(mask):
    out = []
    while mask:
        low = mask & -mask
        out.append(low.bit_length() - 1)
        mask ^= low
    return out


def _top(levels):
    """The largest vertex label anywhere, not only among the top-dimensional faces.

    Reading it off the top level only is a silent error: a facet can extend to a vertex
    that no top-dimensional face uses, and then ``facets`` declares it maximal.
    """
    best = -1
    for level in levels:
        for face in level:
            best = max(best, face.bit_length() - 1)
    return best


def facets(levels):
    """Faces contained in no larger face."""
    top = _top(levels)
    out = []
    for k in range(len(levels)):
        above = set(levels[k + 1]) if k + 1 < len(levels) else set()
        for face in levels[k]:
            if any(face | (1 << v) in above for v in range(top + 1)):
                continue
            out.append(face)
    return sorted(out)


def facet_profile(facets):
    """The defect of the hypothesis: how large a two-facet intersection gets."""
    worst, pairs, witness = 0, 0, None
    histogram = {}
    for i in range(len(facets)):
        left = facets[i]
        for j in range(i + 1, len(facets)):
            shared = (left & facets[j]).bit_count()
            histogram[shared] = histogram.get(shared, 0) + 1
            if shared >= 2:
                pairs += 1
            if shared > worst:
                worst, witness = shared, (i, j)
    return {"facets": len(facets), "max_intersection": worst,
            "histogram": {str(k): v for k, v in sorted(histogram.items())},
            "pairs_sharing_two_or_more": pairs, "witness": witness, "linear": worst <= 1}


def unique_membership(levels, facet_list, lowest=2):
    """How many facets contain each face of degree ``>= lowest``.

    One everywhere is the hypothesis the block decomposition consumes: it makes ``C_d`` a
    direct sum over facets and ``d_d`` block diagonal, so ``H_d`` for ``d >= 2`` is a sum of
    the homology of single simplices, which vanishes.
    """
    out = {}
    for k in range(lowest, len(levels)):
        worst = 0
        offenders = 0
        for face in levels[k]:
            count = sum(1 for facet in facet_list if face & ~facet == 0)
            worst = max(worst, count)
            offenders += count > 1
        out[k] = {"faces": len(levels[k]), "max_containing": worst,
                  "faces_in_two_or_more": offenders}
    return out


def ker_rank(levels, degree):
    """``rank ker d_degree``: nonzero witnesses the failure of the naive support claim."""
    chain = LK.boundary_chain(levels)
    if degree >= len(chain) or chain[degree] is None:
        return len(levels[degree]) if degree < len(levels) else 0
    kernel = INT.kernel_basis(chain[degree])
    return len(kernel[0]) if kernel else 0


def skeleton_b1(levels):
    """``b_1`` of the 1-skeleton: the comparison a collapse claim would have to survive."""
    if not levels:
        return 0
    vertices, edges = len(levels[0]), len(levels[1]) if len(levels) > 1 else 0
    parent = list(range(vertices))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for face in (levels[1] if len(levels) > 1 else []):
        endpoints = _bits(face)
        a, b = find(endpoints[0]), find(endpoints[1])
        if a != b:
            parent[a] = b
    components = len({find(v) for v in range(vertices)})
    return edges - vertices + components


def naive_support(levels, lowest=2):
    """Does every pair of distinct ``k``-faces have disjoint ``(k-1)``-faces?

    Recorded because it is the chain-level shortcut a reader reaches for first, and it is
    *not* what the theorem uses.  It fails as soon as one facet has four vertices: inside a
    facet, distinct faces share faces freely.  Where it does hold it implies the boundary
    ``d_k`` has independent, primitive, disjointly supported columns, but it is strictly
    stronger than what the theorem needs.
    """
    out = {}
    for k in range(lowest, len(levels)):
        seen, clash = {}, None
        for face in levels[k]:
            for sub in _submasks(face, k):
                if sub in seen:
                    clash = [seen[sub], face]
                    break
                seen[sub] = face
            if clash:
                break
        out[k] = {"faces": len(levels[k]), "distinct_supports": len(seen),
                  "disjoint": clash is None, "clash": clash}
    return out


def _submasks(face, size):
    vertices = _bits(face)
    out = []
    for keep in itertools.combinations(vertices, size):
        mask = 0
        for v in keep:
            mask |= 1 << v
        out.append(mask)
    return out


# ------------------------------------------------------------------ the gluing induction
def gluing_profile(facet_list):
    """Walk the facets, recording what each one meets.

    ``steps[i]`` is ``r_i``, the number of vertices of facet ``i`` already present, and
    ``discrete[i]`` is the hypothesis check: no two of those vertices are joined by an edge
    of the earlier union.  An edge of the earlier union lies in an earlier facet, and two
    shared vertices in one earlier facet would violate the hypothesis, so this is exactly
    where the proof consumes it.
    """
    covered = 0
    steps, discrete = [], []
    for index, face in enumerate(facet_list):
        shared = face & covered
        points = _bits(shared)
        ok = True
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                pair = (1 << points[i]) | (1 << points[j])
                if any(pair & ~earlier == 0 for earlier in facet_list[:index]):
                    ok = False
        steps.append(len(points))
        discrete.append(ok)
        covered |= face
    tail = steps[1:]
    # Each step adds (1 - r_i) to the Euler characteristic, so b_1 = b_0 - chi with
    # b_1 = sum (r_i - 1) + (b_0 - 1).  The component count cannot be read off the steps: a
    # later facet may join two earlier components, so it is measured on the whole list.
    components = _components(facet_list)
    return {"steps": steps, "discrete": discrete,
            "b1": sum(step - 1 for step in tail) + (components - 1),
            "components": components,
            "all_discrete": all(discrete)}


def levi(facet_list):
    """The Levi (incidence) graph of a linear space: points and lines as vertices."""
    points = set()
    for face in facet_list:
        points |= set(_bits(face))
    edges = sum(face.bit_count() for face in facet_list)
    return {"vertices": len(points) + len(facet_list), "edges": edges,
            "b1": edges - (len(points) + len(facet_list)) + _components(facet_list),
            "chi": len(points) + len(facet_list) - edges}


def _components(facet_list):
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for index, face in enumerate(facet_list):
        for vertex in _bits(face):
            a, b = find(("f", index)), find(("p", vertex))
            if a != b:
                parent[a] = b
    return len({find(node) for node in parent}) if parent else 0


# ------------------------------------------------------------------------ integral homology
def homology(levels):
    """``[[degree, free rank, invariant factors > 1]]`` of ``H_*(X; Z)``."""
    chain = LK.boundary_chain(levels)
    rows = []
    for k in range(len(levels)):
        below = chain[k] if 0 < k < len(chain) else None
        kernel = INT.kernel_basis(below) if below is not None else INT.identity(len(levels[k]))
        width = len(kernel[0]) if kernel else 0
        above = chain[k + 1] if k + 1 < len(chain) else INT.zero(len(levels[k]), 0)
        if width == 0:
            if any(any(row) for row in above):
                raise AssertionError("d^2 != 0: an image outside the kernel")
            free, torsion = 0, []
        else:
            x = INT.solve(kernel, above)
            s, _u, _v = INT.smith(x)
            free = width - INT.rank_from_smith(s)
            torsion = [value for value in INT.diagonal(s) if value > 1]
        rows.append([k, free, torsion])
    return rows


def euler(levels):
    return sum((-1) ** k * len(level) for k, level in enumerate(levels))


def generated(facet_list):
    """The complex that is the union of the given facets."""
    return LK.generated_complex(list(facet_list))


# ------------------------------------------------------------------------------- the boards
def collinearity_board(name):
    data = COL.board(name)
    adjacency, n, s = data["adj"], data["n"], data["s"]
    lines = COL.lines_of(adjacency, n, s)
    return {"name": name, "s": s, "t": data["t"], "n": n, "lines": lines,
            "levels": LK.clique_complex((1 << n) - 1, adjacency)}


def cap_board(name):
    data = COL.board(name)
    adjacency, n = data["adj"], data["n"]
    complement = [((1 << n) - 1) & ~adjacency[u] & ~(1 << u) for u in range(n)]
    return {"name": name, "s": data["s"], "t": data["t"], "n": n,
            "levels": LK.clique_complex((1 << n) - 1, complement)}


def family_board(q):
    """``Lambda(W(3,q))`` at the facet level only.

    The criterion, the gluing rank and the Levi count all read the lines and nothing else, so
    the 102,400 faces of ``W(3,7)`` never have to be enumerated.  ``q`` must be prime; ``q = 4``
    is covered by the corpus board, built in ``F_4``.
    """
    data = COL.symplectic_board(q)
    points = 0
    for line in data["lines"]:
        points |= line
    return {"name": "W(3,%d)" % q, "s": data["s"], "t": data["t"], "n": data["n"],
            "lines": list(data["lines"]), "points": points.bit_count()}


def random_linear(n, size_lo, size_hi, rng, tries=400):
    """A random facet list on ``n`` points with every pairwise intersection at most one."""
    facet_list = []
    for _ in range(tries):
        size = rng.randint(size_lo, size_hi)
        if size > n:
            continue
        mask = 0
        for v in rng.sample(range(n), size):
            mask |= 1 << v
        if all((mask & other).bit_count() <= 1 for other in facet_list):
            facet_list.append(mask)
    return facet_list


SEED = 20261216


def sample(size=60, n_lo=5, n_hi=9, seed=SEED):
    rng = random.Random(seed)
    out = []
    for _ in range(size):
        n = rng.randint(n_lo, n_hi)
        out.append(random_linear(n, 2, 4, rng))
    return out
