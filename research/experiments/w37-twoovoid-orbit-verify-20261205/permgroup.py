"""From-scratch permutation-group machinery for the verification lane.

Nothing here is imported from any other lane.  The algorithms are

  * orbit enumeration with transversals (BFS),
  * a Schreier-Sims chain, built with random Schreier generators and then
    *certified* by the deterministic Schreier test: if every Schreier generator
    sifts to the identity at every level, then the strong generators at level i
    really do generate the pointwise stabiliser G^(i), hence
    |G| = prod_i |orbit_i| exactly (`Chain.verify`),
  * an exhaustive depth-first search for the setwise stabiliser (or for an
    element mapping one point set onto another), pruned only by a *necessary*
    condition, so the search stays exhaustive and the count is exact.

Permutation convention:  p is a tuple with p[x] = image of x.
Composition:            compose(p, q)[x] = q[p[x]]     (apply p, then q).

Sifting convention.  With base b_0..b_{k-1}, transversals T_i (T_i[alpha] = u
with u(b_i) = alpha, u in G^(i)) the map
      g  |-->  (u_0, u_1, ..., u_{k-1}) in T_0 x ... x T_{k-1},
      g = u_0 u_1 ... u_{k-1}   (composition as above)
is a bijection G -> T_0 x ... x T_{k-1} once the chain is complete.  The DFS
below walks exactly this product, so each leaf is one group element.
"""

import random

# ----------------------------------------------------------------- algebra


def identity(n):
    return tuple(range(n))


def compose(p, q):
    """p then q."""
    return tuple(map(q.__getitem__, p))


def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def is_identity(p):
    return all(i == x for i, x in enumerate(p))


def order_of(p, limit=10 ** 6):
    e = identity(len(p))
    cur = e
    for k in range(1, limit + 1):
        cur = compose(cur, p)
        if cur == e:
            return k
    return None


def support(p):
    return [i for i, x in enumerate(p) if x != i]


def word(gens, rng, length):
    g = identity(len(gens[0]))
    for _ in range(length):
        g = compose(g, gens[rng.randrange(len(gens))])
    return g


# ------------------------------------------------------------------ orbits


def orbit_transversal(start, gens, n):
    """dict alpha -> u with u[start] = alpha, u a word in `gens`."""
    tr = {start: identity(n)}
    frontier = [start]
    while frontier:
        nxt = []
        for x in frontier:
            ux = tr[x]
            for g in gens:
                y = g[x]
                if y not in tr:
                    tr[y] = compose(ux, g)
                    nxt.append(y)
        frontier = nxt
    return tr


def orbit_of(start, gens, n):
    return list(orbit_transversal(start, gens, n).keys())


def orbits_of(gens, n):
    """Partition of {0..n-1} into the orbits of <gens>."""
    if not gens:
        return [[x] for x in range(n)]
    seen = [False] * n
    parts = []
    for s in range(n):
        if seen[s]:
            continue
        tr = orbit_transversal(s, gens, n)
        for x in tr:
            seen[x] = True
        parts.append(sorted(tr))
    return parts


# ------------------------------------------------------------------- chain


class Chain:
    """Base / strong generating set chain for a permutation group on n points.

    lev[i] holds strong generators added at level i; the generators available at
    level i are S_i = union_{j >= i} lev[j], and the chain is complete when S_i
    generates G^(i) = the pointwise stabiliser of base[0..i-1] for every i.
    """

    def __init__(self, n):
        self.n = n
        self.base = []
        self.T = []
        self.lev = []

    # -- accessors -------------------------------------------------------
    def strong(self, i):
        out = []
        for j in range(i, len(self.lev)):
            out.extend(self.lev[j])
        return out

    def orbit(self, i):
        return list(self.T[i].keys())

    def order(self):
        r = 1
        for t in self.T:
            r *= len(t)
        return r

    def level_sizes(self):
        return [len(t) for t in self.T]

    # -- building blocks -------------------------------------------------
    def _new_level(self, b):
        self.base.append(b)
        self.T.append({b: identity(self.n)})
        self.lev.append([])

    def _recompute(self, i):
        gens = self.strong(i)
        b = self.base[i]
        self.T[i] = orbit_transversal(b, gens, self.n) if gens else {b: identity(self.n)}

    def _recompute_all(self):
        for i in range(len(self.base)):
            self._recompute(i)

    def sift(self, g, level=0):
        """Strip the transversals from `level` on.  Returns (residue, level)."""
        for i in range(level, len(self.base)):
            img = g[self.base[i]]
            u = self.T[i].get(img)
            if u is None:
                return g, i
            g = compose(g, inverse(u))
        return g, len(self.base)

    def add_residue(self, r):
        """Install a non-identity residue (a word in the current generators)."""
        while True:
            if is_identity(r):
                return False
            res, lv = self.sift(r)
            if is_identity(res):
                return False
            if lv == len(self.base):
                self._new_level(support(res)[0])
                continue
            self.lev[lv].append(res)
            self._recompute(lv)
            return True

    # -- construction ----------------------------------------------------
    def build(self, gens, rng=None, rounds=30, verbose=False):
        rng = rng or random.Random(20261205)
        gens = [g for g in gens if not is_identity(g)]
        if not gens:
            return self
        self._new_level(support(gens[0])[0])
        self.lev[0].extend(gens)
        self._recompute_all()
        # randomised phase: random products, sift, install residues
        stable = 0
        tries = 0
        while stable < rounds:
            tries += 1
            w = word(gens, rng, rng.randrange(2, 12))
            r, _ = self.sift(w)
            if is_identity(r):
                stable += 1
            else:
                self.add_residue(r)
                stable = 0
        # deterministic phase: the full Schreier test, repairing as it goes
        fixes = 0
        while True:
            bad = self._first_bad_schreier()
            if bad is None:
                break
            self.add_residue(bad)
            fixes += 1
        if verbose:
            print("build: levels=%d random_tries=%d repairs=%d" %
                  (len(self.base), tries, fixes))
        return self

    def _first_bad_schreier(self):
        for i in range(len(self.base)):
            self._recompute(i)
        for i in range(len(self.base)):
            tr = self.T[i]
            for g in self.strong(i):
                for alpha, ua in tr.items():
                    beta = g[alpha]
                    if beta not in tr:
                        return g
                    s = compose(compose(ua, g), inverse(tr[beta]))
                    r, _ = self.sift(s, i + 1)
                    if not is_identity(r):
                        return r
        return None

    def verify(self):
        """Deterministic Schreier test; the exact completeness certificate."""
        self._recompute_all()
        for i in range(len(self.base)):
            tr = self.T[i]
            for g in self.strong(i):
                for alpha, ua in tr.items():
                    beta = g[alpha]
                    if beta not in tr:
                        return False, ("orbit not closed", i)
                    s = compose(compose(ua, g), inverse(tr[beta]))
                    r, _ = self.sift(s, i + 1)
                    if not is_identity(r):
                        return False, ("schreier residue", i)
        return True, None

    def random_element(self, rng):
        g = identity(self.n)
        for t in self.T:
            g = compose(g, t[rng.choice(list(t.keys()))])
        return g

    def random_stabiliser_element(self, rng, level):
        """A random element of G^(level) (needs a complete chain)."""
        g = identity(self.n)
        for i in range(level, len(self.base)):
            g = compose(g, self.T[i][rng.choice(list(self.T[i].keys()))])
        return g

    # -- coset helpers ---------------------------------------------------
    def coset_representatives(self, level=0):
        """One g per coset of G^(level) in G, with g(base[level]) = alpha."""
        return dict(self.T[level])


# ------------------------------------------------ exact setwise stabiliser


def orbit_partitions(chain):
    """parts[i] = G^(i)-orbits on the points, ids[i] = per-point block index."""
    parts, ids = [], []
    k = len(chain.base)
    for i in range(k + 1):
        prt = orbits_of(chain.strong(i), chain.n) if i < k else [[x] for x in range(chain.n)]
        tab = [0] * chain.n
        for b, blk in enumerate(prt):
            for x in blk:
                tab[x] = b
        parts.append(prt)
        ids.append(tab)
    return parts, ids


def _counts(cur, tab, nblocks):
    c = [0] * nblocks
    for x in cur:
        c[tab[x]] += 1
    return tuple(c)


def _inverse_transversals(chain):
    """invT[i][alpha] = T[i][alpha]^{-1}; the DFS pushes forward with these.

    Rationale: with base b_0..b_{k-1} and transversals T_i subset G^(i) (u(b_i)
    = alpha), every g in G is uniquely g = u_0 u_1 ... u_{k-1} in the *usual*
    group composition (u_{k-1} applied first).  Hence g^{-1} = u_{k-1}^{-1} ...
    u_0^{-1} is obtained by applying u_0^{-1}, then u_1^{-1}, ..., in that order,
    which is exactly the forward order of a depth-first recursion.
    So the DFS walks the same product but builds g^{-1}; the leaf condition
    g^{-1}(X) = S is equivalent to g(S) = X.
    """
    return [{a: inverse(u) for a, u in t.items()} for t in chain.T]


def stabiliser(chain, S, limit=None, collect=False):
    """|Stab_G(S)| by an exhaustive DFS over the transversal product.

    Every leaf of the DFS is one group element, so the number of successful
    leaves is exactly |Stab_G(S)|.  The only prune is the necessary condition
    that the current image of S meets every G^(level)-orbit exactly as often as
    S does -- no solution is ever discarded.
    """
    parts, ids = orbit_partitions(chain)
    invT = _inverse_transversals(chain)
    k = len(chain.base)
    n = chain.n
    S = tuple(S)
    target = [_counts(S, ids[i], len(parts[i])) for i in range(k + 1)]
    found = []
    nodes = [0]

    def dfs(level, cur):
        nodes[0] += 1
        if limit is not None and nodes[0] > limit:
            raise RuntimeError("node limit exceeded")
        if _counts(cur, ids[level], len(parts[level])) != target[level]:
            return 0
        if level == k:
            if collect:
                found.append(cur)
            return 1
        total = 0
        T = invT[level]
        for alpha in T:
            total += dfs(level + 1, tuple(map(T[alpha].__getitem__, cur)))
        return total

    cnt = dfs(0, S)
    return (cnt, nodes[0], found) if collect else (cnt, nodes[0])


def find_mapping(chain, start, goal, limit=None):
    """Exhaustive search for g in G with g(start) == goal.

    Returns (witness or None, nodes).  A None witness *proves* that the two
    point sets are in different orbits, because the prune only discards
    impossible branches.
    """
    parts, ids = orbit_partitions(chain)
    invT = _inverse_transversals(chain)
    k = len(chain.base)
    n = chain.n
    start = tuple(start)
    goal = set(goal)
    target = [_counts(goal, ids[i], len(parts[i])) for i in range(k + 1)]
    nodes = [0]

    def dfs(level, cur):
        nodes[0] += 1
        if limit is not None and nodes[0] > limit:
            raise RuntimeError("node limit exceeded")
        if _counts(cur, ids[level], len(parts[level])) != target[level]:
            return None
        if level == k:
            return () if set(cur) == goal else None
        T = invT[level]
        for alpha in T:
            got = dfs(level + 1, tuple(map(T[alpha].__getitem__, cur)))
            if got is not None:
                return (alpha,) + got
        return None

    got = dfs(0, start)
    if got is None:
        return None, nodes[0]
    # The DFS builds h = g^{-1} by applying u_0^{-1}, u_1^{-1}, ... in that order,
    # so h = (u_0 u_1 ... u_{k-1})^{-1} and h(start) == goal is the witness.
    w = identity(n)
    for level, alpha in enumerate(got):
        w = compose(w, invT[level][alpha])
    assert set(map(w.__getitem__, start)) == goal, "witness failed the check"
    return w, nodes[0]
