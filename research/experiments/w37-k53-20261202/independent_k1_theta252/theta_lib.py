"""Graphs H, H', M = H'' for W(3,q) and the Lovasz-theta SDP, from scratch.

Definitions (all built from the chart form of the local graph of W(3,q) at a point):

  H(q)  = {(t,u) : t in F_q, u in F_q^2},   (t,u) ~ (s,v)  <=>  t - s + w(u,v) = 0 (mod q)
          w(u,v) = u1 v2 - u2 v1.   |H| = q^3, regular of degree q^2 - 1.
  H'(q) = {t != 0}   (induced),        |H'| = q^2 (q-1)
  M(q)  = H' - N_{H'}[v0], v0 with u0 != 0,  |M| = q^2(q-1) - q^2

The chart form is the one verified in ../independent_k1_294/SUMMARY.md (0 adjacency
mismatches against the coordinate build of W(3,q), p0 = board label 0).

theta(G) is computed from Lovasz's eigenvalue form

  theta(G) = min { lambda_max(A) : A symmetric, A_ij = 1 for i = j or {i,j} not in E }.

Certified use: if S is independent then A[S] = J_|S| (all-ones), so by Cauchy
interlacing  lambda_max(A) >= lambda_max(A[S]) = |S|.  Hence |S| <= lambda_max(A)
for EVERY feasible A -- this is an elementary proof, not a citation.

Author: independent sub-agent, 2026-12-03.
"""
from __future__ import annotations

import itertools

import numpy as np


# ---------------------------------------------------------------- graph build
def w(u, v):
    return u[0] * v[1] - u[1] * v[0]


def build_H(q):
    """H(q): vertices (t,u).  Returns (verts, adj list of sets, index map)."""
    verts = [(t, u) for t in range(q) for u in itertools.product(range(q), repeat=2)]
    idx = {vx: i for i, vx in enumerate(verts)}
    n = len(verts)
    adj = [set() for _ in range(n)]
    for i in range(n):
        t, u = verts[i]
        for j in range(n):
            if i == j:
                continue
            s, v = verts[j]
            if (t - s + w(u, v)) % q == 0:
                adj[i].add(j)
    return verts, adj, idx


def build_Hprime(q):
    """H'(q): induced subgraph on t != 0."""
    verts, adj, idx = build_H(q)
    keep = [i for i, (t, u) in enumerate(verts) if t % q != 0]
    remap = {old: new for new, old in enumerate(keep)}
    V2 = [verts[i] for i in keep]
    A2 = [set(remap[j] for j in adj[i] if j in remap) for i in keep]
    return V2, A2, remap


def build_M(q, v0_u=(1, 0), v0_t=1):
    """M(q) = H' - N_{H'}[v0] for v0 = (v0_t, v0_u) with v0_u != 0."""
    V, A, remap = build_Hprime(q)
    idx = {vx: i for i, vx in enumerate(V)}
    v0 = idx[(v0_t % q, v0_u)]
    closed = {v0} | A[v0]
    keep = [i for i in range(len(V)) if i not in closed]
    r2 = {old: new for new, old in enumerate(keep)}
    VM = [V[i] for i in keep]
    AM = [set(r2[j] for j in A[i] if j in r2) for i in keep]
    return VM, AM, v0


def edges_of(A):
    return [(i, j) for i in range(len(A)) for j in sorted(A[i]) if i < j]


def adj_matrix(A):
    n = len(A)
    M = np.zeros((n, n), dtype=np.float64)
    for i in range(n):
        for j in A[i]:
            M[i, j] = 1.0
    return M


def complement_adj(A):
    n = len(A)
    return [set(range(n)) - A[i] - {i} for i in range(n)]


# ---------------------------------------------------------- independent sets
def greedy_mis(A, rng, order=None):
    """Randomised greedy independent set + 1-swap improvement (bitmask free)."""
    n = len(A)
    perm = rng.permutation(n) if order is None else np.asarray(order)
    blocked = np.zeros(n, dtype=bool)
    S = []
    for v in perm:
        if not blocked[v]:
            S.append(int(v))
            blocked[v] = True
            for u in A[v]:
                blocked[u] = True
    # greedy augment: add any vertex that can be added, drop nothing
    improved = True
    while improved:
        improved = False
        inS = np.zeros(n, dtype=bool)
        inS[S] = True
        for v in rng.permutation(n):
            if inS[v]:
                continue
            if not any(inS[u] for u in A[v]):
                S.append(int(v))
                inS[v] = True
                improved = True
    return S


def local_search_mis(A, rng, iters=200, target=None):
    """(1,2)-swap local search: try to grow a maximal independent set."""
    n = len(A)
    best = []
    for trial in range(iters):
        S = greedy_mis(A, rng)
        # 2-for-1 swaps and direct insertions
        for _ in range(60):
            inS = np.zeros(n, dtype=bool)
            inS[S] = True
            cand = [v for v in range(n) if not inS[v] and not any(inS[u] for u in A[v])]
            if cand:
                S = S + [cand[rng.integers(len(cand))]]
                continue
            moved = False
            out = [v for v in range(n) if not inS[v]]
            rng.shuffle(out)
            for v in out[:120]:
                # vertices of S blocking v
                blockers = [u for u in A[v] if inS[u]]
                if len(blockers) == 0:
                    S = S + [v]
                    moved = True
                    break
                if len(blockers) <= 2:
                    rest = [u for u in S if u not in blockers]
                    ok = all(not any(A[z][u] if False else (u in A[z]) for u in rest) for z in [v])
                    if ok:
                        S = rest + [v]
                        moved = True
                        break
            if not moved:
                break
        if len(S) > len(best):
            best = S
            if target is not None and len(best) >= target:
                break
    return best


def is_independent(A, S):
    Sset = set(S)
    for v in S:
        if A[v] & Sset:
            return False
    return True


# ------------------------------------------------------------- theta via SDP
def theta_setup(A):
    """Return (n, E1, E2) with E the free (edge) positions of the theta SDP."""
    n = len(A)
    E = edges_of(A)
    E1 = np.array([e[0] for e in E], dtype=np.int64)
    E2 = np.array([e[1] for e in E], dtype=np.int64)
    return n, E1, E2


def A_of_x(n, E1, E2, x):
    """Assemble A = J_ones_on_(diag or nonedge) + sum_e x_e (e_i e_j^T + e_j e_i^T)."""
    Ann = np.ones((n, n), dtype=np.float64)      # all ones == 1 on diag and non-edges
    np.fill_diagonal(Ann, 1.0)
    if len(E1):
        Ann[E1, E2] = x
        Ann[E2, E1] = x
    return Ann


def lam_max(A):
    return float(np.linalg.eigvalsh(A)[-1])


def theta_minmax(A, beta_sched=(8, 32, 128, 512, 2048, 8192), iters=250,
                 verbose=False, x0=None, seed=0):
    """Lovasz theta by smoothed eigenvalue minimisation (min lambda_max form).

    Returns (theta_ub, A_best, history).  theta_ub = min over iterates of
    lambda_max(A), always a *valid* upper bound on alpha (any feasible A gives one).
    """
    from scipy.optimize import minimize
    n, E1, E2 = theta_setup(A)
    m = len(E1)
    x = np.zeros(m) if x0 is None else x0.copy()
    best_lam = np.inf
    best_x = x.copy()
    hist = []
    for beta in beta_sched:
        def fg(xx):
            M = A_of_x(n, E1, E2, xx)
            wv, V = np.linalg.eigh(M)
            lm = wv[-1]
            z = beta * (wv - lm)
            p = np.exp(z)
            p /= p.sum()
            W = V * p                     # scale columns
            g = 2.0 * np.einsum('ij,ij->i', W[E1], V[E2])
            f = (lm + np.log(p.sum() * 0 + 1.0) / beta) + np.log(np.exp(z).sum()) / beta
            return f, g
        res = minimize(fg, x, jac=True, method='L-BFGS-B',
                       options={'maxiter': iters, 'maxfun': 4 * iters + 10,
                                'ftol': 1e-14, 'gtol': 1e-12})
        x = res.x
        M = A_of_x(n, E1, E2, x)
        lm = lam_max(M)
        hist.append((beta, lm))
        if lm < best_lam:
            best_lam, best_x = lm, x.copy()
        if verbose:
            print(f"  beta={beta:7d} lam_max={lm:.10f}", flush=True)
    # polish: pure subgradient on lambda_max itself
    M = A_of_x(n, E1, E2, best_x)
    wv, V = np.linalg.eigh(M)
    prop = (np.abs(wv[-1] - wv) < 1e-9).sum()      # multiplicity of the top eigenvalue
    t = 0.5
    for k in range(400):
        M = A_of_x(n, E1, E2, x)
        wv, V = np.linalg.eigh(M)
        lm = wv[-1]
        if lm < best_lam - 1e-12:
            best_lam, best_x = lm, x.copy()
        g = 2.0 * np.einsum('ij,ij->i', V[E1, -1:], V[E2, -1:])
        gn = np.linalg.norm(g)
        if gn == 0:
            break
        x = x - t * g / gn
        t *= 0.995
    M = A_of_x(n, E1, E2, best_x)
    lm = lam_max(M)
    if lm < best_lam:
        best_lam = lm
    return best_lam, A_of_x(n, E1, E2, best_x), hist


def theta_primal_check(A, A_opt):
    """Primal-side sanity: X = projector on top eigenspace; report <J,X>, feasibility."""
    wv, V = np.linalg.eigh(A_opt)
    top = V[:, np.abs(wv - wv[-1]) < 1e-7]
    m = top.shape[1]
    X = top @ top.T / m
    val = X.sum()
    E = edges_of(A)
    if E:
        E1 = np.array([e[0] for e in E]); E2 = np.array([e[1] for e in E])
        maxedge = float(np.abs(X[E1, E2]).max())
    else:
        maxedge = 0.0
    return float(val), m, maxedge
