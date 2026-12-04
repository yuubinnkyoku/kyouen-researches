"""Sp(4,7) acting on the 400 points of W(3,7): matrices, permutations, BSGS.

Written from scratch for this lane.

Conventions
-----------
* vectors of F_7^4: 4-tuples; B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2 (mod 7).
* permutation p: p[x] = image of x.  Composition: comp(a,b)[x] = b[a[x]].
* matrices act on point vectors: v -> normalise(M v).

The BSGS (base / strong generating set) below uses the nested-generator
formulation: `G[j]` holds strong generators that fix base[0..j-1]; the
generators available at level i are S_i = union_{j>=i} G[j], and S_i is
required to generate the pointwise stabiliser G^(i) of base[0..i-1] exactly.
Schreier's lemma supplies generators of G^(i+1) from those of G^(i); any
residue that does not sift away is installed at the level where it belongs,
and `close()` iterates to a fixpoint.  `verify()` re-runs the whole Schreier
test independently and is the certificate that |G| = prod |orbit_i|.
"""
import random

Q = 7
N = 400

# ---------------------------------------------------------------- vectors

def vnorm(v):
    for c in v:
        c %= 7
        if c:
            inv = pow(c, -1, 7)
            return tuple((x * inv) % 7 for x in v)
    raise ValueError("zero vector")


def Bv(x, y):
    return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % 7


J = ((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1), (0, 0, -1, 0))


def matmul(A, Bm):
    return tuple(tuple(sum(A[i][k] * Bm[k][j] for k in range(4)) % 7 for j in range(4))
                 for i in range(4))


def matvec(A, v):
    return tuple(sum(A[i][k] * v[k] for k in range(4)) % 7 for i in range(4))


def is_symplectic(A):
    AT = tuple(tuple(A[j][i] for j in range(4)) for i in range(4))
    return matmul(matmul(AT, J), A) == tuple(tuple(x % 7 for x in row) for row in J)


def transvection(v, c=1):
    Jv = [sum(J[i][k] * v[k] for k in range(4)) % 7 for i in range(4)]
    return tuple(tuple(((1 if i == j else 0) + c * v[i] * Jv[j]) % 7 for j in range(4))
                 for i in range(4))


def diag_sympl(a, b):
    return ((a % 7, 0, 0, 0), (0, pow(a, -1, 7), 0, 0),
            (0, 0, b % 7, 0), (0, 0, 0, pow(b, -1, 7)))


def swap_blocks():
    return ((0, 0, 1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (0, 1, 0, 0))


# ------------------------------------------------------------ permutations

def matrix_perm(M, points, idx=None):
    if idx is None:
        idx = {p: i for i, p in enumerate(points)}
    return tuple(idx[vnorm(matvec(M, v))] for v in points)


def identity(n=N):
    return tuple(range(n))


def comp(a, b):
    return tuple(map(b.__getitem__, a))


def inv(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def is_id(a):
    return all(i == x for i, x in enumerate(a))


def orbit_transversal(b, gens, n=N):
    tr = {b: identity(n)}
    frontier = [b]
    while frontier:
        new = []
        for x in frontier:
            ux = tr[x]
            for g in gens:
                y = g[x]
                if y not in tr:
                    tr[y] = comp(ux, g)
                    new.append(y)
        frontier = new
    return tr


def orbit_of(b, gens, n=N):
    return set(orbit_transversal(b, gens, n))


# ---------------------------------------------------------------- BSGS

class BSGS:
    def __init__(self, n=N):
        self.n = n
        self.base = []
        self.G = []        # G[j]: strong generators fixing base[0..j-1]
        self.T = []
        self.orbits = []
        self.passes = 0

    # -- accessors --------------------------------------------------------
    def strong(self, i):
        out = []
        for j in range(i, len(self.G)):
            out.extend(self.G[j])
        return out

    def _recompute(self, i):
        b = self.base[i]
        gens = self.strong(i)
        tr = orbit_transversal(b, gens, self.n) if gens else {b: identity(self.n)}
        self.T[i] = tr
        self.orbits[i] = list(tr.keys())

    def _new_level(self, b):
        self.base.append(b)
        self.G.append([])
        self.T.append({b: identity(self.n)})
        self.orbits.append([b])

    # -- sifting ----------------------------------------------------------
    def sift(self, g, level=0):
        for i in range(level, len(self.base)):
            img = g[self.base[i]]
            tr = self.T[i]
            if img in tr:
                g = comp(g, inv(tr[img]))
            else:
                return g, i
        return g, len(self.base)

    def _schreier(self, i):
        tr = self.T[i]
        out = []
        for g in self.strong(i):
            for alpha, ua in tr.items():
                beta = g[alpha]
                ub = tr[beta]
                s = comp(comp(ua, g), inv(ub))
                if not is_id(s):
                    out.append(s)
        return out

    # -- main loop --------------------------------------------------------
    def add_generator(self, g):
        if is_id(g):
            return
        if not self.base:
            b = next(x for x in range(self.n) if g[x] != x)
            self._new_level(b)
        self.G[0].append(g)
        self.close()

    def close(self, max_passes=10000):
        """Iterate recomputation + Schreier insertion until no residue appears."""
        for _ in range(max_passes):
            self.passes += 1
            for i in range(len(self.base)):
                self._recompute(i)
            installed = False
            for i in range(len(self.base)):
                for s in self._schreier(i):
                    r, L = self.sift(s, i + 1)
                    if is_id(r):
                        continue
                    if L == len(self.base):
                        cand = [x for x in range(self.n) if r[x] != x and x not in self.base]
                        if not cand:
                            raise RuntimeError("cannot extend base: residue moves only base points")
                        self._new_level(cand[0])
                        L = len(self.base) - 1
                    self.G[L].append(r)
                    installed = True
                    break
                if installed:
                    break
            if not installed:
                return self
        raise RuntimeError("close() did not converge")

    def order(self):
        r = 1
        for o in self.orbits:
            r *= len(o)
        return r

    def verify(self):
        """Deterministic completeness certificate: with the transversals of the
        final chain, every Schreier generator must sift to the identity."""
        for i in range(len(self.base)):
            self._recompute(i)
        for i in range(len(self.base)):
            tr = self.T[i]
            for g in self.strong(i):
                for alpha, ua in tr.items():
                    beta = g[alpha]
                    if beta not in tr:
                        return False, ("orbit-closed", i)
                    s = comp(comp(ua, g), inv(tr[beta]))
                    r, L = self.sift(s, i + 1)
                    if not is_id(r):
                        return False, (i, L)
        return True, None

    # -- derived structures ----------------------------------------------
    def stabilizer_orbits(self, i):
        """Orbits of G^(i) on the points."""
        if i >= len(self.base):
            return [tuple([x]) for x in range(self.n)]
        gens = self.strong(i)
        if not gens:
            return [tuple([x]) for x in range(self.n)]
        seen = [False] * self.n
        parts = []
        for s in range(self.n):
            if seen[s]:
                continue
            tr = orbit_transversal(s, gens, self.n)
            for x in tr:
                seen[x] = True
            parts.append(tuple(sorted(tr)))
        return parts

    def orbit_sizes(self):
        return [len(o) for o in self.orbits]

    def random_element(self, rng, length=20):
        g = identity(self.n)
        for _ in range(length):
            i = rng.randrange(len(self.base))
            g = comp(g, self.T[i][rng.choice(self.orbits[i])])
        return g


# ------------------------------------------------- set stabilizer / search

def _orbit_id_table(bsgs, level):
    parts = bsgs.stabilizer_orbits(level)
    tab = [0] * bsgs.n
    for k, part in enumerate(parts):
        for x in part:
            tab[x] = k
    return tab, parts


def _counts(sub, tab):
    c = {}
    for x in sub:
        k = tab[x]
        c[k] = c.get(k, 0) + 1
    return c


def _prep(bsgs, S):
    """Orbit-id tables for every level plus the per-level counts of S."""
    levels = len(bsgs.base)
    oid = [_orbit_id_table(bsgs, lv)[0] for lv in range(levels + 1)]
    cntS = [_counts(S, oid[lv]) for lv in range(levels + 1)]
    return oid, cntS


def find_element_mapping(bsgs, S, Tset, node_limit=None):
    """Search g in the group with set(S)^g == set(Tset); witness or None.

    Exhaustive DFS over the base/transversal decomposition g = u_0 o ... o u_{k-1}.
    At a node the partial element is acc = u_0 o ... o u_{lv-1} and the still
    undetermined factor h = u_lv o ... o u_{k-1} lies in G^(lv), so
        g(S) = Tset  <=>  h(S) = acc^{-1}(Tset) =: cur.
    Since h preserves every orbit of G^(lv), the counts of S and cur in those
    orbits must agree: an exact (necessary) prune.  Hence a None return proves
    that S and Tset lie in different orbits of the group.
    """
    S = list(S)
    Tset = list(Tset)
    oid, cntS = _prep(bsgs, S)
    nodes = [0]
    k = len(bsgs.base)

    def dfs(acc, cur, lv):
        nodes[0] += 1
        if node_limit is not None and nodes[0] > node_limit:
            raise RuntimeError("node limit hit")
        if _counts(cur, oid[lv]) != cntS[lv]:
            return None
        if lv == k:
            return acc if set(cur) == set(S) else None
        for alpha in bsgs.orbits[lv]:
            u = bsgs.T[lv][alpha]
            ui = inv(u)
            cur2 = [ui[y] for y in cur]
            got = dfs(comp(u, acc), cur2, lv + 1)
            if got is not None:
                return got
        return None

    w = dfs(identity(bsgs.n), Tset, 0)
    return w, nodes[0]


def stabilizer_elements(bsgs, S, cap=200000):
    """All g with S^g == set(S): exhaustive DFS with the exact prune above."""
    S = list(S)
    Sset = set(S)
    oid, cntS = _prep(bsgs, S)
    k = len(bsgs.base)
    found = []

    def dfs(acc, cur, lv):
        if _counts(cur, oid[lv]) != cntS[lv]:
            return
        if lv == k:
            if set(cur) == Sset:
                found.append(acc)
                if len(found) > cap:
                    raise RuntimeError("stabiliser cap")
            return
        for alpha in bsgs.orbits[lv]:
            u = bsgs.T[lv][alpha]
            ui = inv(u)
            dfs(comp(u, acc), [ui[y] for y in cur], lv + 1)

    dfs(identity(bsgs.n), S, 0)
    return found
