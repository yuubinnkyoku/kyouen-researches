"""Exact search routines for the W(3,3) K-ladder (independent implementation).

Conventions: a set of points is a 40-bit integer mask; ``line_mask[l]`` is the mask of
line l.  ``lines_of_point[p]`` lists the four lines through point p.

Searches implemented here
-------------------------
* ``max_clique_count``      -- Bron-Kerbosch with pivoting, returns (omega, count)
* ``enumerate_exact_t``     -- all masks meeting *every* line in exactly t points
* ``enumerate_covers``      -- all minimum blocking sets of a given size
"""
from __future__ import annotations

from math import ceil

N = 40
K = 40
LS = 4


# ----------------------------------------------------------------- max cliques
def max_clique_count(adj, n=N):
    """Return (size of a largest clique, number of largest cliques) for a bitmask graph."""
    best = 0
    count = 0

    def expand(R, P):
        nonlocal best, count
        if P == 0:
            s = R.bit_count()
            if s > best:
                best, count = s, 1
            elif s == best:
                count += 1
            return
        if R.bit_count() + P.bit_count() < best:
            return
        # pivoting: pick u in P with the most neighbours inside P
        pv = P
        pivot, bestdeg = -1, -1
        while pv:
            b = pv & -pv
            u = b.bit_length() - 1
            pv ^= b
            d = (adj[u] & P).bit_count()
            if d > bestdeg:
                pivot, bestdeg = u, d
                if d == P.bit_count() - 1:
                    break
        # branch on P \ N(pivot)
        cand = P & ~adj[pivot] if pivot >= 0 else P
        while cand:
            b = cand & -cand
            v = b.bit_length() - 1
            cand ^= b
            expand(R | b, P & adj[v])
            P &= ~b

    expand(0, (1 << n) - 1)
    return best, count


# ------------------------------------------------- sets meeting each line exactly t
def enumerate_exact_t(t, line_pts, lines_of_point, n=N, k=K, limit=None):
    """All masks S with |S cap L| == t for every line L.

    Branching rule: take the first line with fewer than t chosen points and add the
    whole remainder of S on that line at once.  Because every line of a solution has
    exactly t points, this generates each solution exactly once.
    """
    line_pt_list = [tuple(L) for L in line_pts]
    counts = [0] * k
    sols = []

    def dfs(chosen, size):
        if limit is not None and len(sols) >= limit:
            return
        li = -1
        for l in range(k):
            if counts[l] < t:
                li = l
                break
        if li < 0:
            sols.append(chosen)
            return
        need = t - counts[li]
        cand = [p for p in line_pt_list[li]
                if not (chosen >> p) & 1 and all(counts[l] < t for l in lines_of_point[p])]
        # enumerate the need-subsets of the (at most 4) candidate points
        if len(cand) < need:
            return

        def rec(start, left, mask, cur):
            if left == 0:
                dfs(mask, size + need)
                return
            for i in range(start, len(cand)):
                p = cand[i]
                if any(counts[l] >= t for l in lines_of_point[p]):
                    continue
                for l in lines_of_point[p]:
                    counts[l] += 1
                rec(i + 1, left - 1, mask | (1 << p), cur + 1)
                for l in lines_of_point[p]:
                    counts[l] -= 1

        rec(0, need, chosen, 0)

    dfs(0, 0)
    return sols


# ------------------------------------------------------------ minimum set covers
def enumerate_covers(target, line_pts, lines_of_point, n=N, k=K, node_cap=None):
    """All masks of size ``target`` meeting every line in at least one point.

    Branch on the first uncovered line (each point of it is tried).  Solutions are
    de-duplicated with a set; the search tree is pruned with the counting bound
    ``size + ceil(#uncovered / 4) <= target``.
    """
    line_pt_list = [tuple(L) for L in line_pts]
    line_mask = [sum(1 << p for p in L) for L in line_pt_list]
    sols = set()
    nodes = 0
    capped = False

    def dfs(chosen, size):
        nonlocal nodes, capped
        if capped:
            return
        nodes += 1
        if node_cap is not None and nodes > node_cap:
            capped = True
            return
        # first uncovered line
        li = -1
        for l in range(k):
            if not (chosen & line_mask[l]):
                li = l
                break
        if li < 0:
            if size == target:
                sols.add(chosen)
            return
        uncovered = sum(1 for l in range(k) if not (chosen & line_mask[l]))
        if size + (uncovered + 3) // 4 > target:      # each point covers at most 4 lines
            return
        for p in line_pt_list[li]:
            if (chosen >> p) & 1:
                continue
            for l in lines_of_point[p]:
                if not (chosen & line_mask[l]):
                    uncovered -= 1
            chosen |= 1 << p
            dfs(chosen, size + 1)
            chosen ^= 1 << p
            for l in lines_of_point[p]:
                if not (chosen & line_mask[l]):
                    uncovered += 1
            if capped:
                return

    dfs(0, 0)
    return sols, nodes, capped
