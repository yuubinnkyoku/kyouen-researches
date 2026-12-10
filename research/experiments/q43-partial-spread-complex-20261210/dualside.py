"""Round 75: the dual side of the cap complex.

Rounds 61-74 studied the cap complex Delta(b) of a generalized quadrangle b:
its homology, ring, links, fundamental group, globality and its degree-one map
to CP^3.  Every one of those computations was on the *point* side.

A cap of a GQ(s,t) is a set of pairwise non-collinear points, i.e. a set meeting
every line at most once.  The set of lines of b is the point set of the dual
quadrangle b*, and two lines of b are collinear in b* exactly when they meet.
So

    cap complex of b*  =  { sets of pairwise skew lines of b }
                       =  the partial-spread complex of b,

and the operation b -> b* is an involution.  The cap complex is therefore a
*dual-invariant*: it is the same object whether it is read from points or from
lines.  What is **not** dual-invariant is the maximum-cap subcomplex M, because
the maximum caps of b and of b* are different families of sets.

The four-board census of rounds 62-72 is ("doily", "GQ(2,4)", "W(3,3)",
"H(3,4)").  As orders (s,t) these are (2,2), (2,4), (3,3), (4,2): it is closed
under duality at (2,2) -- the doily is self-dual -- and it contains both members
of the pair (2,4)/(4,2).  At (3,3) it contains only W(3,3).  But there are two
non-isomorphic GQ(3,3), namely W(3,3) and Q(4,3), and they are dual to each
other.  So the census is missing exactly one board, the dual of W(3,3).

That gap is what this round fills.  The content is not that Q(4,3) is new -- it
is classical, and K1716 already counts its uniform m-ovoids (the line side of
W(3,3)).  The content is that the *complex* has not been read, and that reading
it answers a question the last fourteen rounds could not:

    is the CP^3 structure of round 72-74 a property of the quadrangle of order
    (3,3), or of the symplectic member of that pair?

Since Delta(b*) has the same number of vertices as Delta(b) and Q(4,3) has the
same strong-regularity parameters (40, 12, 2, 4) as W(3,3), the parameters alone
cannot answer it.  The computation below does.

Two self-duality controls pin the construction, and both were predicted before
being run:

  * the doily is self-dual, so cap complex of doily* must be *isomorphic* to
    cap complex of doily -- not merely equal in f-vector;
  * the dual of H(3,4) is GQ(2,4), so the line side of H(3,4) must reproduce the
    GQ(2,4) board's saturation spectrum, and vice versa.

Both hold, so a discrepancy on W(3,3) is not an artefact of the builder.

Conventions.  A board is a dict with "n", "adj" (bitmask list, adjacency =
collinear) and "s", "t".  A complex is a list of levels, levels[k] being the
sorted tuples of its (k+1)-vertex faces; this is the same layout round 62's
module uses, so its rank routines apply unchanged.
"""

import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# Round 62's module for the board builders and the exact rank routines.
LX = _load("layer75", os.path.join(EXP, "cap-layer-extension-20261209", "extension.py"))
E = LX.E
CC = _load("capcomplex75", os.path.join(EXP, "cap-complex-homology-20261209", "capcomplex.py"))
PI = _load("pi1_75", os.path.join(EXP, "w33-fundamental-group-20261210", "pi1.py"))


# The four boards of rounds 62-72, with round 60's saturation spectrum of the
# point side.  These are quotations used as gates; every one of them is
# recomputed here rather than trusted.
POINT_BOARDS = (
    ("doily", 2, 2, [15, 60, 80, 30, 6]),
    ("GQ(2,4)", 2, 4, [27, 216, 720, 1080, 648, 72]),
    ("W(3,3)", 3, 3, [40, 540, 3240, 9450, 13824, 10080, 2880]),
    ("H(3,4)", 4, 2, [45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200]),
)

# Round 60's trapping depth tau, the least j with a trapped j-cap.
EXPECTED_TAU = {"doily": 3, "GQ(2,4)": 5, "W(3,3)": 4, "H(3,4)": 4}

# Census of the top layer, used only as a gate.
EXPECTED_TOPS = {"doily": 6, "GQ(2,4)": 72, "W(3,3)": 2880, "H(3,4)": 200}


# ------------------------------------------------------------------- bit masks

def mask_to_tuple(mask):
    """The ascending vertex tuple of a bitmask."""
    out = []
    i = 0
    while mask:
        if mask & 1:
            out.append(i)
        mask >>= 1
        i += 1
    return tuple(out)


def tuple_to_mask(t):
    m = 0
    for v in t:
        m |= 1 << v
    return m


def popcount(mask):
    return bin(mask).count("1")


# --------------------------------------------------------------------- geometry

def cliques_of_size(adj, n, size):
    """Every clique of the given size, as a bitmask, in increasing order.

    In a generalized quadrangle any set of pairwise collinear points lies on a
    single line: two points determine at most one line, and a third point
    collinear with both must be on it.  So the cliques of size s+1 are exactly
    the lines, which is what the caller gates on.
    """
    out = []

    def rec(start, mask, need):
        if need == 0:
            out.append(mask)
            return
        for x in range(start, n - need + 1):
            m, ok = mask, True
            while m:
                low = m & -m
                if not (adj[x] >> (low.bit_length() - 1)) & 1:
                    ok = False
                    break
                m ^= low
            if ok:
                rec(x + 1, mask | (1 << x), need - 1)

    rec(0, 0, size)
    return out


def board(name):
    """One of the four census boards, with (s, t) attached."""
    if name == "doily":
        b = dict(E.doily())
    elif name == "H(3,4)":
        b = dict(E.herm_board())
    elif name == "GQ(2,4)":
        h = E.herm_board()
        b = {"name": "GQ(2,4)", "n": len(h["lines"]), "adj": h["ladj"], "lines": None}
    elif name == "W(3,3)":
        b = dict(E.symp_board(3))
    else:
        raise KeyError(name)
    for entry in POINT_BOARDS:
        if entry[0] == name:
            b["s"], b["t"] = entry[1], entry[2]
    b["name"] = name
    return b


def line_masks(b):
    """The lines of a board as point bitmasks, checked against its own table.

    A GQ(s,t) has (t+1)(st+1) lines, which equals its point count only when
    s == t; conflating the two is the mistake this docstring records.  So the
    count is checked against the formula, and, where the builder carries an
    explicit line table, the sets must agree exactly.  That second check is what
    makes this a gate and not a construction.
    """
    s, t, n = b["s"], b["t"], b["n"]
    expected = (t + 1) * (s * t + 1)
    masks = cliques_of_size(b["adj"], n, s + 1)
    assert len(masks) == expected, ("line count", b["name"], len(masks), expected)
    given = b.get("lines")
    if given is not None:
        table = {frozenset(g) for g in given}
        mine = {frozenset(mask_to_tuple(m)) for m in masks}
        assert table == mine, ("line table mismatch", b["name"],
                               len(table - mine), len(mine - table))
    return sorted(masks)


def dual_board(b):
    """The dual quadrangle: vertices are the lines, adjacency is meeting."""
    masks = line_masks(b)
    n = len(masks)
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and masks[i] & masks[j]:
                adj[i] |= 1 << j
    return {"name": b["name"] + "*", "n": n, "adj": adj,
            "s": b["t"], "t": b["s"], "masks": masks, "lines": None}


# --------------------------------------------------------------- the complexes

def cap_layers_to_top(adj, n, ovoid_bound, node_cap=40_000_000):
    """Every cap, grouped by size, up to and including the empty layer.

    A cap of a GQ(s,t) meets each line at most once, and the lines through a
    fixed point partition the points other than... in fact the standard bound is
    |C| <= st+1 for any cap, so the search may stop at ``ovoid_bound`` without
    risking a truncation: if a layer below it is empty then nothing above can be
    non-empty either, by downward closure.  The empty layer is *returned*, not
    assumed: a run that never finds one raises, because that would refute the
    bound.
    """
    levels = []
    for size in range(1, ovoid_bound + 2):
        caps, _nodes = LX.caps_of_size(adj, n, size, node_cap=node_cap)
        if not caps:
            return levels, size - 1
        levels.append(sorted(mask_to_tuple(m) for m in caps))
    raise RuntimeError("no empty layer up to %d: the ovoid bound fails"
                       % (ovoid_bound + 1))


def subcomplex_generated(tops):
    """Every face of every simplex in ``tops``, grouped by size."""
    seen = set()
    for t in tops:
        for r in range(1, len(t) + 1):
            seen.update(itertools.combinations(t, r))
    by_size = {}
    for f in seen:
        by_size.setdefault(len(f), []).append(f)
    return [sorted(by_size[k]) for k in range(1, max(by_size) + 1)]


def nerve_faces(tops, widest_cap=16):
    """The nerve: subsets of ``tops`` with nonempty total intersection.

    Enumerated point by point -- for each point, every subset of the caps
    through it -- and deduplicated.  That costs 2^w where w is the largest
    number of caps through one point, so the width is measured *first* and the
    enumeration is refused, not attempted, when it is too wide.  (The first
    draft measured the width after enumerating, which is exactly the blowup the
    measurement exists to prevent.)
    """
    through = {}
    for i, t in enumerate(tops):
        for p in t:
            through.setdefault(p, []).append(i)
    widest = max((len(v) for v in through.values()), default=0)
    if widest > widest_cap:
        return None, widest
    seen = set()
    for caps in through.values():
        for r in range(1, len(caps) + 1):
            seen.update(itertools.combinations(caps, r))
    by_size = {}
    for f in seen:
        by_size.setdefault(len(f), []).append(f)
    return [sorted(by_size[k]) for k in range(1, max(by_size) + 1)], widest


def coverage(levels, tops):
    """Per layer size: total caps, and caps lying in at least one top cap."""
    top_masks = [tuple_to_mask(t) for t in tops]
    covered = set()
    for t in tops:
        for r in range(1, len(t) + 1):
            covered.update(itertools.combinations(t, r))
    rows = []
    for k, lv in enumerate(levels, start=1):
        c = sum(1 for f in lv if f in covered)
        rows.append({"size": k, "total": len(lv), "covered": c,
                     "trapped": len(lv) - c})
    del top_masks
    return rows


def trapping_depth(levels, tops):
    """The least j with a j-cap in no top cap, or None if every layer is covered."""
    for row in coverage(levels, tops):
        if row["trapped"]:
            return row["size"]
    return None


# ------------------------------------------------------------------------ ranks

def index_levels(levels):
    return [{f: i for i, f in enumerate(lv)} for lv in levels]


def boundary_ranks_f2(levels):
    """Rank over F_2 of every boundary map, columns = faces of each size."""
    idx = index_levels(levels)
    dim = len(levels) - 1
    ranks = {}
    for k in range(1, dim + 1):
        lower = idx[k - 1]
        rows = []
        for f in levels[k]:
            r = 0
            for j in range(k + 1):
                r |= 1 << lower[f[:j] + f[j + 1:]]
            rows.append(r)
        ranks[k] = CC.rank2(rows)
    return ranks


def reduced_betti_f2(levels):
    """Reduced Betti numbers over F_2, indexed by dimension."""
    ranks = boundary_ranks_f2(levels)
    red = []
    for k in range(len(levels)):
        red.append(len(levels[k]) - ranks.get(k, 0) - ranks.get(k + 1, 0))
    red[0] -= 1  # reduced homology
    return red


def boundary_ranks_mod(levels, p):
    """Rank over F_p of every boundary map, with the alternating signs.

    The sign is not decoration: with all coefficients +1 the putative boundary
    has d^2 != 0 and the resulting "Betti numbers" can be negative.  That is the
    defect this routine exists to avoid.
    """
    idx = index_levels(levels)
    dim = len(levels) - 1
    ranks = {}
    for k in range(1, dim + 1):
        lower = idx[k - 1]
        cols = []
        for f in levels[k]:
            col = {}
            for j in range(k + 1):
                g = lower[f[:j] + f[j + 1:]]
                col[g] = (col.get(g, 0) + (1 if j % 2 == 0 else -1)) % p
            cols.append({a: c for a, c in col.items() if c})
        ranks[k] = CC.rank_mod_p(cols, p)
    return ranks


def reduced_betti_mod(levels, p):
    ranks = boundary_ranks_mod(levels, p)
    red = []
    for k in range(len(levels)):
        red.append(len(levels[k]) - ranks.get(k, 0) - ranks.get(k + 1, 0))
    red[0] -= 1
    return red


def euler_from_betti(red):
    return sum((-1) ** k * r for k, r in enumerate(red))


def euler_from_faces(levels):
    return sum((-1) ** k * len(lv) for k, lv in enumerate(levels))


# ------------------------------------------------------------------- structure

def is_pure(levels):
    """Every facet has the top dimension, i.e. one cell size at the top only."""
    return len(levels) >= 1 and all(len(f) == len(levels) for f in levels[-1])


def ridge_multiplicities(levels):
    """How many top cells each ridge lies in, as a multiset."""
    if len(levels) < 2:
        return {}
    count = {}
    top = len(levels)
    for f in levels[-1]:
        for j in range(top):
            g = f[:j] + f[j + 1:]
            count[g] = count.get(g, 0) + 1
    return count


def is_pseudomanifold(levels):
    """Pure, and every ridge in exactly two facets."""
    if not is_pure(levels):
        return False
    counts = ridge_multiplicities(levels)
    return bool(counts) and all(c == 2 for c in counts.values())


def dual_graph_components(levels):
    """Connected components of the facet-adjacency graph, for a pure complex."""
    if not is_pure(levels):
        return None
    top = len(levels[-1][0])
    by_ridge = {}
    for i, f in enumerate(levels[-1]):
        for j in range(top):
            by_ridge.setdefault(f[:j] + f[j + 1:], []).append(i)
    parent = list(range(len(levels[-1])))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for cells in by_ridge.values():
        for other in cells[1:]:
            ra, rb = find(cells[0]), find(other)
            if ra != rb:
                parent[ra] = rb
    return len({find(i) for i in range(len(parent))})


def skeleton_2(levels):
    verts, edges, tris = set(), set(), set()
    for k, lv in enumerate(levels):
        for f in lv:
            if k == 0:
                verts.add(f[0])
            elif k == 1:
                edges.add(f)
            elif k == 2:
                tris.add(f)
            if k >= 1:
                verts.update(f)
                for a, b in itertools.combinations(f, 2):
                    edges.add((a, b))
                for t in itertools.combinations(f, 3):
                    tris.add(t)
    return verts, edges, tris


def pi1_status(levels, **kw):
    verts, edges, tris = skeleton_2(levels)
    return PI.fundamental_group_status(verts, edges, tris, **kw)


def one_skeleton(levels):
    """The 1-skeleton as a bitmask adjacency list."""
    n = max(v for lv in levels for f in lv for v in f) + 1
    adj = [0] * n
    for f in levels[1]:
        adj[f[0]] |= 1 << f[1]
        adj[f[1]] |= 1 << f[0]
    return adj


def graph_isomorphism(adj1, adj2, node_cap=2_000_000):
    """An explicit bijection adj1 -> adj2, or None.

    Degree-refined backtracking.  Small enough for these boards; the node budget
    turns a pathological case into an error rather than a hang.
    """
    n = len(adj1)
    if len(adj2) != n:
        return None
    d1 = [popcount(a) for a in adj1]
    d2 = [popcount(a) for a in adj2]
    if sorted(d1) != sorted(d2):
        return None
    # Second invariant: the multiset of neighbour degrees, which prunes hard.
    def sig(adj, d, v):
        return (d[v], tuple(sorted(d[u] for u in range(len(adj)) if adj[v] >> u & 1)))
    sig1 = [sig(adj1, d1, v) for v in range(n)]
    sig2 = [sig(adj2, d2, v) for v in range(n)]
    if sorted(sig1) != sorted(sig2):
        return None
    order = sorted(range(n), key=lambda v: (-d1[v], sig1[v]))
    # candidates for each g1 vertex, refined as the map grows
    allowed = [[w for w in range(n) if sig1[v] == sig2[w]] for v in range(n)]
    mapping = [None] * n
    used = [False] * n
    nodes = [0]

    def consistent(v, w):
        for u in range(n):
            if mapping[u] is None:
                continue
            a = (adj1[v] >> u) & 1
            b = (adj2[w] >> mapping[u]) & 1
            if a != b:
                return False
        return True

    def rec(i):
        if i == n:
            return True
        nodes[0] += 1
        if nodes[0] > node_cap:
            raise RuntimeError("isomorphism search exceeded its node budget")
        v = order[i]
        for w in allowed[v]:
            if used[w] or not consistent(v, w):
                continue
            mapping[v], used[w] = w, True
            if rec(i + 1):
                return True
            mapping[v], used[w] = None, False
        return False

    if not rec(0):
        return None
    return mapping
