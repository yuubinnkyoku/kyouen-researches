"""Round 115: the geometric fixed set of a cap complex is again a cap complex.

Every earlier round measured ``Delta``, ``M`` or the *invariant chain complex*
``C^H`` (one free generator per live orbit, ``K2112``).  The last of those is an
algebraic object: a subcomplex of ``C_*(Delta)`` cut out by the condition that a
chain be fixed.  It is *not* the fixed point set of the action on the space
``|Delta|``, and the corpus has never looked at the latter.

This round does.  The starting observation is that the two differ completely:

    ``Delta`` is a flag complex on the points, so a simplex is a set of points
    with no collinear pair -- a cap.  Let ``G`` act simplicially.  A point of
    ``|Delta|`` in the interior of a simplex ``sigma`` is fixed by ``G`` exactly
    when it is the barycentre of a set of ``G``-orbits of vertices of ``sigma``;
    the fixed points inside ``|sigma|`` therefore form the simplex on the orbits
    of ``sigma``, of dimension ``#orbits(sigma) - 1``.  Two invariant simplices
    with the same orbit set give the same point set, and ``sigma ^ tau`` is
    invariant with orbit set ``S ^ T``, so the cells glue simplicially:

        |Delta|^G  =  the complex whose simplices are the sets ``S`` of point
                      orbits with ``union S`` a cap.

So the fixed set is the cap complex *of the orbit space* -- again a flag complex,
and in particular again a cap complex.  Three consequences carry the round.

1. **It is not the cap complex of the fixed points.**  An orbit of size > 1 can
   be a cap, so ``|Delta|^G`` can be nonempty when the action is fixed point
   free, and it can be empty when there are fixed points.  Both happen here: on
   ``W(3,3)`` the Sylow 2 has 8 fixed points and an *empty* fixed complex, while
   an involution with *no* fixed point has an 11-vertex one.

2. **The corpus has been computing this Euler characteristic all along.**
   ``signed_orbit_sum`` (``capchar``) sums ``(-1)^#orbits`` over the invariant
   caps, and ``psi = -F``.  Since the invariant caps are exactly the cells of
   ``|Delta|^G`` with ``dim = #orbits - 1``,

        psi(g) = chi(|Delta|^g),

   identically -- not the Hopf trace, but a topological Euler characteristic.
   It is gated here against two independent routes (the DP, and a brute-force
   signed Hopf sum over every cap of ``Delta``).

3. **Lefschetz gives a free congruence.**  For ``g`` of ``p``-power order the
   eigenvalues of ``g`` on ``H_k(Delta;Q)`` are ``p``-power roots of unity, so
   ``tr(g|H_k) = rank H_k`` modulo ``p``; and the Hopf trace formula says the
   signed fixed simplex sum *is* ``chi(|Delta|^g)`` because
   ``sgn(g|sigma) = (-1)^(|sigma| - #orbits)`` cancels ``(-1)^(|sigma| - 1)``.
   Hence

        chi(|Delta|^g)  ==  chi(Delta)  (mod p)      for |g| a power of p.

   The left side is a complex of a few dozen vertices; the right side needs the
   whole cap complex.  On the four boards and every element type this pins
   ``chi(Delta)`` modulo 2, 3 and 5, and it is the first check of the published
   Euler characteristics that does not rerun the boundary matrices.

Everything here is exact integer arithmetic.  The board, the group and the
published values come from earlier rounds; only the fixed complex is new.
"""

import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


LK = _load("links115", os.path.join(EXP, "w3q-link-locality-20261216", "links.py"))
C = LK.C
T = _load("transfer115", os.path.join(EXP, "w3q-transfer-lattice-20261211", "transfer.py"))
SP = _load("sandpile115", os.path.join(EXP, "w3q-sandpile-20261216", "sandpile.py"))

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
# Published chi(Delta), from K1900 (which reads them off the F_2 Betti vectors).
PUBLISHED_CHI = {"doily": 11, "GQ(2,4)": 27, "W(3,3)": -86, "H(3,4)": 365}
PUBLISHED_ALPHA = {"doily": 5, "GQ(2,4)": 6, "W(3,3)": 7, "H(3,4)": 9}
# The fixed complex is computed exactly; the homology is skipped above this size.
HOMOLOGY_FACE_LIMIT = int(os.environ.get("FIXED_HOMOLOGY_LIMIT", "600"))

_BOARD_CACHE = {}


# ------------------------------------------------------------------ group basics
def identity(n):
    return tuple(range(n))


def compose(p, q):
    """``p`` after ``q``."""
    return tuple(p[q[i]] for i in range(len(q)))


def inverse(p):
    out = [0] * len(p)
    for i, value in enumerate(p):
        out[value] = i
    return tuple(out)


def power(g, k):
    out = identity(len(g))
    for _ in range(k):
        out = compose(out, g)
    return out


def element_order(g):
    return T.element_order(g)


def board(name):
    """``(n, adj, alpha, elements)`` for a board, cached (the unitary boards are slow)."""
    if name not in _BOARD_CACHE:
        data = C.board(name)
        group = C.board_group(name)
        _BOARD_CACHE[name] = {
            "n": data["n"],
            "adj": data["adj"],
            "alpha": data.get("alpha", PUBLISHED_ALPHA[name]),
            "elements": group["elements"],
            "label": group["label"],
        }
    return _BOARD_CACHE[name]


def mask_of(points):
    out = 0
    for p in points:
        out |= 1 << p
    return out


def apply(perm, mask):
    out, m = 0, mask
    while m:
        low = m & -m
        out |= 1 << perm[low.bit_length() - 1]
        m ^= low
    return out


def is_cap(mask, adj):
    """No two distinct points of ``mask`` are collinear."""
    m = mask
    while m:
        low = m & -m
        u = low.bit_length() - 1
        if adj[u] & mask & ~low:
            return False
        m ^= low
    return True


def subgroup_orbits(elements, n):
    """The orbits of the group generated by ``elements``, as sorted lists."""
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for g in elements:
        for i in range(n):
            a, b = find(i), find(g[i])
            if a != b:
                parent[a] = b
    buckets = {}
    for i in range(n):
        buckets.setdefault(find(i), []).append(i)
    return sorted(buckets.values(), key=lambda orb: orb[0])


def signature(g, n):
    """``(sorted orbit sizes, number of fixed points)`` -- the cheap type of an element."""
    seen = [False] * n
    sizes = []
    for i in range(n):
        if seen[i]:
            continue
        size, j = 0, i
        while not seen[j]:
            seen[j] = True
            j = g[j]
            size += 1
        sizes.append(size)
    return tuple(sorted(sizes, reverse=True)), sizes.count(1)


def cycle_sign(g, mask):
    """``(-1)^(|sigma| - #orbits)``, the sign of ``g`` acting on the simplex ``mask``.

    ``mask`` must be invariant: the walk below toggles every point of each orbit, so
    a non-invariant mask would be re-entered forever.  The guard is what turns that
    into an error instead of a hang (mutation 15 of `mutate.py` found it).
    """
    if apply(g, mask) != mask:
        raise ValueError("cycle_sign needs a g-invariant mask")
    size, orbits = 0, 0
    m = mask
    while m:
        low = m & -m
        start = low.bit_length() - 1
        orbits += 1
        j = start
        while True:
            size += 1
            m ^= 1 << j
            j = g[j]
            if j == start:
                break
    return -1 if (size - orbits) % 2 else 1


# ------------------------------------------------------- the geometric fixed set
def orbit_graph(orbits, adj):
    """The orbit space as a graph: vertices are *cap* orbits, edges join compatible pairs.

    ``orbits`` is a partition of the points.  An orbit generates a cell of the
    fixed set exactly when it is itself a cap (the barycentre of a non-cap orbit
    is not a point of ``|Delta|``), and two cap orbits span an edge exactly when
    their union is a cap.  Enumerating cliques then gives every cell, because a
    set of orbits spans a simplex iff its union is a cap.
    """
    caps = [i for i, orb in enumerate(orbits) if is_cap(mask_of(orb), adj)]
    masks = [mask_of(orbits[i]) for i in caps]
    onbr = [0] * len(orbits)
    for a, i in enumerate(caps):
        for b, j in enumerate(caps):
            if i == j:
                continue
            ok = True
            m = masks[a]
            while m:
                low = m & -m
                u = low.bit_length() - 1
                if adj[u] & masks[b] & ~low:
                    ok = False
                    break
                m ^= low
            if ok:
                onbr[i] |= 1 << j
    vertex_mask = 0
    for i in caps:
        vertex_mask |= 1 << i
    return caps, onbr, vertex_mask


def fixed_complex(orbits, adj):
    """Faces of ``|Delta|^G`` grouped by dimension, for a subgroup with these orbits."""
    caps, onbr, vertex_mask = orbit_graph(orbits, adj)
    if not caps:
        return [], caps
    levels = LK.group_by_size(LK.all_cliques(vertex_mask, onbr))
    return levels, caps


def fvector(levels):
    """``f_k`` = number of ``k``-faces.  ``group_by_size`` starts at the 1-faces."""
    return [len(level) for level in levels]


def euler(fv):
    return sum(-value if k % 2 else value for k, value in enumerate(fv))


def dimension(fv):
    return len(fv) - 1


# ------------------------------------------------------------------------ homology
def rank_mod_p(columns, p, n_rows):
    """Rank over ``F_p`` of a matrix given as sparse columns ``{row: value}``."""
    pivots = {}
    rank = 0
    for column in columns:
        v = {r: c % p for r, c in column.items() if c % p}
        while v:
            lead = min(v)
            hit = pivots.get(lead)
            if hit is None:
                scale = pow(v[lead], -1, p)
                v = {r: (c * scale) % p for r, c in v.items()}
                pivots[lead] = v
                rank += 1
                break
            factor = v[lead]
            row = hit
            for r, c in row.items():
                value = (v.get(r, 0) - factor * c) % p
                if value:
                    v[r] = value
                elif r in v:
                    del v[r]
    return rank


def boundary_columns(levels, k):
    """``d_k : C_k -> C_{k-1}`` as sparse columns ``{row: entry}``."""
    lower = {mask: index for index, mask in enumerate(levels[k - 1])}
    columns = []
    for face in levels[k]:
        vertices = LK.bits(face)
        column = {}
        for position, vertex in enumerate(vertices):
            facet = face & ~(1 << vertex)
            row = lower[facet]
            column[row] = column.get(row, 0) + (-1 if position % 2 else 1)
        columns.append(column)
    return columns


def betti_mod_p(levels, p):
    """``[dim H_k(X; F_p)]`` for a simplicial complex."""
    if not levels:
        return []
    ranks = {}
    for k in range(1, len(levels)):
        columns = boundary_columns(levels, k)
        ranks[k] = rank_mod_p(columns, p, len(levels[k - 1]))
    out = []
    for k in range(len(levels)):
        above = ranks.get(k + 1, 0)
        out.append(len(levels[k]) - ranks.get(k, 0) - above if k else len(levels[k]) - above)
    return out


def betti_exact(levels):
    """Integral homology via the corpus path (checks ``d^2 = 0`` as it goes)."""
    return LK.homology(levels, "fixed", True)


# ------------------------------------------------- the two independent chi routes
def psi_corpus(g, adj, n):
    """``psi(g) = -F(g)`` from the corpus: the DP over the quotient graph."""
    return C.psi_from_signed(C.signed_orbit_sum(g, adj, n))


_CAPS_CACHE = {}


def all_caps(adj, n):
    """Every cap of the board, enumerated once per process."""
    key = (id(adj), n)
    if key not in _CAPS_CACHE:
        _CAPS_CACHE[key] = [mask for mask in
                            LK.all_cliques((1 << n) - 1, LK.noncollinear(adj, n)) if mask]
    return _CAPS_CACHE[key]


def lefschetz_bruteforce(g, adj, n):
    """``sum over invariant caps of (-1)^(|sigma|-1) sgn(g|sigma)``, by listing every cap.

    Deliberately naive: it walks the whole list of caps of ``Delta`` and only
    tests invariance, so it shares nothing with ``fixed_complex`` beyond the
    board.  The first test -- that the cap contain the whole orbit of its lowest
    point -- is a necessary condition for invariance and rejects almost every
    cap in one step; the exact test follows.
    """
    orbits = subgroup_orbits([g], n)
    which = {}
    for index, orb in enumerate(orbits):
        for point in orb:
            which[point] = index
    orbit_mask = [mask_of(orb) for orb in orbits]
    total = 0
    for mask in all_caps(adj, n):
        low = mask & -mask
        whole = orbit_mask[which[low.bit_length() - 1]]
        if mask & whole != whole:
            continue
        if apply(g, mask) != mask:
            continue
        dim = mask.bit_count() - 1
        total += (-1) ** dim * cycle_sign(g, mask)
    return total


# ------------------------------------------------------------------ element types
def order_from_cycle_type(g, n):
    """``lcm`` of the orbit sizes: the element order, without composing powers."""
    order = 1
    for size in signature(g, n)[0]:
        a, b = order, size
        while b:
            a, b = b, a % b
        order = order // a * size
    return order


def conjugacy_class(g, gens, n):
    """The class of ``g`` under conjugation, by BFS with the given generators."""
    start = tuple(g)
    seen = {start}
    stack = [start]
    inverses = [inverse(s) for s in gens]
    while stack:
        x = stack.pop()
        for s, inv in zip(gens, inverses):
            y = compose(compose(s, x), inv)
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def conjugacy_classes(perm_list, gens, n):
    """Partition ``perm_list`` (closed under conjugation) into conjugacy classes."""
    remaining = set(perm_list)
    out = []
    while remaining:
        g = min(remaining)
        cls = conjugacy_class(g, gens, n) & remaining
        out.append(sorted(cls))
        remaining -= cls
    return out


def sylow(elements, n, p):
    return T.sylow_subgroup(elements, n, p)


# --------------------------------------------------------------------- graph iso
def graph_isomorphic(left, right):
    """Backtracking isomorphism test for two neighbour-mask graphs of the same order."""
    n = len(left)
    if len(right) != n:
        return False

    def degree(nbr):
        return [bin(nbr[x]).count("1") for x in range(n)]

    dl, dr = degree(left), degree(right)
    order = sorted(range(n), key=lambda v: -dl[v])
    mapping = {}
    used = set()

    def extend(position):
        if position == len(order):
            return True
        u = order[position]
        for v in range(n):
            if v in used or dr[v] != dl[u]:
                continue
            ok = True
            for w, image in mapping.items():
                if bool((left[u] >> w) & 1) != bool((right[v] >> image) & 1):
                    ok = False
                    break
            if not ok:
                continue
            mapping[u] = v
            used.add(v)
            if extend(position + 1):
                return True
            del mapping[u]
            used.discard(v)
        return False

    return extend(0)
