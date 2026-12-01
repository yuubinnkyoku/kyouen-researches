"""Fibre model of H (chart x1 != 0) for W(3,q), q odd prime.

H = F_q x F_q^2, points (t,u), u=(u2,u3); (t,u) ~ (s,v) iff t - s + w(u,v) = 0,
w(u,v) = u2*v3 - u3*v2.  Fibres F_u = {(t,u) : t in F_q} are independent sets of
size q, and for u != v the adjacencies between F_u and F_v form a perfect
matching (s = t + w(u,v)).

Independent set  <=>  sets T_u subset F_q with
   (T_u + w(u,v)) cap T_v = empty   for all u != v.
Since t -> t + w(u,v) is a bijection this implies |T_u| + |T_v| <= q.

Pencils: nonzero u split into q+1 lines (pencils) through 0 in F_q^2; inside a
pencil w == 0, so the T_u there are pairwise disjoint.

This module verifies all of that from scratch, and provides:
  * brute-force / DFS exact alpha for tiny q,
  * the pair-of-pencils exact bound (used as a B&B bound),
  * a reference DP/B&B in pure Python (validation oracle).
"""

from __future__ import annotations

import itertools
import json
import sys


# ---------------------------------------------------------------- basic model
def w(u, v):
    return u[0] * v[1] - u[1] * v[0]


class Chart:
    def __init__(self, q):
        assert q >= 2
        self.q = q
        self.fibres = [(a, b) for a in range(q) for b in range(q)]  # index = a*q+b
        self.idx = {u: i for i, u in enumerate(self.fibres)}
        self.nfib = len(self.fibres)
        self.N = self.nfib * q
        # point index: fidx*q + t
        self.adj = [set() for _ in range(self.N)]
        for i, u in enumerate(self.fibres):
            for j, v in enumerate(self.fibres):
                if i == j:
                    continue
                ww = w(u, v)
                for t in range(q):
                    self.adj[i * q + t].add(j * q + (t + ww) % q)
        for p in range(self.N):
            assert len(self.adj[p]) == (self.nfib - 1) * 1, (p, len(self.adj[p]))
        self.m = sum(len(a) for a in self.adj) // 2

    def fib(self, u):
        i = self.idx[u]
        return [i * self.q + t for t in range(self.q)]

    def pencils(self):
        """The q+1 one-dimensional subspaces of F_q^2 = pencils of fibres."""
        q = self.q
        lines = []
        seen = set()
        for u in self.fibres:
            if u == (0, 0) or u in seen:
                continue
            L = []
            for lam in range(1, q):
                x = ((lam * u[0]) % q, (lam * u[1]) % q)
                L.append(x)
                seen.add(x)
            lines.append(L)
        assert len(lines) == q + 1 and all(len(L) == q - 1 for L in lines)
        return lines

    # ------------------------------------------------------------- structure
    def verify(self):
        q = self.q
        out = {}
        out["q"] = q
        out["points"] = self.N
        out["fibres"] = self.nfib
        out["edges"] = self.m
        out["degree"] = len(self.adj[0])
        # fibres independent
        indep = all(not (self.adj[i * q + t] & set(range(i * q, i * q + q)))
                    for i in range(self.nfib) for t in range(q))
        out["fibres_independent"] = indep
        # between two fibres: perfect matching
        pm = True
        for i in range(self.nfib):
            for j in range(self.nfib):
                if i == j:
                    continue
                cnt = [0] * q
                for t in range(q):
                    for p in self.adj[i * q + t]:
                        if p // q == j:
                            cnt[p % q] += 1
                if cnt != [1] * q:
                    pm = False
        out["between_fibres_perfect_matching"] = pm
        # pencil structure: w == 0 inside pencil, != 0 across
        pen = self.pencils()
        ok0 = all(w(u, v) == 0 for L in pen for u, v in itertools.combinations(L, 2))
        oknz = all(w(u, v) != 0 for p in pen for r in pen if p is not r
                   for u in p for v in r)
        out["pencil_w_zero"] = ok0
        out["cross_pencil_w_nonzero"] = oknz
        # |T_u| + |T_v| <= q sanity from the perfect matching (trivially true)
        out["pencils"] = len(pen)
        return out

    # --------------------------------------------------- exact alpha (Python)
    def alpha_dfs(self, ub=None, node_budget=None):
        """Exact alpha by fibre DFS with pencil/cap bounds (reference oracle)."""
        q = self.q
        # order: fibre 0 first, then pencils
        pen = self.pencils()
        order = [self.idx[(0, 0)]]
        for L in pen:
            for u in L:
                order.append(self.idx[u])
        fibs = [self.fibres[i] for i in order]
        # wv[a][b] = w(fibs[a], fibs[b])
        wm = [[w(fibs[a], fibs[b]) for b in range(len(fibs))] for a in range(len(fibs))]
        pencil_of = {}
        for pi, L in enumerate(pen):
            for u in L:
                pencil_of[self.idx[u]] = pi
        mask_all = (1 << q) - 1
        best = [0]
        nodes = [0]
        full = mask_all

        def bound(k, forbid, pos, curmax):
            # pencil bound + fibre-0 capacity
            tot = 0
            for a in range(pos, len(fibs)):
                pass
            # group by pencil
            avail = {}
            for a in range(pos, len(fibs)):
                p = pencil_of.get(order[a], -1)
                avail.setdefault(p, full)
                avail[p] &= ~forbid[a] & full
            for p, m in avail.items():
                tot += bin(m).count("1") if p >= 0 else 0
            # fibre 0 (p == -1) is its own group
            cap0 = bin(~forbid[0] & full).count("1") if pos == 0 else 0
            res = 0
            for p, m in avail.items():
                if p < 0:
                    res += bin(m).count("1")
                else:
                    res += bin(m).count("1")
            return res

        def dfs(pos, forbid, cur, curmax):
            nodes[0] += 1
            if cur + bound(cur, forbid, pos, curmax) <= best[0]:
                return
            if pos == len(fibs):
                if cur > best[0]:
                    best[0] = cur
                return
            # available values for this fibre
            av = (~forbid[pos]) & full
            vals = [t for t in range(q) if av >> t & 1]
            # also cap by curmax rule: |T| + max other <= q  => |T| <= q - curmax
            cap = q - curmax if curmax else q
            vals = vals[:max(0, min(len(vals), cap))]
            # try large subsets first
            subs = []
            for r in range(min(len(vals), cap), -1, -1):
                for c in itertools.combinations(vals, r):
                    subs.append(c)
            for c in subs:
                nf = list(forbid)
                nm = curmax
                for b in range(pos + 1, len(fibs)):
                    ww = wm[pos][b]
                    m = 0
                    for t in c:
                        m |= 1 << ((t + ww) % q)
                    nf[b] |= m
                if len(c) > nm:
                    nm = len(c)
                dfs(pos + 1, nf, cur + len(c), nm)
                if node_budget and nodes[0] > node_budget:
                    return

        dfs(0, [0] * len(fibs), 0, 0)
        return best[0], nodes[0]


def induced_alpha(adj, verts):
    """exact alpha on an induced subgraph by simple B&B (tiny graphs only)."""
    verts = list(verts)
    idx = {v: i for i, v in enumerate(verts)}
    n = len(verts)
    nb = [0] * n
    for v in verts:
        m = 0
        for u in adj[v]:
            if u in idx:
                m |= 1 << idx[u]
        nb[idx[v]] = m
    best = [0]

    def rec(cand, cur):
        if cur + bin(cand).count("1") <= best[0]:
            return
        if cand == 0:
            if cur > best[0]:
                best[0] = cur
            return
        v = (cand & -cand).bit_length() - 1
        rec(cand & ~(1 << v) & ~nb[v], cur + 1)
        rec(cand & ~(1 << v), cur)

    rec((1 << n) - 1, 0)
    return best[0]


# ------------------------------------------------- pair-of-pencils upper bound
def pair_bound(q, avail_p=None, avail_q=None, cache=None):
    """Exact max |A|+|B| for two pencils (cross constraint w = 1 normalised).

    A = disjoint sets T_lam (lam in F_q^*) inside avail_p,
    B = disjoint sets U_mu inside avail_q,
    and  (T_lam + lam*mu) cap U_mu = empty  for all lam, mu.
    """
    key = None
    if cache is not None:
        key = (q, avail_p, avail_q)
        if key in cache:
            return cache[key]
    full = (1 << q) - 1
    if avail_p is None:
        avail_p = full
    if avail_q is None:
        avail_q = full
    lams = list(range(1, q))
    best = 0
    # DFS over fibres of pencil p then pencil q
    T = {}

    def rec_p(i):
        nonlocal best
        if i == len(lams):
            # bound: at most |avail_q| minus blocked
            blocked = 0
            for mu in lams:
                b = 0
                for lam in lams:
                    if lam in T:
                        for t in T[lam]:
                            b |= 1 << ((t + lam * mu) % q)
                blocked |= b
            rem = bin(avail_q & ~blocked & full).count("1")
            tot = sum(len(T[l]) for l in T)
            # upper bound for pencil q: values not globally blocked
            if tot + min(rem, bin(avail_q & ~blocked & full).count("1")) > best:
                best = max(best, tot + max_used_q(avail_q, blocked, lams))
            return
        lam = lams[i]
        # available values for this fibre: avail_p minus used minus cross-blocked
        used = 0
        for l in T:
            for t in T[l]:
                used |= 1 << t
        av = avail_p & ~used & full
        vals = [t for t in range(q) if av >> t & 1]
        # cap: |T_lam| + |U_mu| <= q for every mu  -> handled implicitly below
        for r in range(len(vals), -1, -1):
            for c in itertools.combinations(vals, r):
                T[lam] = set(c)
                rec_p(i + 1)
        T.pop(lam, None)

    def max_used_q(avail_q, blocked, lams):
        # exact greedy-free: DFS over pencil q
        bestq = 0

        def rec_q(i, usedq, blockedq, tot):
            nonlocal bestq
            if tot + bin(avail_q & ~usedq & ~blockedq & full).count("1") <= bestq:
                return
            if i == len(lams):
                bestq = max(bestq, tot)
                return
            mu = lams[i]
            av = avail_q & ~usedq & ~blockedq & full
            vals = [t for t in range(q) if av >> t & 1]
            for r in range(len(vals), -1, -1):
                for c in itertools.combinations(vals, r):
                    nb = blockedq
                    for t in c:
                        for lam in lams:
                            if lam in T:
                                for s in T[lam]:
                                    if (s + lam * mu) % q == t:
                                        nb |= 1 << t
                    rec_q(i + 1, usedq | sum(1 << t for t in c), nb, tot + r)

        rec_q(0, 0, blocked, 0)
        return bestq

    rec_p(0)
    if cache is not None:
        cache[key] = best
    return best


if __name__ == "__main__":
    out = {}
    for q in (3, 5, 7):
        ch = Chart(q)
        v = ch.verify()
        out[f"q{q}"] = v
        print(json.dumps(v))
    print(json.dumps(out))
