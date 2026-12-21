"""Perfect Morse certificates by parity bipartite matching.

Every Morse pair joins a face to a codimension-one coface, so the two ends
have opposite dimension parity.  The pair set is therefore a matching in the
bipartite graph whose sides are the even- and odd-dimensional faces, and a
certificate whose critical vector equals the Betti vector is a matching that
leaves unmatched exactly `beta_i` faces in each degree i.

Two obstructions separate under this reading:

* every perfect certificate is such a matching, so when no matching with the
  required per-degree unmatched counts exists, no perfect acyclic matching
  exists (necessary, Hall-type, checkable);
* a matching with the right counts is still not a certificate until it is
  acyclic, and acyclicity is repaired by *re-pairing* along a V-cycle.  A
  re-pairing keeps the covered face set, hence every critical count; deleting
  pairs -- what the round-65 repair does -- moves the counts and cannot climb
  back up to a perfect certificate.

The search is: greedy matching, then augmenting paths, then *shifts* (an
alternating path of even length that releases a face of a chosen degree, so
the size and the parity of the free set are preserved), then cycle flips.
Every certificate is finally re-checked by round 65's verifier, which knows
nothing about how it was found.
"""
import importlib.util
import os
import random
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _load("morse_for_perfect", os.path.join(EXP, "cap-complex-morse-20261210", "morse.py"))


def fail(message, *args):
    """Gates raise: `assert` is not a gate, it vanishes under `python -O`."""
    raise RuntimeError("%s: %r" % (message, args))


def size(mask):
    return bin(mask).count("1")


def dim_of(mask):
    return size(mask) - 1


def incidence(levels):
    """Codimension-one incidence, both directions.

    Built from the facets of each face (free) and by adding one vertex and
    testing membership, so the cost is linear in the face count times the
    vertex count, not quadratic in the level sizes.
    """
    sets = [set(level) for level in levels]
    universe = 0
    for v in levels[0]:
        universe |= v
    adj = {}
    for d, level in enumerate(levels):
        above = sets[d + 1] if d + 1 < len(levels) else None
        for f in level:
            out = facets_of(f)
            if above is not None:
                rest = universe & ~f
                while rest:
                    bit = rest & -rest
                    rest ^= bit
                    g = f | bit
                    if g in above:
                        out.append(g)
            adj[f] = out
    return adj


def all_faces(levels):
    return [f for level in levels for f in level]


def greedy_match(levels, adj, order):
    """Greedy matching; each face takes the free neighbour with fewest options."""
    free = set(all_faces(levels))
    mate = {}
    deg = {f: len(adj[f]) for f in free}
    for f in order:
        if f not in free:
            continue
        best, best_deg = None, None
        for g in adj[f]:
            if g not in free:
                continue
            if best_deg is None or deg[g] < best_deg:
                best, best_deg = g, deg[g]
        if best is not None:
            mate[f] = best
            mate[best] = f
            free.discard(f)
            free.discard(best)
    return mate


def free_faces(levels, mate):
    return [f for f in all_faces(levels) if f not in mate]


def augment_to_free(adj, mate, root):
    """Extend the matching so that `root` becomes matched."""
    prev = {root: None}
    queue = deque([root])
    end = None
    while queue and end is None:
        f = queue.popleft()
        for g in adj[f]:
            if g in prev:
                continue
            prev[g] = f
            if g not in mate:
                end = g
                break
            nxt = mate[g]
            if nxt not in prev:
                prev[nxt] = g
                queue.append(nxt)
    if end is None:
        return False
    g = end
    while True:
        f = prev[g]
        if f is None:
            break
        old = mate.get(f)
        mate[f] = g
        mate[g] = f
        if old is None:
            break
        g = old
    return True


def augment_all(levels, adj, mate, rounds=8):
    """Kuhn augmenting paths until no free face can be matched."""
    total = 0
    for _ in range(rounds):
        progressed = 0
        for root in sorted(free_faces(levels, mate), key=lambda f: len(adj[f])):
            if root in mate:
                continue
            if augment_to_free(adj, mate, root):
                progressed += 1
        total += progressed
        if not progressed:
            break
    return mate, total


def shift_to_degree(adj, mate, root, degree):
    """Free a face of dimension `degree`, keeping the size and the parity.

    An alternating path root = f0, g0, f1, ..., g_{k-1}, f_k with f_i matched
    to g_{i-1} (i >= 1) is flipped to f_i matched to g_i, so f_k is released.
    Same parity throughout: `degree` must have the parity of `root`.
    """
    if dim_of(root) % 2 != degree % 2:
        fail("shift changes parity", dim_of(root), degree)
    prev = {root: None}
    queue = deque([root])
    end = None
    while queue and end is None:
        f = queue.popleft()
        for g in adj[f]:
            if g in prev:
                continue
            prev[g] = f
            nxt = mate.get(g)
            if nxt is None:
                continue
            prev[nxt] = g
            if dim_of(nxt) == degree:
                end = nxt
                break
            queue.append(nxt)
    if end is None:
        return False
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    if len(path) % 2 == 0:
        fail("alternating path must have odd length", len(path))
    for i in range(0, len(path) - 1, 2):
        a, b = path[i], path[i + 1]
        mate[a] = b
        mate[b] = a
    mate.pop(path[-1], None)
    return True


def unmatched_by_degree(levels, mate):
    out = [0] * len(levels)
    for d, level in enumerate(levels):
        for f in level:
            if f not in mate:
                out[d] += 1
    return out


def reconcile(levels, adj, mate, betti):
    """Move the free set to exactly `betti` faces per degree.

    Three moves, each preserving what it must: a *shift* (alternating path of
    even length) keeps the size and the parity and only trades degrees inside
    one parity class; an *augment* raises the size by one; a *delete* lowers it
    by one and frees one face of each parity.  The branch is chosen from the
    gap between the current free counts and the target.
    """
    betti = list(betti)
    log = []
    for _ in range(2000):
        u = unmatched_by_degree(levels, mate)
        if u == betti:
            return mate, log
        moved = False
        surplus = [i for i in range(len(betti)) if u[i] > betti[i]]
        deficit = [i for i in range(len(betti)) if u[i] < betti[i]]
        if sum(u) > sum(betti):
            cands = [f for f in all_faces(levels) if f not in mate]
            cands.sort(key=lambda f: (dim_of(f) not in surplus, len(adj[f])))
            for f in cands:
                if augment_to_free(adj, mate, f):
                    log.append(["augment", dim_of(f)])
                    moved = True
                    break
        elif sum(u) < sum(betti):
            best = None
            for a, b in mate.items():
                if size(a) > size(b):
                    continue
                i, j = dim_of(a), dim_of(b)
                if i + 1 != j:
                    fail("pair is not codimension one", a, b)
                score = (i not in surplus) + (j not in surplus)
                if best is None or score < best[0]:
                    best = (score, i, j, a, b)
            if best is not None:
                _score, i, j, a, b = best
                del mate[a]
                del mate[b]
                log.append(["delete", i, j])
                moved = True
        else:
            for s in surplus:
                cands = [f for f in levels[s] if f not in mate]
                cands.sort(key=lambda f: len(adj[f]))
                for t in deficit:
                    if t % 2 != s % 2:
                        continue
                    for f in cands:
                        if f in mate:
                            continue
                        if shift_to_degree(adj, mate, f, t):
                            log.append(["shift", s, t])
                            moved = True
                            break
                    if moved:
                        break
                if moved:
                    break
        if not moved:
            return mate, log
    return mate, log


def low_map(mate):
    """Oriented pair map, lower end -> upper end."""
    low = {}
    for f, g in mate.items():
        if f in low or size(f) > size(g):
            continue
        low[f] = g
    if len(low) * 2 != len(mate):
        fail("pair map is not an orientation", len(low), len(mate))
    return low


def flip_cycle(low, cycle):
    """Re-pair a V-cycle: (a_i, tau_i) becomes (a_{i+1}, tau_i)."""
    n = len(cycle)
    for i in range(n):
        tau = low[cycle[i]]
        nxt = cycle[(i + 1) % n]
        if nxt & ~tau:
            fail("cycle successor is not a facet", cycle[i], tau, nxt)
        if size(nxt) + 1 != size(tau):
            fail("cycle successor has the wrong dimension", nxt, tau)
    out = dict(low)
    for sigma in cycle:
        del out[sigma]
    for i in range(n):
        out[cycle[(i + 1) % n]] = low[cycle[i]]
    return out


def two_swap(low, adj, sigma, rng):
    """Exchange partners between (sigma, low[sigma]) and another pair.

    sigma keeps its degree and so does the other lower end, so every critical
    count is preserved; only the pair set changes.  Returns True on success.
    """
    tau = low[sigma]
    up = {b: a for a, b in low.items()}
    options = []
    for t2 in adj[sigma]:
        if size(t2) != size(sigma) + 1 or t2 == tau:
            continue
        other = up.get(t2)
        if other is None or other == sigma:
            continue
        if other & ~tau:
            continue
        options.append((t2, other))
    if not options:
        return False
    t2, other = options[rng.randrange(len(options))]
    low[sigma] = t2
    low[other] = tau
    return True


def break_cycles(low, adj, rng, budget=20000):
    """Re-pair along V-cycles until acyclic.

    Returns (low, flips, swaps, stuck).  A flip keeps every covered face, so
    the critical vector is invariant; when the same cycle comes back, a
    2-swap moves one pair out of the cycle, which is the smallest move that
    can leave the oscillating two-state loop.
    """
    flips = 0
    swaps = 0
    seen = set()
    for _ in range(budget):
        cycle = M.find_cycle(low)
        if cycle is None:
            return low, flips, swaps, False
        signature = frozenset(cycle)
        if signature in seen:
            members = list(cycle)
            rng.shuffle(members)
            moved = False
            for sigma in members:
                if two_swap(low, adj, sigma, rng):
                    swaps += 1
                    seen.clear()
                    moved = True
                    break
            if not moved:
                return low, flips, swaps, True
            continue
        seen.add(signature)
        low = flip_cycle(low, cycle)
        flips += 1
    return low, flips, swaps, True


def mate_from_low(low):
    mate = {}
    for a, b in low.items():
        mate[a] = b
        mate[b] = a
    return mate


def certificate(levels, betti, seed=0, verbose=False, attempts=30):
    """Assemble a certificate, or report exactly where the search stopped.

    The loop is a large-neighbourhood search.  `reconcile` fixes the free
    counts, `break_cycles` fixes acyclicity without touching them; when it
    gets stuck the matching oscillates inside one small V-cycle, so one pair
    of that cycle is deleted -- the only move that provably kills the cycle --
    and the counts are reconciled again, which re-pairs what the deletion
    freed.  Nothing is reported unless round 65's verifier accepts it.
    """
    rng = random.Random(seed)
    adj = incidence(levels)
    order = sorted(all_faces(levels), key=lambda f: (len(adj[f]), size(f)))
    mate = greedy_match(levels, adj, order)
    mate, gained = augment_all(levels, adj, mate)
    history = []
    for attempt in range(attempts):
        mate, log = reconcile(levels, adj, mate, betti)
        free = unmatched_by_degree(levels, mate)
        if free != list(betti):
            return {"perfect": False, "stage": "reconcile", "free": free,
                    "betti": list(betti), "pairs": len(mate) // 2,
                    "attempt": attempt, "history": history}, None
        low = low_map(mate)
        low, flips, swaps, stuck = break_cycles(low, adj, rng)
        history.append([attempt, flips, swaps, stuck])
        if not stuck:
            report = M.verify_certificate(levels, list(low.items()))
            report["perfect"] = report["critical"] == list(betti)
            report["acyclic"] = True
            report["attempt"] = attempt
            report["flips"] = flips
            report["swaps"] = swaps
            report["moves"] = len(log)
            report["wedge"] = report["perfect"] and M.wedge_condition(report["critical"])
            return report, low
        cycle = M.find_cycle(low)
        if cycle is None:
            fail("stuck without a cycle", attempt)
        victim = cycle[rng.randrange(len(cycle))]
        del low[victim]
        mate = mate_from_low(low)
    return {"perfect": False, "stage": "exhausted", "attempts": attempts,
            "history": history}, None


def facets_of(mask):
    """The codimension-one *faces* of `mask`: the empty face is not a face here.

    levels[0] holds the vertices, so 0 is never a key; leaving it in the
    adjacency lets the augmenting search propose an empty partner, which the
    verifier would then reject.  Dropping it keeps the graph honest.
    """
    out = []
    rest = mask
    while rest:
        bit = rest & -rest
        rest ^= bit
        face = mask ^ bit
        if face:
            out.append(face)
    return out


def find_descent(low, tau, sigma, limit=200):
    """A V-path from the critical cell `tau` down to the critical cell `sigma`.

    Returns the list of pairs (f_i, u_i) with f_1 a facet of tau, u_i = low[f_i]
    and f_{i+1} a facet of u_i, ending with sigma a facet of the last u.
    Returns [] for the trivial path (sigma a facet of tau), None if there is none.
    """
    if sigma & ~tau == 0 and size(tau) == size(sigma) + 1:
        return []
    prev = {tau: None}
    queue = deque([tau])
    while queue:
        u = queue.popleft()
        for f in facets_of(u):
            if f == sigma:
                path = []
                node = u
                while prev[node] is not None:
                    f_prev, u_prev = prev[node]
                    path.append((f_prev, node))
                    node = u_prev
                path.reverse()
                path.append((sigma, u))
                return path
            if f in low:
                nxt = low[f]
                if nxt not in prev and len(prev) < limit:
                    prev[nxt] = (f, u)
                    queue.append(nxt)
    return None


def cancel(low, tau, sigma):
    """Rotate the pairing along a descent path: tau and sigma become matched.

    The rotation covers exactly the same face set plus {sigma, tau}, so the
    pair count rises by one and both critical cells leave the critical set.
    `path` ends with the entry (sigma, u) whose facet is `sigma`; only the
    earlier entries are matched pairs.
    """
    path = find_descent(low, tau, sigma)
    if path is None:
        return None
    out = dict(low)
    body = path[:-1]
    for f, _u in body:
        del out[f]
    if not body:
        out[sigma] = tau
        return out
    out[body[0][0]] = tau
    for i in range(len(body) - 1):
        out[body[i + 1][0]] = body[i][1]
    out[sigma] = body[-1][1]
    return out


def cancel_all(levels, low, adj, verbose=False, limit=200):
    """Cancel critical pairs while acyclicity survives; returns (low, log)."""
    log = []
    for _ in range(limit):
        mate = mate_from_low(low)
        crit = [f for f in all_faces(levels) if f not in mate]
        by_dim = {}
        for f in crit:
            by_dim.setdefault(dim_of(f), []).append(f)
        moved = False
        for d in sorted(by_dim, reverse=True):
            if d == 0 or d - 1 not in by_dim:
                continue
            for tau in by_dim[d]:
                for sigma in by_dim[d - 1]:
                    cand = cancel(low, tau, sigma)
                    if cand is None:
                        continue
                    if M.find_cycle(cand) is not None:
                        continue
                    low = cand
                    log.append([dim_of(sigma), dim_of(tau)])
                    moved = True
                    break
                if moved:
                    break
            if moved:
                break
        if not moved:
            return low, log
    return low, log
