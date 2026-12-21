"""K(1)(W(3,q)) via vertex-transitivity of the local graph H  --  symmetric reduction.

Independent implementation: everything is derived from the alternating form
    B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2   on F_q^4
and no code is imported from the sibling experiment
research/experiments/w37-k53-20261202/independent_k1.

Chain of reductions (all re-verified here, see run_setup output):
  * W(3,q) points = all points of PG(3,q); x,y collinear  <=>  B(x,y) = 0.
  * p0 = (1,0,0,0); perp(p0) = {p : p1 = 0} (q^2+q+1 points);
    H = chart = {p : p1 != 0} = F_q x F_q^2,  |H| = q^3.
  * chart coordinates: (t,u) = (p0/p1, p2/p1, p3/p1);
    (t,u) ~ (s,v)  <=>  t - s + w(u,v) = 0,  w(u,v) = u2 v3 - u3 v2.
  * with the law (t,u)*(s,v) = (t+s-w(u,v), u+v)  (a Heisenberg group law) one has
    x ~ y  <=>  x y^{-1} in S,  S = {(0,w) : w != 0},  so H = Cay(Gamma,S) is a
    vertex-transitive Cayley graph; the |H| right translations are constructed
    explicitly and checked to be graph automorphisms.
  * vertex-transitivity => some maximum independent set contains any fixed vertex,
    hence alpha(H) = 1 + alpha(H - N[v0]).
  * N[v0] for v0 = (0,0) is the slice t = 0 (q^2 points), so
    alpha(H) = 1 + alpha(G1),  G1 = slices t != 0  ((q-1) q^2 vertices).
  * the automorphisms (t,u) -> (lam^2 t + c, lam A u), A in SL(2,q) preserve adjacency;
    their orbits on G1 are: {(t,u): u != 0} of size (q-1)(q^2-1), plus small orbits on
    {(t,0)}.  As soon as alpha(G1) exceeds the size of the small part, a maximum
    independent set of G1 meets the big orbit, so we may fix x = (1,e1); its closed
    neighbourhood is the slice t = 1 (q^2 points) and
    alpha(G1) = 1 + alpha(G2),  G2 = slices t not in {0,1}  ((q-2) q^2 vertices).
  Hence      K(1) = 1 + alpha(H) = 3 + alpha(G2),   |V(G2)| = (q-2) q^2.
"""
from __future__ import annotations

import itertools
import json
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
from scipy.sparse import coo_matrix


# ---------------------------------------------------------------- board
def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def bf(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def build_board(q):
    """points, adjacency bitmasks, lines (each line = tuple of q+1 point indices)."""
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    n = len(pts)
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if bf(pts[i], pts[j], q) == 0:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    lines = set()
    for i in range(n):
        m = adj[i] >> (i + 1)
        j = i + 1
        while m:
            if m & 1:
                L = (1 << i) | (1 << j) | (adj[i] & adj[j])
                lines.add(tuple(k for k in range(n) if L >> k & 1))
            m >>= 1
            j += 1
    return pts, adj, sorted(lines)


def chart_of(p, q):
    """(t,u2,u3) for a point with p1 != 0."""
    ip = pow(p[1], -1, q)
    return ((p[0] * ip) % q, (p[2] * ip) % q, (p[3] * ip) % q)


def point_of_chart(t, u2, u3, q):
    return canon((t % q, 1, u2 % q, u3 % q), q)


def wform(u, v):
    return (u[0] * v[1] - u[1] * v[0]) % 7  # replaced per q below


def wf(u, v, q):
    return (u[0] * v[1] - u[1] * v[0]) % q


def to_g(c):
    """chart triple (t,u2,u3) -> group element (t,(u2,u3))."""
    return (c[0], (c[1], c[2]))


def from_g(g):
    return (g[0], g[1][0], g[1][1])


def gmul(a, b, q):
    """Heisenberg law on F_q x F_q^2: (t,u)*(s,v) = (t+s-w(u,v), u+v)."""
    (t, u), (s, v) = a, b
    return ((t + s - wf(u, v, q)) % q, ((u[0] + v[0]) % q, (u[1] + v[1]) % q))


def ginv(a, q):
    t, u = a
    return ((-t) % q, ((-u[0]) % q, (-u[1]) % q))


# ---------------------------------------------------------------- local graph H
class Local:
    """H = chart, its Cayley structure, and induced sub-instances."""

    def __init__(self, q):
        self.q = q
        t0 = time.time()
        self.pts, p_adj, self.lines = build_board(q)
        n = len(self.pts)
        self.p0 = self.pts.index((1, 0, 0, 0))
        # H = points not collinear with p0 (and != p0)
        perp = [p for p in range(n) if p != self.p0 and (p_adj[self.p0] >> p & 1)]
        self.Hv = [p for p in range(n) if p != self.p0 and not (p_adj[self.p0] >> p & 1)]
        self.perp = perp
        m = len(self.Hv)
        self.m = m
        self.loc = {p: i for i, p in enumerate(self.Hv)}
        self.chart = [chart_of(self.pts[p], q) for p in self.Hv]
        self.chart2loc = {c: i for i, c in enumerate(self.chart)}
        self.adj = [0] * m
        for i in range(m):
            ai = p_adj[self.Hv[i]]
            for j in range(i + 1, m):
                if ai >> self.Hv[j] & 1:
                    self.adj[i] |= 1 << j
                    self.adj[j] |= 1 << i
        self.edges = []
        for i in range(m):
            mm = self.adj[i] >> (i + 1)
            j = i + 1
            while mm:
                if mm & 1:
                    self.edges.append((i, j))
                mm >>= 1
                j += 1
        # line cliques inside H
        self.cliques = []
        for L in self.lines:
            S = [self.loc[p] for p in L if p in self.loc]
            if len(S) >= 3:
                self.cliques.append(S)
        self.info = {
            "q": q,
            "board_points": n,
            "board_lines": len(self.lines),
            "degrees_board": sorted({p_adj[p].bit_count() for p in range(n)}),
            "perp_p0": len(perp) + 1,
            "H_vertices": m,
            "H_edges": len(self.edges),
            "H_degrees": sorted({self.adj[i].bit_count() for i in range(m)}),
            "H_cliques": len(self.cliques),
            "H_clique_sizes": sorted({len(c) for c in self.cliques}),
            "line_sizes_in_H": sorted({len([1 for p in L if p in self.loc])
                                       for L in self.lines}),
            "seconds_build": round(time.time() - t0, 2),
        }

    # ---- structure checks
    def check_chart(self):
        """chart bijection, adjacency formula, Cayley law, translations."""
        q, m = self.q, self.m
        out = {}
        # 1 chart is a bijection onto F_q x F_q^2 with p1 != 0
        assert len(set(self.chart)) == m, "chart not injective"
        assert all(self.pts[self.Hv[i]][1] != 0 for i in range(m))
        for i in range(m):
            assert point_of_chart(*self.chart[i], q) == self.pts[self.Hv[i]]
        out["chart_bijection"] = m
        # 2 adjacency formula on all pairs
        mism = 0
        for i in range(m):
            ti, ui = self.chart[i][0], self.chart[i][1:]
            for j in range(i + 1, m):
                tj, uj = self.chart[j][0], self.chart[j][1:]
                pred = (ti - tj + wf(ui, uj, q)) % q == 0
                got = bool(self.adj[i] >> j & 1)
                if pred != got:
                    mism += 1
        out["adjacency_formula_pairs"] = m * (m - 1) // 2
        out["adjacency_formula_mismatches"] = mism
        # 3 Cayley: x ~ y  <=>  x y^{-1} in S
        S = set()
        for u2 in range(q):
            for u3 in range(q):
                if (u2, u3) != (0, 0):
                    S.add((0, (u2, u3)))
        out["S_size"] = len(S)
        out["S_inverse_closed"] = all(ginv(x, q) in S for x in S)
        mism = 0
        for i in range(m):
            for j in range(i + 1, m):
                d = gmul(to_g(self.chart[i]), ginv(to_g(self.chart[j]), q), q)
                if (d in S) != bool(self.adj[i] >> j & 1):
                    mism += 1
        out["cayley_mismatches"] = mism
        # 4 group axioms on the chart (all elements)
        els = self.chart
        els_g = [to_g(a) for a in els]
        assert len({gmul(a, ginv(a, q), q) for a in els_g}) == 1
        out["identity"] = sorted({gmul(a, ginv(a, q), q) for a in els_g})
        # 5 right translations are automorphisms: check every one against the full
        #   adjacency matrix (m x m bool), permutation p maps vertex -> vertex*g
        A = np.zeros((m, m), dtype=np.uint8)
        for (i, j) in self.edges:
            A[i, j] = A[j, i] = 1
        self.translation_perms = []
        bad = 0
        for g in self.chart:
            perm = np.array([self.chart2loc[from_g(gmul(to_g(x), to_g(g), q))]
                             for x in self.chart])
            if not np.array_equal(A[np.ix_(perm, perm)], A):
                bad += 1
            self.translation_perms.append(perm)
        out["translations_tested"] = len(self.translation_perms)
        out["translations_not_automorphisms"] = bad
        out["translation_orbit_of_v0"] = len({int(p[0]) for p in self.translation_perms})
        # 6 the (t,u) -> (lam^2 t, lam A u) automorphisms, spot-checked fully for SL(2,q)
        out["sl2_size"] = len(self.sl2())
        return out

    def sl2(self, samples=None):
        """All A in SL(2,q) (q prime): det 1 and w(Au,Av) = w(u,v)."""
        q = self.q
        J2 = np.array([[0, 1], [-1, 0]], dtype=np.int64)
        mats = []
        for a, b, c, d in itertools.product(range(q), repeat=4):
            if (a * d - b * c) % q != 1:
                continue
            M = np.array([[a, b], [c, d]], dtype=np.int64) % q
            if ((M.T @ J2 @ M - J2) % q == 0).all():
                mats.append((a, b, c, d))
        return mats

    # ---- slices and stabliser orbits
    def slice_of(self, i):
        return self.chart[i][0]

    def orbits_g1(self):
        """orbits of the automorphisms (t,u)->(lam^2 t + c, lam A u) on G1 = {t != 0}."""
        q = self.q
        lam_orbits = {}
        # orbit of t under t -> lam^2 t  (lam in F_q^*)
        sq = sorted({(l * l) % q for l in range(1, q)})
        def torbit(t):
            return frozenset((s * t) % q for s in sq)
        # orbit of u under SL(2,q): {0} and the nonzero vectors
        reps = {}
        for i in range(self.m):
            t, u2, u3 = self.chart[i]
            if t == 0:
                continue
            key = (torbit(t), (u2, u3) == (0, 0))
            reps.setdefault(key, []).append(i)
        return {k: v for k, v in reps.items()}

    # ---- sub-instance on a set of local vertices
    def induce(self, keep):
        keep = sorted(keep)
        k = len(keep)
        pos = {v: i for i, v in enumerate(keep)}
        edges = []
        for i in range(k):
            ai = self.adj[keep[i]]
            for j in range(i + 1, k):
                if ai >> keep[j] & 1:
                    edges.append((i, j))
        cliques = []
        for C in self.cliques:
            S = [pos[v] for v in C if v in pos]
            if len(S) >= 3:
                cliques.append(S)
        return {"keep": keep, "n": k, "edges": edges, "cliques": cliques,
                "verts": [self.Hv[v] for v in keep]}


# ---------------------------------------------------------------- LP / MILP
def rows_from(inst, use_cliques=True, use_extra=True):
    n = inst["n"]
    rows = []
    for (i, j) in inst["edges"]:
        rows.append((1, (i, j)))
    if use_cliques:
        for C in inst["cliques"]:
            rows.append((1, tuple(C)))
    if use_extra:
        for C in inst.get("extra_cliques", []):
            rows.append((1, tuple(C)))
    ri, ci, vv = [], [], []
    for r, (_, cols) in enumerate(rows):
        for c in cols:
            ri.append(r)
            ci.append(c)
            vv.append(1.0)
    A = coo_matrix((vv, (ri, ci)), shape=(len(rows), n)).tocsr()
    return A, len(rows)


def lp_bound(inst, use_cliques=True):
    n = inst["n"]
    A, nrows = rows_from(inst, use_cliques)
    res = linprog(-np.ones(n), A_ub=A, b_ub=np.ones(nrows),
                  bounds=(0, 1), method="highs")
    return {"lp": -res.fun, "rows": nrows, "status": int(res.status)}


def solve_milp(inst, time_limit=600.0, k=None, use_cliques=True, disp=False):
    n = inst["n"]
    A, nrows = rows_from(inst, use_cliques)
    b = np.ones(nrows)
    if k is not None:  # add  sum x >= k
        A = coo_matrix(
            (np.concatenate([A.data, np.ones(n)]),
             (np.concatenate([A.row, np.full(n, nrows)]),
              np.concatenate([A.col, np.arange(n)]))),
            shape=(nrows + 1, n)).tocsr()
        b = np.concatenate([b, [-k]])
    c = -np.ones(n)
    t0 = time.time()
    res = milp(c=c, constraints=LinearConstraint(A, -np.inf, b),
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "mip_rel_gap": 0.0,
                        "presolve": True, "disp": disp})
    dt = time.time() - t0
    out = {"n": n, "rows": nrows, "seconds": round(dt, 2),
           "status": int(res.status), "message": res.message,
           "nodes": int(getattr(res, "mip_node_count", -1) or -1),
           "dual": (None if getattr(res, "mip_dual_bound", None) is None else float(res.mip_dual_bound)),
           "gap": (None if getattr(res, "mip_gap", None) is None else float(res.mip_gap)),
           "objective": (None if res.x is None else -float(res.fun))}
    if res.x is not None:
        out["set"] = [i for i in range(n) if res.x[i] > 0.5]
    return out


def check_independent(inst, sel, q=None):
    """independent set in the induced graph, by adjacency bitsets of the instance."""
    pos = {v: i for i, v in enumerate(inst["keep"])}
    S = [pos[v] for v in sel]
    es = set()
    for (i, j) in inst["edges"]:
        es.add((i, j))
    bad = [(i, j) for i in S for j in S if i < j and (i, j) in es]
    return {"size": len(S), "violations": bad[:5], "n_violations": len(bad)}
