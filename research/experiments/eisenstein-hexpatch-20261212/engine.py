"""Safe-set enumeration, Grundy DP, orbit counts, and (for R=3) exact
branch-and-bound capacity / minimum-maximal search on hexagonal patches."""

import itertools
import time


def build_blockers(quads, m):
    """blockers[p] = list of 3-point masks T with {p} u T a forbidden quad."""
    blockers = [[] for _ in range(m)]
    for q in quads:
        full = 0
        for p in q:
            full |= 1 << p
        for p in q:
            blockers[p].append(full & ~(1 << p))
    return blockers


def can_add(mask, p, blockers):
    for bm in blockers[p]:
        if mask & bm == bm:
            return False
    return True


def enumerate_safe(m, blockers, node_budget=4_000_000):
    """All safe masks (increasing-index DFS). Returns (safe_list, exhausted)."""
    safe = []
    nodes = [0]

    def rec(mask, start):
        nodes[0] += 1
        if nodes[0] > node_budget:
            raise TimeoutError
        safe.append(mask)
        for k in range(start, m):
            if can_add(mask, k, blockers):
                rec(mask | (1 << k), k + 1)

    try:
        rec(0, 0)
        return safe, True
    except TimeoutError:
        return safe, False


def grundy_all(safe, m):
    """Grundy values for all safe masks, by decreasing size. Returns dict."""
    safe_set = set(safe)
    g = {}
    for mask in sorted(safe, key=lambda x: -bin(x).count("1")):
        vals = set()
        for k in range(m):
            if not (mask >> k) & 1:
                nm = mask | (1 << k)
                if nm in safe_set:
                    vals.add(g[nm])
        mex = 0
        while mex in vals:
            mex += 1
        g[mask] = mex
    return g


def is_saturated(mask, m, blockers):
    for p in range(m):
        if (mask >> p) & 1:
            continue
        if can_add(mask, p, blockers):
            return False
    return True


def canonical(mask, perms):
    """Minimum mask image under the group permutations."""
    return min(_apply(mask, perm) for perm in perms)


def _apply(mask, perm):
    out = 0
    m = mask
    while m:
        lsb = m & -m
        k = lsb.bit_length() - 1
        out |= 1 << perm[k]
        m ^= lsb
    return out


def orbit_count(masks, perms):
    seen = set()
    for mask in masks:
        seen.add(canonical(mask, perms))
    return len(seen)


def greedy(m, blockers, order):
    mask = 0
    for p in order:
        if can_add(mask, p, blockers):
            mask |= 1 << p
    return mask


def max_safe_bnb(m, blockers, degrees, time_limit=600.0, node_limit=3_000_000):
    """Exact branch and bound for maximum safe set size. Order: decreasing
    quad-degree. Returns (best_size, witness_mask, exhausted, nodes)."""
    order = sorted(range(m), key=lambda p: -degrees[p])
    t0 = time.time()
    nodes = [0]

    def popcnt(x):
        return bin(x).count("1")

    # greedy seed
    best_mask = greedy(m, blockers, order)
    best = [popcnt(best_mask)]
    result = {"witness": best_mask, "exhausted": False, "nodes": 0}

    def rec(mask, pos, decided_mask):
        nodes[0] += 1
        if nodes[0] > node_limit or (nodes[0] & 1023 == 0 and time.time() - t0 > time_limit):
            raise TimeoutError
        cur = popcnt(mask)
        remaining = m - pos
        if cur + remaining <= best[0]:
            return
        if pos == m:
            if cur > best[0]:
                best[0] = cur
                result["witness"] = mask
            return
        p = order[pos]
        # include branch first if legal
        if can_add(mask, p, blockers):
            rec(mask | (1 << p), pos + 1, decided_mask | (1 << p))
        # exclude branch
        rec(mask, pos + 1, decided_mask | (1 << p))

    try:
        rec(0, 0, 0)
        result["exhausted"] = True
    except TimeoutError:
        result["exhausted"] = False
        if best[0] > popcnt(result["witness"]):
            result["witness"] = best_mask
    result["nodes"] = nodes[0]
    result["size"] = popcnt(result["witness"])
    return result


def find_saturated_of_size(m, blockers, k, time_limit=300.0, node_limit=2_000_000):
    """Search for a safe saturated set of size exactly k (lex DFS with
    saturation-feasibility pruning). Returns (mask or None, exhausted, nodes)."""
    t0 = time.time()
    nodes = [0]
    found = [None]

    # blockers_by_point[p]: triples T with {p} u T forbidden.
    # Saturation feasibility: point x outside final set needs some T subset of
    # final set. During DFS with chosen mask and next index `start`, x can
    # still be blocked only if some T has T disjoint from excluded points...
    # We track excluded mask implicitly: points < start not in mask are excluded.

    def rec(mask, start, size):
        nodes[0] += 1
        if nodes[0] > node_limit or (nodes[0] & 1023 == 0 and time.time() - t0 > time_limit):
            raise TimeoutError
        if found[0] is not None:
            return
        if size == k:
            if is_saturated(mask, m, blockers):
                found[0] = mask
            return
        # prune: not enough remaining points
        if size + (m - start) < k:
            return
        # prune: some point x < start, x not in mask, can never be saturated:
        # every blocker triple of x uses an excluded point (< start, not chosen)
        # or x itself... if all triples hit excluded set, dead end.
        excluded = ((1 << start) - 1) & ~mask if start > 0 else 0
        for x in range(m):
            if (mask >> x) & 1:
                continue
            if x < start:
                # x decided excluded; needs a blocker triple avoiding excluded\{x}
                ok = False
                for bm in blockers[x]:
                    if bm & excluded == 0:
                        ok = True
                        break
                if not ok:
                    return
        for nxt in range(start, m):
            if size + (m - nxt) < k:
                break
            if can_add(mask, nxt, blockers):
                rec(mask | (1 << nxt), nxt + 1, size + 1)
                if found[0] is not None:
                    return

    try:
        rec(0, 0, 0)
        return found[0], True, nodes[0]
    except TimeoutError:
        return found[0], False, nodes[0]
