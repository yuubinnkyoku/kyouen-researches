"""The smallest saturated partial ovoid of W(3,q).

Rounds 50-52 asked how LARGE a saturated (maximal) partial ovoid can be: that
is mu(q), the partial-ovoid number, which K1824 settled at q = 2,3,5 and left
open at q = 7.  This module asks the opposite question: how SMALL can a
saturated partial ovoid be?  The invariant is the independent domination
number i(G) of the collinearity graph, i.e. the minimum size of a maximal cap.

Two facts are proved in the accompanying knowledge item and checked here.

Lemma 1 (counting).  A maximal cap C of W(3,q) satisfies |N(C)| = v - |C|
with v = (q+1)(q^2+1), while |N(C)| <= |C| q (q+1).  Hence |C| >= q + 1.

Lemma 2 (profile).  Inclusion-exclusion over the neighbourhoods of a maximal
cap gives, with n_t = #{points outside C adjacent to exactly t members},

    sum_t n_t            = v - k
    sum_t t n_t          = k q (q+1)
    sum_t C(t,2) n_t     = (q+1) C(k,2)

and t <= q+1 because the q+1 lines through a point meet a cap in at most one
point each.  For k = q+1 the last two equations force every n_t with t < q+1
to vanish, so n_{q+1} = q+1.

Theorem.  A maximal cap of size q+1 spans a 2-dimensional subspace, and it is
non-degenerate there because C is a cap; conversely the q+1 points of any
non-degenerate 2-space form a maximal cap.  So the minimum is exactly q+1, it
is attained exactly q^2(q^2+1) times, and the extremal objects pair up as
C <-> C^perp.

Everything is bitset code over the point list of geom.py.  The tests in
test_sat.py calibrate every search routine against brute force on random
graphs, because an unpruned or mis-pruned exact search is indistinguishable
from a proof.
"""

from itertools import combinations

import geom


# ---------------------------------------------------------------- basic bits


def adj_bits(adj, mask):
    """Union of the neighbourhoods of the members of mask."""
    out = 0
    m = mask
    while m:
        low = m & -m
        out |= adj[low.bit_length() - 1]
        m ^= low
    return out


def closed_bits(adj, mask):
    """Union of the closed neighbourhoods (a point covers itself)."""
    return adj_bits(adj, mask) | mask


def is_cap(adj, mask):
    m = mask
    while m:
        low = m & -m
        i = low.bit_length() - 1
        if adj[i] & (mask ^ low):
            return False
        m ^= low
    return True


def is_maximal(adj, n, mask):
    """A cap is maximal iff every point outside it sees a member."""
    return closed_bits(adj, mask) == (1 << n) - 1


def profile(adj, n, mask):
    """n_t = number of points outside mask adjacent to exactly t members."""
    counts = [0] * (n + 1)
    outside = ((1 << n) - 1) ^ mask
    m = outside
    while m:
        low = m & -m
        i = low.bit_length() - 1
        counts[bin(adj[i] & mask).count("1")] += 1
        m ^= low
    return counts


# ---------------------------------------------------------------- enumeration


def caps_of_size(adj, n, k):
    """All caps of size exactly k, as a list of masks (increasing vertex order).

    The running `closed` is the union of the closed neighbourhoods of the
    members; a vertex may be added exactly when it lies outside it.
    """
    out = []

    def rec(mask, closed, start):
        if mask.bit_count() == k:
            out.append(mask)
            return
        for v in range(start, n):
            if not (closed >> v) & 1:
                rec(mask | (1 << v), closed | adj[v] | (1 << v), v + 1)

    rec(0, 0, 0)
    return out


def all_caps(adj, n, max_size=None):
    """Every cap, grouped by size.  Only for small boards (v <= 40)."""
    out = {}

    def rec(mask, closed, start):
        out.setdefault(mask.bit_count(), []).append(mask)
        if max_size is not None and mask.bit_count() >= max_size:
            return
        for v in range(start, n):
            if not (closed >> v) & 1:
                rec(mask | (1 << v), closed | adj[v] | (1 << v), v + 1)

    rec(0, 0, 0)
    return out


def saturation_spectrum(adj, n):
    """{size: [masks]} over all maximal caps.  Exhaustive; small boards only."""
    spec = {}
    for size, masks in all_caps(adj, n).items():
        for mask in masks:
            if is_maximal(adj, n, mask):
                spec.setdefault(size, []).append(mask)
    return spec


# ------------------------------------------------- clearing the counting floor


def counting_floor(q):
    """Smallest k with k q (q+1) >= v - k, i.e. the Lemma 1 bound."""
    v = (q + 1) * (q * q + 1)
    k = 1
    while k * q * (q + 1) < v - k:
        k += 1
    return k


def profile_identity(q, k, counts):
    """Check the three inclusion-exclusion identities for a maximal k-cap."""
    v = (q + 1) * (q * q + 1)
    s0 = sum(counts)
    s1 = sum(t * c for t, c in enumerate(counts))
    s2 = sum(t * (t - 1) // 2 * c for t, c in enumerate(counts))
    return {
        "sum_n": (s0, v - k),
        "sum_tn": (s1, k * q * (q + 1)),
        "sum_c2n": (s2, (q + 1) * k * (k - 1) // 2),
        "t_max": max([t for t, c in enumerate(counts) if c] or [0]),
        "ok": s0 == v - k
        and s1 == k * q * (q + 1)
        and s2 == (q + 1) * k * (k - 1) // 2,
    }


# ------------------------------------------------------ non-degenerate 2-spaces


def two_spaces(q):
    """All 2-dimensional subspaces of the point space, split by type.

    A 2-space spanned by u,v is totally isotropic iff B(u,v) = 0, otherwise
    the form restricted to it is non-degenerate.  Returns (lines, nondeg) as
    lists of frozensets of point indices.
    """
    pts = geom.points(q)
    idx = {p: i for i, p in enumerate(pts)}
    seen = {}
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            key = geom._rref_pair(pts[i], pts[j], q)
            if key in seen:
                continue
            members = set()
            for a in range(q):
                for b in range(q):
                    if a or b:
                        w = tuple(
                            (a * key[0][k] + b * key[1][k]) % q for k in range(4)
                        )
                        members.add(idx[geom.normalize(w, q)])
            seen[key] = frozenset(members)
    lines, nondeg = [], []
    for (u, v), span in seen.items():
        (lines if geom.B(u, v, q) == 0 else nondeg).append(span)
    return lines, nondeg


def span_dim(pts_idx, pts, q):
    """Dimension of the span of a set of point indices (rref over F_q)."""
    rows = []
    for i in pts_idx:
        rows.append(list(pts[i]))
    rank = 0
    for col in range(4):
        piv = None
        for r in range(rank, len(rows)):
            if rows[r][col] % q:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][col] % q, q - 2, q)
        rows[rank] = [(x * inv) % q for x in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][col] % q:
                f = rows[r][col] % q
                rows[r] = [(a - f * b) % q for a, b in zip(rows[r], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def minimal_stratum(q):
    """Verify the theorem of the module on W(3,q) and return the numbers."""
    pts = geom.points(q)
    adj = geom.adjacency_form(q, pts)
    n = len(pts)
    lines, nondeg = two_spaces(q)
    bad_not_max = []
    for span in nondeg:
        mask = 0
        for i in span:
            mask |= 1 << i
        if not is_maximal(adj, n, mask):
            bad_not_max.append(sorted(span))
    # the polar pairing C -> C^perp
    pair_ok = 0
    for span in nondeg:
        mask = 0
        for i in span:
            mask |= 1 << i
        perp = 0
        outside = ((1 << n) - 1) ^ mask
        m = outside
        while m:
            low = m & -m
            if bin(adj[low.bit_length() - 1] & mask).count("1") == q + 1:
                perp |= low
            m ^= low
        if perp.bit_count() == q + 1 and is_maximal(adj, n, perp):
            pair_ok += 1
    return {
        "q": q,
        "v": n,
        "v_formula": (q + 1) * (q * q + 1),
        "lines": len(lines),
        "lines_formula": (q + 1) * (q * q + 1),
        "two_spaces": len(lines) + len(nondeg),
        "two_spaces_formula": (q * q + 1) * (q * q + q + 1),
        "nondeg": len(nondeg),
        "nondeg_formula": q * q * (q * q + 1),
        "all_nondeg_are_maximal": not bad_not_max,
        "bad": bad_not_max[:3],
        "perp_pair_is_maximal": pair_ok,
        "counting_floor": counting_floor(q),
        "bounds_consistent": counting_floor(q) == q + 1,
    }


# ------------------------------------------------------- exact search, min IDS


class Budget(Exception):
    pass


def find_independent_dominating(adj, n, k, node_cap=2_000_000, fix0=True,
                                want_all=False):
    """Exact search for a cap of size exactly k that dominates every point.

    Returns dict(status, nodes, found, count).  status is "found" (search
    stopped at the first hit unless want_all), "none" (the search completed,
    so no such cap exists) or "budget" (node cap hit, verdict unknown).

    With fix0 the vertex 0 is forced into the set, which is sound because the
    collinearity graph is vertex-transitive; the number of all such sets is
    then count_fixed0 * v / k.  Branching is fail-first on the undominated
    point with the fewest possible dominators, and the bound is the greedy
    dominator-matching lower bound: pick undominated points whose dominator
    sets are pairwise disjoint, each needs a distinct new member.
    """
    full = (1 << n) - 1
    maxdeg = max(bin(adj[i]).count("1") for i in range(n))
    nodes = [0]
    found = []
    exhausted = [True]

    def lower_bound(und):
        """Greedy number of further members forced by disjoint dominators."""
        used = 0
        count = 0
        cand = []
        m = und
        while m:
            low = m & -m
            u = low.bit_length() - 1
            d = (adj[u] & ~closed_stack[-1]) | low
            cand.append((d.bit_count(), d))
            m ^= low
        cand.sort()
        for _, d in cand:
            if d & used == 0:
                used |= d
                count += 1
        return count

    closed_stack = [0]

    def rec(mask, closed):
        nodes[0] += 1
        if nodes[0] > node_cap:
            exhausted[0] = False
            raise Budget
        size = mask.bit_count()
        if closed == full:
            if size == k:
                found.append(mask)
                return not want_all
            return False
        if size >= k:
            return False
        und = full & ~closed
        if size + -(-und.bit_count() // (maxdeg + 1)) > k:
            return False
        closed_stack.append(closed)
        try:
            if size + lower_bound(und) > k:
                return False
        finally:
            closed_stack.pop()
        # fail-first: the undominated point with the fewest dominators
        best_u, best_d, best_c = -1, None, 10 ** 9
        m = und
        while m:
            low = m & -m
            u = low.bit_length() - 1
            d = (adj[u] & ~closed) | low
            c = d.bit_count()
            if c < best_c:
                best_u, best_d, best_c = u, d, c
            m ^= low
        u, dom_u = best_u, best_d
        # branch 1: put the undominated point u itself into the cap
        if rec(mask | (1 << u), closed | adj[u] | (1 << u)):
            return True
        # branch 2: dominate u by one of its available neighbours
        cand = dom_u & ~(1 << u)
        while cand:
            low = cand & -cand
            cand ^= low
            v = low.bit_length() - 1
            if rec(mask | low, closed | adj[v] | low):
                return True
        return False

    try:
        if fix0:
            rec(1, adj[0] | 1)
        else:
            rec(0, 0)
    except Budget:
        pass
    if found:
        status = "found"
    elif exhausted[0]:
        status = "none"
    else:
        status = "budget"
    return {
        "k": k,
        "status": status,
        "nodes": nodes[0],
        "witness": sorted(i for i in range(n) if (found[0] >> i) & 1) if found else None,
        "count_fixed0": len(found),
        "count_all_estimate": len(found) * n // k if found and (len(found) * n) % k == 0 else None,
    }


# ------------------------------------------------------------ local search


class Xor:
    """Deterministic xorshift, so the run is byte-stable across platforms."""

    def __init__(self, seed):
        self.s = seed & 0xFFFFFFFF or 0x9E3779B9

    def next(self):
        x = self.s
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        self.s = x & 0xFFFFFFFF
        return self.s

    def below(self, n):
        return self.next() % n


def greedy_maximal(adj, n, rng, order=None):
    """Grow a random cap until it saturates.  Always returns a maximal cap."""
    mask = 0
    adj_union = 0
    while True:
        free = ((1 << n) - 1) & ~closed_bits(adj, mask) & ~adj_union & ~mask
        cand = []
        f = free
        while f:
            low = f & -f
            cand.append(low.bit_length() - 1)
            f ^= low
        if not cand:
            return mask
        mask |= 1 << cand[rng.below(len(cand))]
        adj_union = adj_bits(adj, mask)


def shrink_once(adj, n, mask, rng):
    """Drop a member and repair greedily; returns a maximal cap, maybe smaller."""
    members = [i for i in range(n) if (mask >> i) & 1]
    if len(members) <= 1:
        return mask
    drop = members[rng.below(len(members))]
    base = mask & ~(1 << drop)
    return repair(adj, n, base, rng)


def repair(adj, n, mask, rng):
    """Extend mask to a cap, greedily, then saturate it."""
    adj_union = adj_bits(adj, mask)
    mask &= ~adj_union
    adj_union = adj_bits(adj, mask)
    while True:
        free = ((1 << n) - 1) & ~closed_bits(adj, mask) & ~adj_union & ~mask
        if not free:
            return mask
        cand = []
        f = free
        while f:
            low = f & -f
            cand.append(low.bit_length() - 1)
            f ^= low
        mask |= 1 << cand[rng.below(len(cand))]
        adj_union = adj_bits(adj, mask)


def shrink_search(adj, n, rounds, seed, start=None):
    """Iterated drop-and-repair; returns {size: witness mask} for sizes seen."""
    rng = Xor(seed)
    mask = start if start is not None else greedy_maximal(adj, n, rng)
    best = {mask.bit_count(): mask}
    for _ in range(rounds):
        mask = shrink_once(adj, n, mask, rng)
        if not is_maximal(adj, n, mask):
            raise AssertionError("repair produced a non-maximal cap")
        size = mask.bit_count()
        if size not in best:
            best[size] = mask
        if size == counting_floor_of(adj, n):
            break
    return best


def counting_floor_of(adj, n):
    deg = bin(adj[0]).count("1")
    k = 1
    while k * deg < n - k:
        k += 1
    return k


# ------------------------------------------- enumeration with domination lookahead


def enumerate_maximal_caps(adj, n, k, fix0=True, node_cap=5_000_000,
                           keep=0, on_cap=None):
    """Enumerate every maximal cap of size exactly k.

    Unlike find_independent_dominating this walks caps in increasing vertex
    order and prunes with a domination lookahead: an undominated point u can
    only ever be dominated by a future member v >= start that is not adjacent
    to any current member.  If no such v exists, the branch is dead.  This is
    what makes a complete (not merely heuristic) census of small maximal caps
    affordable.  With fix0 the search is restricted to caps containing vertex
    0: the total count is then count * v / k by vertex-transitivity.
    """
    full = (1 << n) - 1
    nodes = [0]
    count = [0]
    exhausted = [True]
    samples = []

    def lookahead_ok(closed, start, mask):
        und = full & ~closed
        m = und
        # candidate future members: vertices >= start outside `closed`
        avail = full & ~closed & ~((1 << start) - 1)
        while m:
            low = m & -m
            u = low.bit_length() - 1
            if (adj[u] & avail) == 0 and not (avail >> u) & 1:
                return False
            m ^= low
        return True

    def rec(mask, closed, start):
        nodes[0] += 1
        if nodes[0] > node_cap:
            exhausted[0] = False
            raise Budget
        size = mask.bit_count()
        if size == k:
            if closed == full:
                count[0] += 1
                if on_cap is not None:
                    on_cap(mask)
                if len(samples) < keep:
                    samples.append(sorted(i for i in range(n) if (mask >> i) & 1))
            return
        if not lookahead_ok(closed, start, mask):
            return
        for v in range(start, n):
            if not (closed >> v) & 1:
                rec(mask | (1 << v), closed | adj[v] | (1 << v), v + 1)

    try:
        if fix0:
            rec(1, adj[0] | 1, 1)
        else:
            rec(0, 0, 0)
    except Budget:
        pass
    total = count[0] * n // k if fix0 and (count[0] * n) % k == 0 else None
    return {
        "k": k,
        "fix0": fix0,
        "count_fixed": count[0],
        "count_all": total,
        "nodes": nodes[0],
        "exhausted": exhausted[0],
        "samples": samples,
    }


def shrink_multi(adj, n, rounds, seed, start=None, drop_max=3):
    """Destroy several members and repair with maximum-coverage choices.

    A single drop can never shrink a maximal cap, because the repair adds back
    the first point that restores saturation.  Dropping r members at once and
    then always choosing the available point that dominates the most still
    undominated points gives the repair a chance to finish with fewer members.
    Every returned set is asserted maximal, so a size found here is a witness.
    """
    rng = Xor(seed)
    mask = start if start is not None else greedy_maximal(adj, n, rng)
    best = {mask.bit_count(): mask}
    full = (1 << n) - 1
    for _ in range(rounds):
        members = [i for i in range(n) if (mask >> i) & 1]
        r = 2 + rng.below(drop_max - 1)
        r = min(r, len(members) - 1)
        if r < 2:
            break
        drop = set()
        while len(drop) < r:
            drop.add(members[rng.below(len(members))])
        base = mask
        for i in drop:
            base &= ~(1 << i)
        closed = closed_bits(adj, base)
        # repair: always take the available point covering the most new points
        while closed != full:
            und = full & ~closed
            avail = full & ~closed
            best_v, best_gain = None, -1
            a = avail
            while a:
                low = a & -a
                v = low.bit_length() - 1
                gain = bin(adj[v] & und).count("1")
                if gain > best_gain:
                    best_v, best_gain = v, gain
                a ^= low
            if best_v is None:
                break
            base |= 1 << best_v
            closed |= adj[best_v] | (1 << best_v)
        if not is_maximal(adj, n, base):
            continue
        mask = base
        size = mask.bit_count()
        if size < min(best):
            best[size] = mask
    return best
