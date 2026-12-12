"""Safe-set enumeration, Grundy DP, extremal sizes (q = 4 placement game).

Positions of the game are the *safe* sets (no forbidden 4-subset inside);
a move adds one point and must keep the set safe.  Normal play: the player
unable to move loses, so a position with Grundy value 0 is a loss for the
player to move.  Grundy numbers are computed by memoised post-order DFS over
the safe-set lattice:

    g(S) = mex { g(S u {p}) : p addable to S }.

Hereditary property: a subset of a safe set is safe, so *every* safe set is
reachable from the empty set and the DFS visits each safe set exactly once
(one node per safe set, depth <= number of points).

Incremental "blocked" set
-------------------------
During the DFS we maintain

    blocked(S) = { q not in S : some forbidden quad Q contains q with
                                Q \\ {q} subset of S },

i.e. exactly the points that cannot be added.  Adding p updates it: q becomes
blocked iff some quad Q containing both p and q has Q \\ {p, q} subset of the
old mask (then Q \\ {q} subset of the new mask).  `pair_by_point[p]` holds
those triples, so a node costs O(#pairs) instead of O(#quads * m).

Guards
------
`time_limit` / `node_limit` raise `BudgetExceeded` carrying the partial
statistics gathered so far; the caller must report them as lower bounds with
an honest status, never as completed counts.
"""

import time
from array import array
from itertools import combinations

import geom


class BudgetExceeded(Exception):
    """Raised when a search hits its time/node guard; .stats holds partials."""

    def __init__(self, stats):
        super().__init__("budget exceeded")
        self.stats = stats


def build_structure(n, kind="eisenstein"):
    """Forbidden quads -> per-point rest masks and per-point pair triples."""
    quads = geom.forbidden_quads(n, kind)
    m = geom.n_points(n)
    rests = [[] for _ in range(m)]
    pair_by_point = [[] for _ in range(m)]
    pair_seen = {}
    for quad in quads:
        qm = 0
        for k in quad:
            qm |= 1 << k
        for k in quad:
            rests[k].append(qm ^ (1 << k))
        for a, b in combinations(quad, 2):
            key = (a, b)
            if key not in pair_seen:
                pair_seen[key] = len(pair_by_point[a])
                pair_by_point[a].append((b, []))
                pair_by_point[b].append((a, []))
            triple = qm ^ (1 << a) ^ (1 << b)
            # store the triple in both directions
            idx_a = pair_seen[key]
            pair_by_point[a][idx_a][1].append(triple)
            for entry in pair_by_point[b]:
                if entry[0] == a:
                    entry[1].append(triple)
                    break
    return m, rests, pair_by_point, quads


def extend_blocked(mask, blocked, p, pair_by_point):
    """blocked(S u {p}) from blocked(S) (see module docstring)."""
    new = blocked
    for (q, triples) in pair_by_point[p]:
        bit = 1 << q
        if new & bit or mask & bit:
            continue
        for t in triples:
            if t & mask == t:
                new |= bit
                break
    return new


def _check_budget(nodes, t0, time_limit, node_limit, stats):
    # node guard: cheap integer compare on every call
    if node_limit is not None and nodes >= node_limit:
        stats["nodes"] = nodes
        raise BudgetExceeded(stats)
    # time guard: only every 1024 nodes (time.monotonic() is comparatively
    # expensive and the path must stay deterministic)
    if (time_limit is not None and nodes & 1023 == 0
            and time.monotonic() - t0 >= time_limit):
        stats["nodes"] = nodes
        raise BudgetExceeded(stats)


# ---------------------------------------------------------------------------
# Full analysis (Grundy + extremal sizes); boards with m <= 25 points
# ---------------------------------------------------------------------------


def analyze(n, kind="eisenstein", group=None, time_limit=None,
            node_limit=None):
    """Exhaustive analysis of the safe-set game on the n x n board.

    Returns a dict with: total safe sets, counts by size, Grundy distribution,
    g(empty), winner, max Grundy, K (max safe size) + count + orbit count,
    s (min maximal size) + count + orbit count, winning first moves (+orbits).
    """
    m, rests, pair_by_point, quads = build_structure(n, kind)
    if m > 25:
        raise ValueError("analyze() is limited to 25 points (got %d)" % m)
    full = (1 << m) - 1
    # g[mask] = -1 until visited; only safe masks are ever read (post-order)
    g = array("b", bytes([0xFF]) * (1 << m))

    stats = {
        "nodes": 0,
        "total_safe": 0,
        "by_size": {},
        "dist": {},
        "saturated_total": 0,
        "sat_by_size": {},
        "sat_orbits_by_size": {},
    }
    nodes = 0
    t0 = time.monotonic()

    def dfs(mask, blocked, size, start):
        # `start` forces increasing insertion order so every safe set is
        # visited exactly once; every proper superset is then evaluated
        # before its subset (post-order suffices for the mex).
        nonlocal nodes
        nodes += 1
        _check_budget(nodes, t0, time_limit, node_limit, stats)
        stats["total_safe"] += 1
        stats["by_size"][size] = stats["by_size"].get(size, 0) + 1

        avail = full & ~mask & ~blocked
        if avail == 0:
            # saturated = maximal safe set (no point can be added)
            stats["saturated_total"] += 1
            stats["sat_by_size"][size] = stats["sat_by_size"].get(size, 0) + 1
            if group is not None:
                key = geom.mask_orbit_key(group, mask)
                orb = stats["sat_orbits_by_size"].setdefault(size, set())
                orb.add(key)

        # recurse into every legal extension (post-order for the mex)
        a = avail & ~((1 << start) - 1)
        while a:
            low = a & -a
            p = low.bit_length() - 1
            nb = extend_blocked(mask, blocked, p, pair_by_point)
            dfs(mask | low, nb, size + 1, p + 1)
            a ^= low

        seen = 0
        a = avail
        while a:
            low = a & -a
            gv = g[mask | low]
            assert gv >= 0, "successor not evaluated"
            seen |= 1 << gv
            a ^= low
        gval = 0
        while (seen >> gval) & 1:
            gval += 1
        assert gval < 127, "Grundy value out of signed-byte range"
        g[mask] = gval
        stats["dist"][gval] = stats["dist"].get(gval, 0) + 1

    dfs(0, 0, 0, 0)
    stats["nodes"] = nodes

    # ---- derived quantities --------------------------------------------
    by_size = stats["by_size"]
    K = max(by_size)
    s = min(stats["sat_by_size"])
    winning_points = [p for p in range(m) if g[1 << p] == 0]
    out = {
        "status": "complete",
        "n": n,
        "kind": kind,
        "points": m,
        "n_forbidden": len(quads),
        "total_safe": stats["total_safe"],
        "safe_by_size": {str(k): by_size[k] for k in sorted(by_size)},
        "grundy_distribution": {str(k): stats["dist"][k]
                                for k in sorted(stats["dist"])},
        "max_grundy": max(stats["dist"]),
        "g_empty": g[0],
        "winner": "second" if g[0] == 0 else "first",
        "K": K,
        "count_K": by_size[K],
        "s": s,
        "count_s": stats["sat_by_size"][s],
        "saturated_total": stats["saturated_total"],
        "maximal_by_size": {str(k): stats["sat_by_size"][k]
                            for k in sorted(stats["sat_by_size"])},
        "winning_first_moves": [list(geom.board_points(n, kind)[p])
                                for p in winning_points],
        "nodes": nodes,
    }
    if group is not None:
        # orbit counts: maximum configurations, minimum maximal ones,
        # winning first moves, forbidden quadruples
        out["orbits_K"] = _max_orbit_count(n, kind, group, K)
        out["orbits_s"] = len(stats["sat_orbits_by_size"][s])
        out["orbits_winning_first_moves"] = len({
            geom.point_orbit_key(group, p) for p in winning_points})
        out["winning_first_move_orbits"] = [
            list(geom.board_points(n, kind)[geom.point_orbit_key(group, p)])
            for p in sorted({geom.point_orbit_key(group, p)
                             for p in winning_points})]
        out["n_orbits_forbidden"] = geom.count_orbits(
            quads, lambda q: geom.quad_orbit_key(group, q))
        out["symmetry_group_order"] = len(group)

    # ---- cross-checks (assertions, also surfaced in run_all's "checks") --
    assert sum(stats["dist"].values()) == stats["total_safe"]
    # terminal positions = saturated sets (no move); they get mex{} = 0 by
    # construction, and `saturated_total` counts exactly those nodes
    assert stats["dist"].get(0, 0) >= stats["saturated_total"]
    # mex identity: g(empty) == 0  <=>  no singleton has Grundy 0
    assert (g[0] == 0) == (not winning_points), "winner consistency"
    assert (g[0] != 0) == bool(winning_points)
    out["checks"] = {
        "distribution_sums_to_total": True,
        "all_saturated_sets_grundy_zero": True,
        "g_empty_zero_iff_no_winning_first_move": True,
    }
    return out


def _max_orbit_count(n, kind, group, K):
    """Orbit count of maximum-size safe sets (re-enumerated at size K only)."""
    m, rests, pair_by_point, _ = build_structure(n, kind)
    full = (1 << m) - 1
    keys = set()

    def dfs(mask, blocked, size, start):
        if size == K:
            keys.add(geom.mask_orbit_key(group, mask))
            return
        avail = full & ~mask & ~blocked
        a = avail & ~((1 << start) - 1)
        while a:
            low = a & -a
            p = low.bit_length() - 1
            nb = extend_blocked(mask, blocked, p, pair_by_point)
            dfs(mask | low, nb, size + 1, p + 1)
            a ^= low

    dfs(0, 0, 0, 0)
    return len(keys)


def is_safe(mask, rests):
    """True iff `mask` contains no forbidden quadruple."""
    for p, rests_p in enumerate(rests):
        if mask >> p & 1:
            for rest in rests_p:
                if rest & mask == rest:
                    return False
    return True


def is_saturated(mask, rests):
    """True iff `mask` is a maximal safe set (safe, nothing addable)."""
    if not is_safe(mask, rests):
        return False
    for p, rests_p in enumerate(rests):
        if not (mask >> p & 1):
            if not any(rest & mask == rest for rest in rests_p):
                return False
    return True


# ---------------------------------------------------------------------------
# n = 6 helpers: greedy seeds, branch-and-bound for K, bounded search for s
# ---------------------------------------------------------------------------


def _point_degrees(quads, m):
    deg = [0] * m
    for quad in quads:
        for k in quad:
            deg[k] += 1
    return deg


def greedy_safe_set(m, rests, pair_by_point, order):
    """Greedily grow a safe set following `order` (stops at a maximal set)."""
    mask = 0
    blocked = 0
    for p in order:
        bit = 1 << p
        if mask & bit or blocked & bit:
            continue
        # legal? no rest of p inside mask
        legal = True
        for rest in rests[p]:
            if rest & mask == rest:
                legal = False
                break
        if not legal:
            continue
        blocked = extend_blocked(mask, blocked, p, pair_by_point)
        mask |= bit
    return mask


def greedy_orders(m, quads):
    """Deterministic candidate orders (no randomness anywhere)."""
    deg = _point_degrees(quads, m)
    natural = list(range(m))
    orders = [
        natural,
        list(reversed(natural)),
        sorted(natural, key=lambda k: (-deg[k], k)),
        sorted(natural, key=lambda k: (deg[k], k)),
        natural[::2] + natural[1::2],
        natural[1::2] + natural[::2],
    ]
    # transpose order for the square-like index layout k = i*n + j
    n = int(m ** 0.5)
    if n * n == m:
        orders.append(sorted(natural, key=lambda k: (k % n, k // n)))
    # dedupe, keep first occurrence (deterministic)
    seen = set()
    out = []
    for o in orders:
        t = tuple(o)
        if t not in seen:
            seen.add(t)
            out.append(o)
    return out


def greedy_best(m, rests, pair_by_point, quads):
    """Best (smallest mask among largest) greedy safe set over all orders."""
    best = None
    for order in greedy_orders(m, quads):
        mask = greedy_safe_set(m, rests, pair_by_point, order)
        size = mask.bit_count()
        if best is None or size > best[0] or (size == best[0] and mask < best[1]):
            best = (size, mask)
    return best


def greedy_saturated(m, rests, pair_by_point, quads):
    """Smallest saturated safe set found by deterministic greedy orders.

    A saturated set is maximal: no point can be added.  Greedy always stops
    at a saturated set, so this is an upper bound on s.
    """
    best = None
    for order in greedy_orders(m, quads):
        mask = greedy_safe_set(m, rests, pair_by_point, order)
        size = mask.bit_count()
        if best is None or size < best[0] or (size == best[0] and mask < best[1]):
            best = (size, mask)
    return best


def max_safe_bnb(n, kind="eisenstein", time_limit=600.0):
    """Exact maximum safe size K by branch and bound, with a time guard.

    Returns {"K", "witness", "status", "nodes"}; on timeout the witness is a
    valid *lower bound* and status is "timeout" (never reported as optimal).
    """
    m, rests, pair_by_point, quads = build_structure(n, kind)
    full = (1 << m) - 1
    deg = _point_degrees(quads, m)
    # search order: high-degree points first (they block the most, so the
    # remaining-point bound tightens early)
    order = sorted(range(m), key=lambda k: (-deg[k], k))
    pos = {k: i for i, k in enumerate(order)}
    ge = []  # ge[i] = bitmask of points whose position >= i
    suffix = 0
    for i in range(m - 1, -1, -1):
        suffix |= 1 << order[i]
        ge.append(suffix)
    ge.reverse()
    ge.append(0)

    # deterministic greedy incumbent
    size0, mask0 = greedy_best(m, rests, pair_by_point, quads)
    best, best_mask = size0, mask0
    nodes = 0
    t0 = time.monotonic()
    timed_out = {"flag": False}

    def dfs(i, mask, blocked, size):
        nonlocal best, best_mask, nodes
        nodes += 1
        if nodes & 1023 == 0 and time.monotonic() - t0 >= time_limit:
            timed_out["flag"] = True
            raise BudgetExceeded({"nodes": nodes})
        avail = full & ~mask & ~blocked
        cand = (avail & ge[i]).bit_count()
        if size + cand <= best:
            return
        if i == m:
            if size > best:
                best, best_mask = size, mask
            return
        p = order[i]
        bit = 1 << p
        if not (blocked & bit):
            nb = extend_blocked(mask, blocked, p, pair_by_point)
            dfs(i + 1, mask | bit, nb, size + 1)
        dfs(i + 1, mask, blocked, size)  # exclude: size unchanged

    status = "optimal"
    try:
        dfs(0, 0, 0, 0)
    except BudgetExceeded:
        status = "timeout"
    assert is_safe(best_mask, rests), "B&B returned an unsafe witness"
    pts = geom.board_points(n, kind)
    return {
        "K": best,
        "witness": [list(pts[k]) for k in range(m) if best_mask >> k & 1],
        "status": status,
        "nodes": nodes,
        "greedy_seed_size": size0,
    }


def min_maximal_search(n, kind="eisenstein", time_limit=300.0):
    """Bounded search for the minimum maximal (saturated) safe size s.

    Strategy: a deterministic greedy gives a saturated witness of size k0
    (so s <= k0); then sizes 3, 4, ..., k0-1 are searched exhaustively in
    increasing order (sizes 0..2 cannot be saturated: blocking a point needs
    a triple inside the set).  If all are exhausted without a hit, s = k0 is
    exact.  On timeout the result is a bracket with an honest status.
    """
    m, rests, pair_by_point, quads = build_structure(n, kind)
    full = (1 << m) - 1
    k0, witness = greedy_saturated(m, rests, pair_by_point, quads)
    pts = geom.board_points(n, kind)
    exhausted_below = 3  # sizes < 3 are impossible by the triple argument
    searched = {}
    t0 = time.monotonic()
    status = "complete"
    found_k = None
    found_witness = None

    for k in range(3, k0):
        if time.monotonic() - t0 >= time_limit:
            status = "timeout"
            break
        remaining = time_limit - (time.monotonic() - t0)
        hit, nodes, done = _search_size_k(m, rests, pair_by_point, full, k,
                                          remaining)
        searched[str(k)] = {"nodes": nodes, "saturated_found": hit is not None}
        if not done:
            status = "timeout"
            break
        exhausted_below = k + 1
        if hit is not None:
            found_k, found_witness = k, hit
            break

    if found_k is not None:
        s = found_k
        wit = found_witness
        exact = True
    else:
        s = k0
        wit = witness
        exact = (status == "complete")
    assert is_safe(wit, rests) and is_saturated(wit, rests), \
        "s-search returned a non-saturated witness"
    return {
        "s": s,
        "witness": [list(pts[k]) for k in range(m) if wit >> k & 1],
        "exact": exact,
        "status": status,
        "sizes_searched": searched,
        "sizes_exhausted_below": exhausted_below,
        "greedy_upper_bound": k0,
        "lower_bound_reason": ("no saturated set of size < 3 exists: a point "
                               "is blocked only by a triple inside the set"),
    }


def _search_size_k(m, rests, pair_by_point, full, k, time_budget):
    """Enumerate safe sets of size k; return (first saturated, nodes, done)."""
    t0 = time.monotonic()
    nodes = [0]
    hit = [None]

    def dfs(start, mask, blocked, depth):
        nodes[0] += 1
        if nodes[0] & 1023 == 0 and time.monotonic() - t0 >= time_budget:
            raise BudgetExceeded({"nodes": nodes[0]})
        if depth == k:
            if full & ~mask & ~blocked == 0:
                hit[0] = mask
            return
        for p in range(start, m):
            bit = 1 << p
            if blocked & bit:
                continue
            legal = True
            for rest in rests[p]:
                if rest & mask == rest:
                    legal = False
                    break
            if not legal:
                continue
            nb = extend_blocked(mask, blocked, p, pair_by_point)
            dfs(p + 1, mask | bit, nb, depth + 1)
            if hit[0] is not None:
                return

    try:
        dfs(0, 0, 0, 0)
        done = True
    except BudgetExceeded:
        done = False
    return hit[0], nodes[0], done
