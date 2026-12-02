"""Level-cover experiment for K(1)(W(3,7)) = 1 + alpha(H').

H' vertices: (t, u) with t in F_q^*, u in F_q^2 ; (t,u) ~ (s,v) iff t - s + w(u,v) = 0,
w(u,v) = u1*v2 - u2*v1.  q = 7 gives 294 vertices.
"Levels" L_t = {(t,u) : u} (49 points each).  For a set A of levels,
    f(A) = alpha( H'[ union_{t in A} L_t ]).
Level-cover LP: min sum_A lam_A f(A)  s.t.  sum_{A ni t} lam_A >= 1 (all t), lam >= 0.

Everything here is exact finite computation.  alpha is computed by 0/1 ILP
(HiGHS through scipy.optimize.milp) with *valid strengthening* constraints, so the
optimum is a proven value, not a heuristic one.
"""

import itertools
import numpy as np
from scipy.sparse import csr_matrix
from scipy.optimize import milp, LinearConstraint, Bounds

# ---------------------------------------------------------------- field tools
def mulmod(a, b, q):
    return (a * b) % q


def wform(u, v, q):
    """Symplectic form on F_q^2."""
    return (u[0] * v[1] - u[1] * v[0]) % q


def inv_mod(a, q):
    return pow(a % q, q - 2, q)


def levels(q):
    return list(range(1, q))


def direction_table(q):
    """One representative per 1-dimensional subspace of F_q^2 (q+1 of them)."""
    reps = [(1, a) for a in range(q)] + [(0, 1)]
    assert len(reps) == q + 1
    return reps


def which_direction(u, q):
    """index of the 1-space spanned by nonzero u in direction_table order.
    (1,a) -> a  (0<=a<q);  (0,1) -> q.  Hence indices 0..q."""
    assert u != (0, 0)
    if u[0] % q != 0:
        a = (u[1] * inv_mod(u[0], q)) % q
        return a            # (1,a)
    return q                # (0,1)


# ---------------------------------------------------------------- graph build
class HGraph:
    """H' (or the q-analogue) with levels and fibres."""

    def __init__(self, q=7):
        self.q = q
        self.levels = levels(q)                       # 1..q-1
        self.vs = [(t, (a, b))
                   for t in self.levels
                   for a in range(q) for b in range(q)]
        self.index = {v: i for i, v in enumerate(self.vs)}
        self.n = len(self.vs)
        q_ = q
        adj = [0] * self.n
        for i, (t, u) in enumerate(self.vs):
            m = 0
            for s in self.levels:
                d = (s - t) % q_
                for a in range(q_):
                    for b in range(q_):
                        v = (a, b)
                        if v == u and s == t:
                            continue
                        if (wform(u, v, q_) - d) % q_ == 0:
                            m |= 1 << self.index[(s, v)]
            adj[i] = m
        self.adj = adj
        self.deg = [bin(m).count("1") for m in adj]

    # -- basic structural invariants -------------------------------------
    def edge_list(self):
        E = []
        for i, m in enumerate(self.adj):
            mm = m >> (i + 1)
            j = i + 1
            while mm:
                if mm & 1:
                    E.append((i, j))
                mm >>= 1
                j += 1
        return E

    def level_of(self, i):
        return self.vs[i][0]

    def level_vertices(self):
        out = {t: [] for t in self.levels}
        for i, (t, u) in enumerate(self.vs):
            out[t].append(i)
        return out

    def fibre_vertices(self):
        """fibres {(t,u) : t} -- one point per level, fixed u."""
        out = {}
        for i, (t, u) in enumerate(self.vs):
            out.setdefault(u, []).append(i)
        return out

    # -- induced subgraph on a set of levels -----------------------------
    def sub(self, lv):
        lv = sorted(lv)
        keep = [i for i, (t, u) in enumerate(self.vs) if t in lv]
        pos = {i: k for k, i in enumerate(keep)}
        sub_adj = []
        for i in keep:
            m = 0
            mm = self.adj[i]
            for k, j in enumerate(keep):
                if (mm >> j) & 1:
                    m |= 1 << k
            sub_adj.append(m)
        return keep, sub_adj


# ---------------------------------------------------------------- MIS by ILP
def mis_ilp(sub_adj, per_cell_cliques=None, level_caps=None, time_limit=600.0,
            extra_rows=None, verbose=False):
    """Exact maximum independent set of the graph given by adjacency bitsets.

    Valid strengthening rows (all implied by the edge rows):
      * per clique rows  sum_{v in C} x_v <= 1   (C = a clique, e.g. a direction class)
      * per level rows   sum_{v in L} x_v <= cap
    Returns (value, chosen_list, status_string).
    """
    n = len(sub_adj)
    rows, cols, vals = [], [], []
    rhs = []
    r = 0
    for i, m in enumerate(sub_adj):
        mm = m >> (i + 1)
        j = i + 1
        while mm:
            if mm & 1:
                rows += [r, r]
                cols += [i, j]
                vals += [1.0, 1.0]
                rhs.append(1.0)
                r += 1
            mm >>= 1
            j += 1
    if per_cell_cliques:
        for C in per_cell_cliques:
            for v in C:
                rows.append(r)
                cols.append(v)
                vals.append(1.0)
            rhs.append(1.0)
            r += 1
    if level_caps:
        for cap, L in level_caps:
            for v in L:
                rows.append(r)
                cols.append(v)
                vals.append(1.0)
            rhs.append(float(cap))
            r += 1
    if extra_rows:
        for (idx, coef, ub) in extra_rows:
            for v, c in zip(idx, coef):
                rows.append(r)
                cols.append(v)
                vals.append(float(c))
            rhs.append(float(ub))
            r += 1
    A = csr_matrix((vals, (rows, cols)), shape=(r, n))
    lc = [LinearConstraint(A, -np.inf, np.array(rhs))]
    res = milp(c=-np.ones(n), constraints=lc,
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "disp": verbose})
    if res.x is None:
        return None, None, f"status={res.status} {res.message}"
    x = np.round(res.x).astype(int)
    # verify feasibility in exact integer arithmetic
    assert all(x[i] + x[j] <= 1 for i in range(n) for j in range(i + 1, n)
               if (sub_adj[i] >> j) & 1), "ILP solution not independent!"
    chosen = [i for i in range(n) if x[i]]
    return int(x.sum()), chosen, f"status={res.status} {res.message}"


def alpha_levels(H, lv, time_limit=600.0, cap=True, verbose=False):
    """alpha of the subgraph induced by the union of the levels in lv (exact)."""
    keep, sub_adj = H.sub(lv)
    q = H.q
    dtab = direction_table(q)
    # direction classes: vertices of this level with the same 1-space
    cells_all = []
    for t in sorted(lv):
        for d in range(len(dtab)):
            cells_all.append([])
    cell_of = {}
    for k, i in enumerate(keep):
        t, u = H.vs[i]
        if u == (0, 0):
            continue                      # zero vector: adjacent to all of its level
        c = (sorted(lv).index(t), which_direction(u, q))
        cell_of.setdefault(c, []).append(k)
    cliques = [v for v in cell_of.values() if len(v) > 1]
    lev = {}
    for k, i in enumerate(keep):
        lev.setdefault(H.vs[i][0], []).append(k)
    caps = []
    if cap:
        caps = [(q + 1, L) for L in lev.values()]
    return mis_ilp(sub_adj, cliques, caps, time_limit=time_limit, verbose=verbose), keep


# ---------------------------------------------------------------- group action
def gl2_matrices(q, det_target):
    out = []
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    if (a * d - b * c) % q == det_target:
                        out.append((a, b, c, d))
    return out


def apply_sym(sig, A, t, u, q):
    a, b, c, d = A
    return ((sig * t) % q, ((a * u[0] + b * u[1]) % q, (c * u[0] + d * u[1]) % q))


def verify_symmetry(H, sig, A):
    """check that (t,u) -> (sig t, A u) is an automorphism of H' (det A == sig)."""
    q = H.q
    assert (A[0] * A[3] - A[1] * A[2]) % q == sig % q
    perm = [H.index[apply_sym(sig, A, t, u, q)] for (t, u) in H.vs]
    # adjacency matrix preserved as a set
    for i, (t, u) in enumerate(H.vs):
        m = H.adj[i]
        pi = perm[i]
        target = H.adj[pi]
        while m:
            j = (m & -m).bit_length() - 1
            m &= m - 1
            if not ((target >> perm[j]) & 1):
                return False
    return True


def orbit_reps(k, q=7):
    """orbits of k-subsets of the levels under t -> sigma t (sigma in F_q^*)."""
    seen = {}
    for S in itertools.combinations(levels(q), k):
        orb = frozenset(tuple(sorted((s * sig) % q for s in S)) for sig in levels(q))
        canon = min(orb)
        seen.setdefault(canon, []).append(S)
    return {c: sorted(v) for c, v in seen.items()}
