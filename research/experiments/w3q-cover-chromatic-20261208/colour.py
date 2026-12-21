"""Exact and heuristic colouring of the collinearity graph of W(3,q).

chi(q) = minimum number of partial ovoids partitioning the points of W(3,q)
       = chromatic number of the collinearity graph (see cover.py).

Lower bounds:
  (L1) clique bound:  chi >= omega = q+1 (a line is a clique).
  (L2) packing bound: chi >= ceil(v / alpha) = ceil((q+1)(q^2+1) / mu(q)),
       because every colour class is a partial ovoid.
  (L3) ovoid bound (q odd): chi >= q+2, because equality chi = q+1 would force
       every class to be a genuine ovoid (size q^2+1) and W(3,q) has none.

Upper bounds: DSATUR (deterministic restarts) and TabuCol aimed at a target k.
Exactness: colour_exact decides "chi < ub" by exhaustive search; a cap on the
node count makes the result a lower bound only, and the caller records which.
"""


def _bits(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


class Rng:
    """xorshift64*, so runs are reproducible without depending on the stdlib."""

    def __init__(self, seed):
        self.s = (seed * 2862933555777941757 + 3037000493) & 0xFFFFFFFFFFFFFFFF or 1

    def next(self):
        x = self.s
        x ^= (x >> 12) & 0xFFFFFFFFFFFFFFFF
        x ^= (x << 25) & 0xFFFFFFFFFFFFFFFF
        x ^= (x >> 27) & 0xFFFFFFFFFFFFFFFF
        self.s = x & 0xFFFFFFFFFFFFFFFF
        return (self.s * 0x2545F4914F6CDD1D) & 0xFFFFFFFFFFFFFFFF

    def below(self, n):
        return self.next() % n


def dsatur(adj, n, seed=0):
    """DSATUR greedy colouring.  Returns (colour list, number of colours)."""
    rng = Rng(seed + 1)
    col = [-1] * n
    sat = [0] * n
    deg = [_bits(adj[i]) for i in range(n)]
    used = 0
    for _ in range(n):
        best = -1
        bestkey = None
        for i in range(n):
            if col[i] != -1:
                continue
            key = (_bits(sat[i]), deg[i], rng.below(1 << 20))
            if bestkey is None or key > bestkey:
                bestkey = key
                best = i
        c = 0
        while (sat[best] >> c) & 1:
            c += 1
        col[best] = c
        if c + 1 > used:
            used = c + 1
        m = adj[best]
        while m:
            low = m & -m
            j = low.bit_length() - 1
            m ^= low
            if col[j] == -1:
                sat[j] |= 1 << c
    return col, used


def conflicts(adj, col, n):
    tot = 0
    for i in range(n):
        m = adj[i] & ~((1 << (i + 1)) - 1)
        while m:
            low = m & -m
            j = low.bit_length() - 1
            m ^= low
            if col[i] == col[j]:
                tot += 1
    return tot


def tabucol(adj, n, k, seed=0, iters=200000, tenure_base=0.6):
    """Try to k-colour the graph.  Returns a colouring with 0 conflicts or None.

    TabuCol (Hertz & de Werra 1987): repeatedly move a conflicting vertex to the
    colour minimising its resulting conflicts, avoiding recently used
    (vertex, colour) pairs.  Deterministic for a fixed seed.
    """
    base, used = dsatur(adj, n, seed)
    if used <= k:
        return base
    rng = Rng(seed * 7919 + 13)
    col = [c % k for c in base]
    gamma = [[0] * k for _ in range(n)]
    for i in range(n):
        m = adj[i]
        while m:
            low = m & -m
            j = low.bit_length() - 1
            m ^= low
            gamma[i][col[j]] += 1
    cur = conflicts(adj, col, n)
    if cur == 0:
        return col
    tabu = [[0] * k for _ in range(n)]
    best = list(col)
    bestc = cur
    for it in range(1, iters + 1):
        moving = [i for i in range(n) if gamma[i][col[i]] > 0]
        if not moving:
            return col
        v = moving[rng.below(len(moving))]
        cur_best = None
        cur_j = None
        for c in range(k):
            if c == col[v]:
                continue
            if tabu[v][c] > it:
                continue
            d = gamma[v][c] - gamma[v][col[v]]
            if cur_best is None or d < cur_best:
                cur_best = d
                cur_j = c
        if cur_j is None:
            cur_j = rng.below(k)
            while cur_j == col[v]:
                cur_j = rng.below(k)
            cur_best = gamma[v][cur_j] - gamma[v][col[v]]
        old = col[v]
        col[v] = cur_j
        cur += cur_best
        m = adj[v]
        while m:
            low = m & -m
            j = low.bit_length() - 1
            m ^= low
            gamma[j][old] -= 1
            gamma[j][cur_j] += 1
        tabu[v][old] = it + int(tenure_base * len(moving)) + rng.below(10)
        if cur < bestc:
            bestc = cur
            best = list(col)
            if cur == 0:
                return col
    return best if bestc == 0 else None


def colour_exact(adj, n, ub, alpha, node_cap=None, seed=0, warm=None,
                 min_class=0):
    """Decide whether the graph is (ub-1)-colourable, lowering `ub` on success.

    `alpha` is an upper bound on the size of an independent set (the exact
    partial-ovoid number), used for the capacity prune.
    `min_class` is a lower bound on the size of every class.  It is not a
    property of colourings in general: the caller supplies it for a specific k,
    e.g. for W(3,5) a 9-colouring has sizes summing to 156 with each at most 18,
    so every class has at least 156-8*18 = 12 points.
    Returns (best colour count found, colouring or None, exhausted flag).
    """
    best = [ub, warm]
    col = [-1] * n
    sat = [0] * n
    size = [0] * n          # size[c] = number of vertices currently in class c
    nodes = [0]
    deg = [_bits(adj[i]) for i in range(n)]

    def rec(used, remaining, slack):
        """slack = total free capacity of the `used` classes, i.e.
        sum over used c of (alpha - size[c])."""
        if node_cap is not None and nodes[0] >= node_cap:
            return
        nodes[0] += 1
        if remaining == 0:
            if any(size[c] < min_class for c in range(used)):
                return
            if used < best[0]:
                best[0] = used
                best[1] = list(col)
            return
        if used >= best[0]:
            return
        # every class already open must still be able to reach min_class
        for c in range(used):
            if size[c] + remaining < min_class:
                return
        # Sound packing prune: the points still to place either fit into the
        # free capacity of existing classes or need ceil(deficit/alpha) new
        # ones.  The naive bound ceil(remaining/alpha) is UNSOUND here because
        # it ignores that capacity, and prunes colourings that do exist.
        deficit = remaining - slack
        if deficit > 0 and used + (deficit + alpha - 1) // alpha >= best[0]:
            return
        v = -1
        key = None
        for i in range(n):
            if col[i] != -1:
                continue
            k2 = (_bits(sat[i]), deg[i])
            if key is None or k2 > key:
                key = k2
                v = i
        for c in range(min(used + 1, best[0])):
            if (sat[v] >> c) & 1:
                continue
            if c < used and size[c] >= alpha:
                continue        # class already at the packing bound
            touched = []
            col[v] = c
            size[c] += 1
            m = adj[v]
            while m:
                low = m & -m
                j = low.bit_length() - 1
                m ^= low
                if col[j] == -1 and not ((sat[j] >> c) & 1):
                    sat[j] |= 1 << c
                    touched.append(j)
            rec(max(used, c + 1), remaining - 1,
                slack + (alpha - 1 if c == used else -1))
            for j in touched:
                sat[j] &= ~(1 << c)
            col[v] = -1
            size[c] -= 1
            if node_cap is not None and nodes[0] >= node_cap:
                return

    rec(0, n, 0)
    exhausted = node_cap is None or nodes[0] < node_cap
    return best[0], best[1], exhausted
