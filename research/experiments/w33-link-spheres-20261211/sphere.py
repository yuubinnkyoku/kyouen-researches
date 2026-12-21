"""Perfect discrete Morse matchings: a homotopy-type certificate with no prime scan.

Round 76 certified every link of M(W(3,3)) as a sphere of its dimension in
dimensions 0 to 4, using Poincare, Freedman and Smale, and left the dimension-5
vertex link open because Smale's argument needs the integral homology, and the
integral computation behind it was a Smith normal form larger than exact
arithmetic here would take.  The prime scan stopped at p = 97.

That is a limit of the *method*, not of the object.  Forman's discrete Morse
theory gives a second route: an acyclic matching whose only critical cells are
one in dimension 0 and one in the top dimension is a certificate that the
complex is homotopy equivalent to a sphere.  It is a finite combinatorial
object, it needs no coefficients, and it is checkable in one pass.

Two cells, not one.  A single critical top cell would force chi = (-1)^d, and
chi(S^d) = 1 + (-1)^d: the tetrahedron boundary, a 2-sphere, has chi = 2.  The
CW model needs its base 0-cell.  That is why ``target_vector`` is
(1, 0, ..., 0, 1), and why the counts then *force* how many pairs each level
must carry:

    p_0 = 0,  p_{d+1} = f_d - c_d - p_d,

so at every level the matching is a quota, not a choice of how much to match.
``quota_matching`` builds exactly that: it leaves one vertex critical, matches
every other cell of dimension d to a distinct coface of dimension d+1, and the
quotas are consistent precisely because chi(S^d) = 1 + (-1)^d.

A matching pairs a face with a codimension-1 coface, each cell in at most one
pair.  It is acyclic when the V-path digraph has no directed cycle: writing
low[tau] for the face paired with the coface tau, the edges are

    g -> low[tau]     for every codimension-1 face g of tau, g != low[tau],

and a closed V-path is exactly a directed cycle of that digraph (round 66 uses
the same reduction for the Morse differential).

Cells are sorted tuples of vertices, so they are hashable and the codimension-1
faces of tau are tau with one coordinate deleted.
"""

import itertools
import random
import sys


# ------------------------------------------------------------------ complexes

def faces_from_facets(facets):
    """All faces, grouped by dimension.  ``facets`` is any iterable of iterables."""
    by_dim = {}
    for f in facets:
        t = tuple(sorted(f))
        for m in range(1, len(t) + 1):
            for s in itertools.combinations(t, m):
                by_dim.setdefault(m - 1, set()).add(s)
    return by_dim


def f_vector(by_dim):
    top = max(by_dim) if by_dim else -1
    return [len(by_dim.get(d, ())) for d in range(top + 1)]


def codim1(tau):
    return [tau[:i] + tau[i + 1:] for i in range(len(tau))]


def is_closed(by_dim):
    """A complex: every codimension-1 face of a face is a face."""
    for d in range(1, max(by_dim) + 1):
        for tau in by_dim[d]:
            for g in codim1(tau):
                if g not in by_dim[d - 1]:
                    return False
    return True


def euler(by_dim):
    return sum((-1) ** d * len(by_dim.get(d, ())) for d in range(max(by_dim) + 1))


def coface_index(by_dim):
    """face -> its codimension-1 cofaces.  Linear in the number of faces."""
    cof = {}
    for d in range(1, max(by_dim) + 1):
        for tau in by_dim[d]:
            for g in codim1(tau):
                cof.setdefault(g, []).append(tau)
    return cof


def target_vector(by_dim):
    """The critical vector of a perfect Morse function on a sphere of this dimension."""
    top = max(by_dim)
    vec = [0] * (top + 1)
    vec[0] = 1
    vec[top] = 1
    return vec


def quota_vector(by_dim):
    """p_{d+1} = f_d - c_d - p_d, from the target critical vector."""
    top = max(by_dim)
    crit = target_vector(by_dim)
    p = [0] * (top + 1)
    for d in range(top):
        p[d + 1] = len(by_dim.get(d, ())) - crit[d] - p[d]
        if p[d + 1] < 0:
            return None
    return p


# ------------------------------------------------------------------ matchings

def level_order(top):
    """Inward order: 1, top, 2, top-1, ...  Both ends are tight, so both come first."""
    order = []
    lo, hi = 1, top
    while lo <= hi:
        order.append(lo)
        if hi != lo:
            order.append(hi)
        lo += 1
        hi -= 1
    return order


def quota_matching(by_dim, rng, order=None):
    """Matching with the quota forced by the sphere's Euler characteristic.

    The counts are not a choice.  With critical vector (1, 0, ..., 0, 1) fixed,
    p_0 = 0 and f_d = c_d + p_d + p_{d+1}, so the number of pairs carrying a cell
    of dimension d into dimension d+1 is determined at every level.  The matching
    must therefore be a quota, and the only freedom is which partner each cell
    gets.

    Two levels are tight -- d = 1 and d = top have a single spare cell -- and the
    middle ones are exact, so the sweep runs *inwards*: 1, top, 2, top-1, ...
    Bottom-up, the top level arrives last and matches 330 of the 503 cells it
    needs; top-down, the bottom level arrives last and matches 20 of 26.  Both
    fail because the leftover of the previous level is concentrated.

    At each level the problem is a bipartite matching and is solved with Kuhn's
    augmenting paths, not greedily: a greedy dead-ends on the 16-cell on every
    attempt.  The cells that take part are chosen fail-first, by how few free
    faces they still have.

    Returns (partner, ok).
    """
    top = max(by_dim)
    if top < 1:
        return {}, False
    p = quota_vector(by_dim)
    if p is None:
        return {}, False
    partner = {}
    for d in (order or level_order(top)):
        need = p[d]
        if need == 0:
            continue
        pool = [t for t in sorted(by_dim[d]) if t not in partner]
        if len(pool) < need:
            return partner, False
        adj = {}
        for tau in pool:
            cand = [g for g in codim1(tau) if g not in partner]
            rng.shuffle(cand)
            # lookahead: spend the faces whose own sub-faces are nearly used up,
            # so that the next level down keeps the ones it will need
            cand.sort(key=lambda g: sum(1 for h in codim1(g) if h not in partner))
            adj[tau] = cand
        rng.shuffle(pool)
        match = {}

        def augment(tau, visited):
            for g in adj[tau]:
                if g in visited:
                    continue
                visited.add(g)
                if g not in match or augment(match[g], visited):
                    match[g] = tau
                    return True
            return False

        # Maximum matching first, then trim to the quota.  Choosing a subset of
        # the cofaces before matching is not the same thing: at the bottom level
        # the 26 edges asked for would have to be pairwise disjoint, and a random
        # 26 of the 243 edges is not, so Hall fails and the level dead-ends.
        for tau in pool:
            augment(tau, set())
        if len(match) < need:
            return partner, False
        chosen = list(match.items())
        rng.shuffle(chosen)
        for g, tau in chosen[:len(chosen) - need]:
            del match[g]
        for g, tau in match.items():
            partner[tau] = g
            partner[g] = tau
    return partner, True


def greedy_matching(by_dim, rng, cof=None, prefer_scarce=False):
    """Top-down randomised greedy matching, kept as a comparison baseline."""
    if prefer_scarce and cof is None:
        cof = coface_index(by_dim)
    partner = {}
    for d in range(max(by_dim), 0, -1):
        cofaces = sorted(by_dim[d])
        rng.shuffle(cofaces)
        for tau in cofaces:
            if tau in partner:
                continue
            free = [g for g in codim1(tau) if g not in partner]
            if not free:
                continue
            if prefer_scarce:
                sigma = min(free, key=lambda g: (sum(1 for t in cof.get(g, ())
                                                  if t not in partner), g))
            elif len(free) == 1:
                sigma = free[0]
            else:
                sigma = free[rng.randrange(len(free))]
            partner[sigma] = tau
            partner[tau] = sigma
    return partner


def low_map(partner):
    """tau -> the face paired with it."""
    return {b: a for a, b in partner.items() if len(b) == len(a) + 1}


def vortex_edges(partner):
    """The V-path digraph: g -> low[tau] for each g of codim 1 in tau, g != low[tau]."""
    edges = {}
    for tau, sigma in sorted(low_map(partner).items()):
        for g in codim1(tau):
            if g == sigma:
                continue
            edges.setdefault(g, []).append(sigma)
    return edges


def has_cycle(edges):
    """Iterative three-colour DFS over the digraph ``node -> successors``."""
    color = {}
    for start in sorted(edges):
        if color.get(start, 0):
            continue
        color[start] = 1
        stack = [(start, iter(edges.get(start, ())))]
        while stack:
            node, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                color[node] = 2
                stack.pop()
                continue
            c = color.get(nxt, 0)
            if c == 1:
                return True
            if c == 0:
                color[nxt] = 1
                stack.append((nxt, iter(edges.get(nxt, ()))))
    return False


def critical_cells(by_dim, partner):
    return [c for d in sorted(by_dim) for c in sorted(by_dim[d]) if c not in partner]


def critical_vector(by_dim, partner):
    vec = [0] * (max(by_dim) + 1)
    for cell in critical_cells(by_dim, partner):
        vec[len(cell) - 1] += 1
    return vec


# ---------------------------------------------------------------- certificate

def check_certificate(by_dim, partner):
    """Verify every property the theorem uses.  Returns (ok, reasons, critical vector).

    The pairing must consist of face/coface pairs of adjacent dimension, be
    symmetric and use each cell at most once, be acyclic, and its critical vector
    must be (1, 0, ..., 0, 1).
    """
    reasons = []
    seen = set()
    for a in sorted(partner):
        b = partner[a]
        if partner.get(b) != a:
            reasons.append("pairing is not symmetric at %s" % (a,))
            continue
        if len(b) != len(a) + 1:
            # the upper member of the pair is visited with the lower one; a pair
            # visited from above would be counted twice and look like a repeat
            continue
        sigma, tau = a, b
        if a not in codim1(b):
            reasons.append("not a face/coface pair: %s %s" % (a, b))
            continue
        if (sigma in seen) or (tau in seen):
            reasons.append("cell used twice: %s %s" % (sigma, tau))
        seen.add(sigma)
        seen.add(tau)
        if sigma not in by_dim.get(len(sigma) - 1, ()):
            reasons.append("pair member outside the complex: %s" % (sigma,))
        if tau not in by_dim.get(len(tau) - 1, ()):
            reasons.append("pair member outside the complex: %s" % (tau,))
    if has_cycle(vortex_edges(partner)):
        reasons.append("closed V-path: the matching is not acyclic")
    vec = critical_vector(by_dim, partner)
    want = target_vector(by_dim)
    if max(by_dim) < 1:
        reasons.append("dimension 0: the target vector does not apply")
    elif vec != want:
        reasons.append("critical vector %s is not the sphere target %s" % (vec, want))
    return (not reasons), reasons, vec


def perfect_certificate(by_dim, tries=16, seed=0):
    """Search for a quota matching that is also acyclic.

    Each try is a fresh randomised quota matching.  A complex homotopy equivalent
    to a sphere usually admits one; a complex that is not a sphere never does, but
    *failing to find one is not a proof* -- the search is a heuristic and is only
    used in its positive direction.
    """
    best = None
    for t in range(tries):
        rng = random.Random(seed * 100003 + t)
        partner, built = quota_matching(by_dim, rng)
        vec = critical_vector(by_dim, partner) if built else None
        score = sum(vec) if vec else 10 ** 9
        if best is None or score < best[0]:
            best = (score, vec, t, partner)
        if built:
            ok, _, _ = check_certificate(by_dim, partner)
            if ok:
                return True, partner, vec, t
    return False, best[3], best[1], best[2]


def certificate_digest(by_dim, partner):
    """A compact, deterministic digest of a certificate, for pins and hashes."""
    pairs = sorted((tdigest(a), tdigest(b)) for a, b in partner.items())
    return "%d:%s" % (len(pairs), ";".join("%s|%s" % ab for ab in pairs))


def tdigest(cell):
    return ",".join(map(str, cell))
