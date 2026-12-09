"""Round 66: Morse compression -- the cap complex reduced to a small chain complex.

Round 65 produced acyclic matchings for the cap complex ``Delta`` and for the
maximum-cap subcomplex ``M`` of four quadrangles.  It used them as
*certificates* of a homotopy type.  This round uses the same object as a
*compression device*, which is a different job: an acyclic matching turns a
simplicial chain complex with tens of thousands of generators into a CW chain
complex whose generators are the critical cells, and the two have the same
homology over every coefficient ring.

Two facts make the compression exact and cheap.

  * The Morse boundary is a sum over signed V-paths, which in general is a sum
    over exponentially many objects.  Acyclicity is exactly what rules that
    out: the V-path digraph is a DAG, so the total weight of signed V-paths
    from a cell to each critical target obeys a linear recurrence and one
    reverse-topological sweep evaluates every generator.  Path enumeration is
    never needed.
  * The result is small.  On the doily, 191 faces compress to 11 cells; the
    matrices that carry all of its topology have at most 10 rows.

The point of the exercise is *integral* homology.  Round 62 computed Betti
numbers over F_2, and F_2 Betti numbers are not integral homology:

    beta_i(F_p) = beta_i(Z) + t_i(p) + t_{i-1}(p),

where ``t_i(p)`` counts the summands of H_i whose order is divisible by p.  A Z/2 in H_2 and a
Z/2 in H_1 are therefore indistinguishable from F_2 ranks alone, and F_2
ranks can be strictly larger than the integral ones.  Recomputing ranks on
the *compressed* complex is cheap, so the ambiguity is resolvable on every
board where the compressed matrix fits, and it does on all eight complexes at
five primes.

The integral ranks are computed by exact fraction elimination, on every row,
including both H(3,4) rows: the largest block is 5,310 x 2,334 and takes 46 s.
So the integral Betti numbers do not rely on any prime.  The modular ranks are
a separate cross-check, and their agreement with the integral ones is what
rules out p-torsion at the primes tested.

Honest limit, stated once here and repeated in the artifact: agreement at
p in {2,3,5,7,11} does not *exclude* torsion at a prime outside that set.
"""

import importlib.util
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROUND65 = os.path.join(EXP, "cap-complex-morse-20261210")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M65 = _load("morse65_for66", os.path.join(ROUND65, "morse.py"))

BOARD_ORDER = M65.BOARD_ORDER

# Round 65's recorded critical vectors, used as the gate that this round is
# compressing the same matching round 65 certified.
EXPECTED_CRITICAL = {
    ("doily", "delta"): [1, 0, 10, 0, 0],
    ("doily", "M"): [1, 10, 0, 0, 0],
    ("GQ(2,4)", "delta"): [1, 2, 12, 12, 28, 0],
    ("GQ(2,4)", "M"): [1, 1, 7, 196, 0, 0],
    ("W(3,3)", "delta"): [1, 0, 43, 297, 405, 354, 116],
    ("W(3,3)", "M"): [1, 0, 48, 205, 396, 359, 123],
    ("H(3,4)", "delta"): [1, 31, 422, 2334, 5310, 4144, 1141, 0, 0],
    ("H(3,4)", "M"): [1, 31, 474, 3281, 1527, 582, 97, 0, 0],
}

# Round 62's F_2 Betti numbers (K1900), used only as a cross-check.
EXPECTED_BETTI_F2 = {
    ("doily", "delta"): [1, 0, 10, 0, 0],
    ("doily", "M"): [1, 10, 0, 0, 0],
    ("GQ(2,4)", "delta"): [1, 0, 0, 0, 26, 0],
    ("GQ(2,4)", "M"): [1, 0, 0, 190, 0, 0],
    ("W(3,3)", "delta"): [1, 0, 0, 89, 1, 0, 1],
    ("W(3,3)", "M"): [1, 0, 1, 0, 1, 0, 1],
    ("H(3,4)", "delta"): [1, 0, 0, 0, 387, 24, 1, 0, 0],
    ("H(3,4)", "M"): [1, 0, 0, 1796, 0, 0, 0, 0, 0],
}

# ---------------------------------------------------------------- face algebra

def facets(mask):
    return M65.facets(mask)


def size(mask):
    return M65.size(mask)


def incidence(f, x):
    """The simplicial incidence number [f : x], for f a facet of x.

    With vertices ordered by bit position, the boundary of x is
    sum_j (-1)^j (x minus its j-th vertex), so the sign is the parity of the
    number of vertices of x below the omitted one.

    Both a downward step and a matched step need this sign.  A matched pair
    `(f, low[f])` is a bijection, so no *sum* is taken over it -- but the
    incidence number `[f:low[f]]` is +-1 and enters the Morse differential as a
    sign; dropping it is the naive reading that fails `d^2 = 0`.  See
    `path_weights`.
    """
    assert f & ~x == 0 and size(x) == size(f) + 1, (f, x)
    omitted = x ^ f
    below = x & (omitted - 1)
    return -1 if bin(below).count("1") % 2 else 1


def covered_of(low):
    out = set()
    for a, b in low.items():
        out.add(a)
        out.add(b)
    return out


def critical_faces(levels, low):
    """Critical faces by dimension: the faces in no pair."""
    covered = covered_of(low)
    return [sorted(f for f in level if f not in covered) for level in levels]


# ---------------------------------------------------------------- Morse boundary

def path_weights(levels, low, p):
    """Signed V-path totals from every p-cell to every critical (p-1)-cell.

    Returns ``{x: {b: coefficient}}`` for all p-cells ``x``.  Zero
    coefficients are pruned, so an empty dict means the signed V-path weights
    cancel, not that there were no V-paths.

    The recurrence is

        w(x) = sum over facets f of x with f != pair(x)
                 [f : x] * ( 1 at f     if f is critical
                             w(low[f])  if f is a lower end
                             0          otherwise )
                 * (-1) * [f : low[f]]   in the second case only

    The third case is not an omission: a facet that is the *upper* end of a
    pair is matched downwards, so no V-path leaves x through it and it is not
    critical either.

    The sign is not a convention to be guessed.  Cancelling a pair (f, tau)
    is a Schur complement: every other coface y of f has its column replaced
    by  col(y) - ([f:y]/[f:tau]) col(tau),  so the step multiplier is
    -[f:y][f:tau].  A plausible misreading -- "the product of the incidences
    along a V-path" taken to mean the downward incidences only -- gives a
    matrix with the right shape, but it does *not* square to zero and its ranks
    are wrong on five of the six small rows.  It is right only on the doily
    `Delta`, where every differential vanishes.  That is what happened in this
    round: the doily `Delta` could not catch it, and GQ(2,4) did.

    The dependency w(x) -> w(low[f]) stays inside dimension p, and it is
    acyclic exactly when the matching is: a closed V-path is precisely a
    directed cycle of that digraph, up to relabelling by ``low``.  A cycle
    raises here, because such a matching is not a discrete Morse function and
    compresses nothing.

    Note what this recurrence cannot produce: every key it writes is either a
    critical face or comes from another cell's already-computed weights, so the
    result is supported on critical faces *by construction*.  That is an
    invariant of the code, not a check on the mathematics, and the artifact
    records it under that name.
    """
    assert 0 < p < len(levels), p
    lowinv = {b: a for a, b in low.items()}
    crit_below = set(critical_faces(levels, low)[p - 1])

    succ = {}
    direct = {}
    for x in levels[p]:
        own = lowinv.get(x)
        down = []
        hits = {}
        for f in facets(x):
            if f == own:
                continue
            if f in low:
                down.append(low[f])
            elif f in crit_below:
                s = incidence(f, x)
                hits[f] = hits.get(f, 0) + s
        succ[x] = down
        direct[x] = {k: v for k, v in hits.items() if v}

    order = _topological_order(succ, set(levels[p]))
    memo = {}
    for x in order:  # dependencies first
        own = lowinv.get(x)
        acc = dict(direct[x])
        for f in facets(x):
            if f == own or f not in low:
                continue
            # Schur-complement step for the pair (f, low[f]).
            mult = -incidence(f, x) * incidence(f, low[f])
            for b, c in memo[low[f]].items():
                acc[b] = acc.get(b, 0) + mult * c
        memo[x] = {k: v for k, v in acc.items() if v}
    return memo


def _topological_order(succ, live):
    """Cells ordered so that every dependency of x precedes x.

    ``succ[x]`` lists the cells x depends on, so the edge direction is
    dependent -> dependency and the usual Kahn sweep has to run on the
    reversed graph.  Running it on ``succ`` directly produces the reverse
    order, which then fails at the first lookup; that was a real bug here.
    """
    deps = {x: [y for y in succ[x] if y in live] for x in live}
    indeg = {x: len(deps[x]) for x in live}
    rev = {x: [] for x in live}
    for x in live:
        for y in deps[x]:
            rev[y].append(x)
    ready = [x for x in live if indeg[x] == 0]
    out = []
    while ready:
        x = ready.pop()
        out.append(x)
        for y in rev[x]:
            indeg[y] -= 1
            if indeg[y] == 0:
                ready.append(y)
    if len(out) != len(live):
        raise AssertionError("closed V-path: the matching is not a Morse function")
    return out


def boundary_matrices(levels, low):
    """The Morse differential: ``out[p][x][b]`` for critical x of dim p, b of dim p-1.

    Acyclicity is checked globally, once, before any dimension is touched.
    Checking it only inside ``path_weights`` is not enough: a dimension with
    an empty critical set is skipped there, so a matching that is cyclic but
    has no critical cells in the affected dimension would compress silently to
    zero.
    """
    if M65.find_cycle(low) is not None:
        raise AssertionError("closed V-path: the matching is not a Morse function")
    crit = critical_faces(levels, low)
    out = [dict() for _ in levels]
    for p in range(1, len(levels)):
        if not crit[p] or not crit[p - 1]:
            for x in crit[p]:
                out[p][x] = {}
            continue
        w = path_weights(levels, low, p)
        for x in crit[p]:
            out[p][x] = {b: c for b, c in w[x].items() if c}
    return out, crit


def check_d_squared_zero(boundary, crit):
    """d^2 = 0 on the compressed complex, in every degree.

    A necessary condition for the Morse complex to be a chain complex.  A
    failure means the sign convention is wrong, so this is a real gate and not
    a formality.

    It detects *spurious* entries only.  A complex whose compressed
    differential is identically zero passes whatever the sign convention, so
    pair this with the ranks; ``nnz`` is recorded next to the result in the
    artifact for exactly that reason.
    """
    worst = 0
    for p in range(1, len(boundary)):
        if not crit[p]:
            continue
        for x, row in boundary[p].items():
            acc = {}
            for b, c in row.items():
                for a, c2 in boundary[p - 1].get(b, {}).items():
                    acc[a] = acc.get(a, 0) + c * c2
            bad = {k: v for k, v in acc.items() if v}
            if bad:
                worst = max(worst, max(abs(v) for v in bad.values()))
    return worst


# ---------------------------------------------------------------- linear algebra

def rank_mod_two(columns):
    """Rank over F_2 of integer columns packed into Python ints."""
    basis = {}
    rank = 0
    for col in columns:
        v = 0
        for r, c in col.items():
            if c & 1:
                v |= 1 << r
        while v:
            r = v.bit_length() - 1
            if r in basis:
                v ^= basis[r]
            else:
                basis[r] = v
                rank += 1
                break
    return rank


def rank_mod_p(columns, p):
    """Rank over F_p by sparse Gauss elimination; columns are {row: coeff}."""
    pivots = {}
    rank = 0
    for col in columns:
        v = {r: c % p for r, c in col.items() if c % p}
        while v:
            r = min(v)
            if r in pivots:
                factor = v[r]  # the pivot is normalised to 1
                for rr, cc in pivots[r].items():
                    nv = (v.get(rr, 0) - factor * cc) % p
                    if nv:
                        v[rr] = nv
                    else:
                        v.pop(rr, None)
            else:
                inv = pow(v[r], p - 2, p)
                v = {rr: (cc * inv) % p for rr, cc in v.items()}
                v = {rr: cc for rr, cc in v.items() if cc}
                pivots[r] = v
                rank += 1
                break
    return rank


def rank_over_q(columns):
    """Exact rank over Q by fraction Gauss elimination (sparse, small matrices)."""
    pivots = {}
    rank = 0
    for col in columns:
        v = {r: Fraction(c) for r, c in col.items() if c}
        while v:
            r = min(v)
            if r in pivots:
                factor = v[r]  # the pivot is normalised to 1
                for rr, cc in pivots[r].items():
                    nv = v.get(rr, 0) - factor * cc
                    if nv:
                        v[rr] = nv
                    else:
                        v.pop(rr, None)
            else:
                inv = 1 / v[r]
                v = {rr: cc * inv for rr, cc in v.items()}
                pivots[r] = v
                rank += 1
                break
    return rank


def betti_from_ranks(counts, ranks):
    """beta_i = c_i - rank d_i - rank d_{i+1}; ``ranks[i]`` is the rank of d_i."""
    n = len(counts)
    r = list(ranks) + [0] * (n + 2 - len(ranks))
    return [counts[i] - r[i] - r[i + 1] for i in range(n)]


def torsion_ranks(diff):
    """Solve d_i = t_i + t_{i-1} for the p-torsion ranks t_i.

    ``diff`` is beta_i(F_p) - beta_i(Z).  With t_{-1} = 0 the recurrence is
    triangular from below, and t_i >= 0 is a consistency condition: a negative
    entry means the integral Betti numbers were guessed wrongly.
    """
    t = []
    prev = 0
    for d in diff:
        cur = d - prev
        t.append(cur)
        prev = cur
    return t
