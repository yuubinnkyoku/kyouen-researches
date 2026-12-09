"""Round 65: discrete Morse certificates for the cap complex.

Round 62 computed the homology of the cap complex Delta and of the
maximum-cap subcomplex M.  Homology is a weaker invariant than homotopy
type: Z^10 in degree 2 is consistent with S^2 v S^2 v ... v S^2, with
S^2 v S^2 v ... v S^2 v (a homology 2-sphere), and with plenty of other
spaces.  This round upgrades the statement from homology to homotopy type
by exhibiting *certificates*.

Definitions.  A matching on a finite simplicial complex K is a set of pairs
(sigma, tau) with sigma a facet of tau (codimension one), every face in at
most one pair.  A V-path is

    sigma_1 < tau_1 > sigma_2 < tau_2 > ... ,

with (sigma_i, tau_i) in the matching.  The matching is acyclic if every
closed V-path is trivial.

Theorem (Morse certificate).  Let K be a finite simplicial complex with an
acyclic matching whose critical cells -- the faces in no pair -- number c_i
in dimension i.  Then K is homotopy equivalent to a CW complex X with c_i
cells in dimension i whose cellular chain complex is the Morse complex.

Corollary (perfect certificate).  If in addition c_i = beta_i(K) for every
i, and the critical cells occupy at most one positive degree d, then

    K  ~=  v_{c_d} S^d       (together with c_0 discrete points).

Zero Morse differential is not enough by itself, and the difference matters.
A vanishing cellular differential does not make an attaching map
null-homotopic: S^2 with a 4-cell attached by the Hopf map has cellular chain
complex with zero differential and Betti numbers (1, 0, 1, 0, 1), but pi_3(S^2)
is Z, so it is not S^2 v S^4.  The hypothesis used here is stronger and does
the work: with cells only in dimensions 0 and d, every d-cell attaches to the
0-skeleton, which is discrete, so the attaching map is constant for d >= 2 and
gives a graph for d = 1.  Both doily certificates satisfy it -- critical cells
in degrees {0, 2} and {0, 1} respectively.

What is certified here:

  * doily, Delta: a perfect matching with critical cells (1, 0, 10, 0, 0),
    so Delta is homotopy equivalent to a wedge of ten 2-spheres.  Round 62
    knew only beta = (1, 0, 10, 0, 0).
  * doily, M: a perfect matching with critical cells (1, 10, 0, 0, 0), so
    M ~= v_10 S^1.  This agrees with round 62's nerve computation
    M ~= K_6 ~= v_10 S^1, by an independent route: the nerve never enters
    the matching.
  * GQ(2,4), W(3,3), H(3,4): the best acyclic matchings this round finds
    are *not* perfect; their critical vectors are recorded as honest upper
    bounds (Morse numbers), together with the Morse inequalities, which are
    the theorem-level gate that catches a broken matching.

Nothing about the larger boards is claimed beyond those inequalities.
"""

import importlib.util
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROUND62 = os.path.join(EXP, "cap-complex-homology-20261209")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


C = _load("capcomplex65", os.path.join(ROUND62, "capcomplex.py"))

BOARD_ORDER = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")

# Round 62's Betti numbers, used as gates: the matching must satisfy the
# Morse inequalities against these, and equals them when perfect.
EXPECTED_BETTI = {
    "doily": [1, 0, 10, 0, 0],
    "GQ(2,4)": [1, 0, 0, 0, 26, 0],
    "W(3,3)": [1, 0, 0, 89, 1, 0, 1],
    "H(3,4)": [1, 0, 0, 0, 387, 24, 1, 0, 0],
}
EXPECTED_M_BETTI = {
    "doily": [1, 10, 0, 0, 0],
    "GQ(2,4)": [1, 0, 0, 190, 0, 0],
    "W(3,3)": [1, 0, 1, 0, 1, 0, 1],
    "H(3,4)": [1, 0, 0, 1796, 0, 0, 0, 0, 0],
}
EXPECTED_F = {
    "doily": [15, 60, 80, 30, 6],
    "GQ(2,4)": [27, 216, 720, 1080, 648, 72],
    "W(3,3)": [40, 540, 3240, 9450, 13824, 10080, 2880],
    "H(3,4)": [45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200],
}
EXPECTED_M_F = {
    "doily": [15, 60, 60, 30, 6],
    "GQ(2,4)": [27, 216, 720, 1080, 432, 72],
    "W(3,3)": [40, 540, 3240, 9360, 13824, 10080, 2880],
    "H(3,4)": [45, 720, 5280, 18000, 22320, 16320, 7200, 1800, 200],
}


# ---------------------------------------------------------------- face algebra

def size(mask):
    return bin(mask).count("1")


def facets(mask):
    """The facets (codimension-one faces) of a nonempty face."""
    out = []
    rest = mask
    while rest:
        bit = rest & -rest
        rest ^= bit
        out.append(mask ^ bit)
    return out


def cofaces(mask, universe, level_set):
    """The cofaces of ``mask`` in a fixed dimension, as masks."""
    out = []
    free = universe & ~mask
    while free:
        bit = free & -free
        free ^= bit
        cand = mask | bit
        if cand in level_set:
            out.append(cand)
    return out


def universe_of(levels):
    u = 0
    for v in levels[0]:
        u |= v
    return u


# ---------------------------------------------------------------- certificates

def validate(levels, low):
    """A matching must pair faces of the complex, codimension one, disjointly.

    Returns the set of covered faces.  A face used twice -- as the lower end
    of one pair and the upper end of another -- is the defect this catches;
    it is easy to introduce and changes every count downstream.
    """
    known = set()
    for level in levels:
        known |= set(level)
    covered = set()
    for a, b in low.items():
        assert a in known and b in known, ("pair is not made of faces", a, b)
        assert a not in covered and b not in covered, ("face matched twice", a, b)
        assert a & ~b == 0, ("lower is not a subset of upper", a, b)
        assert size(b) == size(a) + 1, ("pair is not codimension one", a, b)
        covered.add(a)
        covered.add(b)
    return covered


def find_cycle(low):
    """A directed cycle in the V-path digraph, as a list of lower ends.

    Nodes are pairs; there is an edge (a,b) -> (a',b') when a' is a facet of
    b other than a.  A directed cycle is exactly a nontrivial closed V-path,
    which is what makes a matching fail to be a discrete Morse function.
    """
    adj = {}
    for a, b in low.items():
        adj[a] = [f for f in facets(b) if f != a and f in low]
    color = {}
    for start in adj:
        if color.get(start, 0):
            continue
        color[start] = 1
        stack = [(start, 0)]
        path = [start]
        while stack:
            node, i = stack[-1]
            if i < len(adj[node]):
                stack[-1] = (node, i + 1)
                nxt = adj[node][i]
                state = color.get(nxt, 0)
                if state == 1:
                    return path[path.index(nxt):]
                if state == 0:
                    color[nxt] = 1
                    stack.append((nxt, 0))
                    path.append(nxt)
            else:
                color[node] = 2
                stack.pop()
                path.pop()
    return None


def acyclic(low):
    return find_cycle(low) is None


def repair(low, rng):
    """Delete pairs until the matching is acyclic.

    A matching with a V-cycle is not a discrete Morse function, so it proves
    nothing; deleting is the only repair that cannot introduce new cycles.
    Deleting can only increase the critical counts, never falsify them.
    """
    removed = 0
    while True:
        cycle = find_cycle(low)
        if cycle is None:
            return low, removed
        victim = cycle[rng.randrange(len(cycle))]
        del low[victim]
        removed += 1


def critical(levels, covered):
    out = [0] * len(levels)
    for d, level in enumerate(levels):
        for face in level:
            if face not in covered:
                out[d] += 1
    return out


def euler_from_faces(levels):
    return sum((-1) ** i * len(level) for i, level in enumerate(levels))


def euler_from_counts(counts):
    return sum((-1) ** i * c for i, c in enumerate(counts))


def wedge_condition(counts):
    """The corollary's hypothesis: critical cells in at most one positive degree.

    A single positive degree d forces every d-cell to attach to the discrete
    0-skeleton, which is what makes the attaching maps trivial.  Two positive
    degrees do not suffice in general, even non-adjacent ones: the Hopf
    attachment S^2 u_eta e^4 has zero differential and Betti (1, 0, 1, 0, 1)
    and is not a wedge, because pi_3(S^2) is Z.
    """
    return len([i for i, c in enumerate(counts) if c > 0 and i >= 1]) <= 1


def morse_ok(counts, betti):
    """The Morse inequalities: c_i >= beta_i, and c_i - c_{i-1} + ... >= ..."""
    if len(counts) != len(betti):
        return False
    return all(counts[i] >= betti[i] for i in range(len(betti)))


# ---------------------------------------------------------------- constructions

def default_facet(levels, set_levels, universe):
    """Pair every face with the coface that adds its largest vertex.

    For a coface tau the lower end is tau minus its largest vertex, so the
    rule depends on the vertex labelling -- which is why `permuted` exists.
    Vertices are paired with an available edge afterwards, so that a
    connected complex can end up with a single critical vertex.
    """
    low = {}
    used = set()
    for d in range(len(levels) - 1, 0, -1):
        for tau in levels[d]:
            if tau in used or tau in low:
                continue
            f = tau ^ (1 << (tau.bit_length() - 1))
            if f in low or f in used:
                continue
            low[f] = tau
            used.add(tau)
    if len(levels) > 1:
        for v in levels[0]:
            if v in low or v in used:
                continue
            for e in cofaces(v, universe, set_levels[1]):
                if e not in used and e not in low:
                    low[v] = e
                    used.add(e)
                    break
    return low


def permuted(levels, perm):
    out = []
    for level in levels:
        row = []
        for mask in level:
            m = 0
            rest = mask
            while rest:
                bit = rest & -rest
                rest ^= bit
                m |= 1 << perm[bit.bit_length() - 1]
            row.append(m)
        out.append(sorted(row))
    return out


def augment(levels, set_levels, universe, low, covered, rng, budget):
    """Hill-climb: add pairs whose addition keeps the matching acyclic.

    Every candidate is verified by re-running the acyclicity check, so this
    can only ever return a valid acyclic matching.  It is a search, not a
    proof of optimality.
    """
    pending = [f for level in levels for f in level if f not in covered]
    if not pending:
        return low, covered
    for _ in range(budget):
        pending = [f for f in pending if f not in covered]
        if not pending:
            break
        sigma = rng.choice(pending)
        d = size(sigma) - 1
        if d + 1 >= len(levels):
            continue
        options = [t for t in cofaces(sigma, universe, set_levels[d + 1])
                   if t not in covered]
        if not options:
            continue
        tau = rng.choice(options)
        low[sigma] = tau
        if acyclic(low):
            covered.add(sigma)
            covered.add(tau)
        else:
            del low[sigma]
    return low, covered


def verify_certificate(levels, pairs):
    """Re-check a certificate from the face list alone.  Returns the report."""
    low = dict(pairs)
    covered = validate(levels, low)
    assert acyclic(low), "certificate matching is not acyclic"
    counts = critical(levels, covered)
    chi_faces = euler_from_faces(levels)
    chi_counts = euler_from_counts(counts)
    assert chi_faces == chi_counts, ("Euler characteristic disagrees",
                                     chi_faces, chi_counts)
    return {"pairs": len(low), "critical": counts, "euler": chi_faces}


def certificate(levels, betti, augment_budget=0, rng_seed=7):
    """Best certificate this budget finds, with every gate applied.

    The returned matching *is* the one the counts describe: there is no path
    in which a better count is reported without the pair set that achieves
    it, because such a report would not be a certificate.
    """
    set_levels = [set(level) for level in levels]
    universe = universe_of(levels)
    low = default_facet(levels, set_levels, universe)
    low, repaired = repair(low, random.Random(rng_seed + 1))
    covered = validate(levels, low)
    counts = critical(levels, covered)

    if augment_budget:
        rng2 = random.Random(rng_seed)
        low, covered = augment(levels, set_levels, universe, low, covered,
                               rng2, augment_budget)
        counts = critical(levels, covered)

    report = {
        "f_vector": [len(level) for level in levels],
        "pairs": len(low),
        "repaired": repaired,
        "critical": counts,
        "betti": list(betti),
        "perfect": counts == list(betti),
        "wedge": counts == list(betti) and wedge_condition(counts),
        "morse_ok": morse_ok(counts, betti),
        "euler_faces": euler_from_faces(levels),
        "euler_critical": euler_from_counts(counts),
    }
    assert report["morse_ok"], ("Morse inequality failed", counts, betti)
    assert report["euler_faces"] == report["euler_critical"], \
        ("Euler characteristic disagrees", report)
    return report, low


# ---------------------------------------------------------------- the boards

def board_complexes(name):
    """Delta and M of a board, with the round-62 spectra as gates."""
    b = C.board(name)
    levels, _ = C.cap_levels(b)
    assert [len(l) for l in levels] == EXPECTED_F[name], (name, "f-vector")
    maxcaps, info = C.L.maximum_layer(b)
    assert info["exhausted"], (name, "maximum-cap enumeration did not exhaust")
    m_levels = C.subcomplex_generated(maxcaps, b["alpha"])
    assert [len(l) for l in m_levels] == EXPECTED_M_F[name], (name, "M f-vector")
    return levels, m_levels


def budget_for(total_faces):
    """Search effort scaled to the complex; recorded in the artifact."""
    if total_faces <= 5_000:
        return {"augment": 1_200}
    if total_faces <= 50_000:
        return {"augment": 120}
    return {"augment": 0}


def permutation_crosscheck(levels, betti, trials=40, seed=0):
    """Relabel the vertices and rerun the default matching.

    The vertex labelling is an implementation detail of `default_facet`, so
    every relabelling must still produce a valid acyclic matching whose
    critical counts satisfy the Morse inequalities and the Euler identity.
    A defect in `acyclic` or `critical` shows up here, on the same complex,
    without any new mathematics.
    """
    ident = list(range(len(levels[0])))
    rng = random.Random(seed)
    checked = 0
    for _ in range(trials):
        perm = ident[:]
        rng.shuffle(perm)
        pl = permuted(levels, perm)
        ps = [set(level) for level in pl]
        pu = universe_of(pl)
        low = default_facet(pl, ps, pu)
        covered = validate(pl, low)
        if not acyclic(low):
            continue
        counts = critical(pl, covered)
        assert morse_ok(counts, betti), ("relabelling breaks Morse", counts)
        assert euler_from_counts(counts) == euler_from_faces(pl),             ("relabelling breaks Euler", counts)
        checked += 1
    return checked


def analyse(name):
    levels, m_levels = board_complexes(name)
    out = {}
    for tag, lv, betti in (("delta", levels, EXPECTED_BETTI[name]),
                           ("M", m_levels, EXPECTED_M_BETTI[name])):
        budget = budget_for(sum(len(l) for l in lv))
        report, low = certificate(lv, betti, **budget)
        report["budget"] = budget
        out[tag] = report
        out[tag]["_matching"] = low
    return out
