"""Caps of a graph on 27 vertices: the spectrum, and isomorphism between boards.

A cap is a set of pairwise non-adjacent vertices, so the spectrum is the
independence polynomial of the meeting graph, which is the cap polynomial of
K2519/K2520.  Two boards that are isomorphic as graphs have the same
spectrum, so a spectrum match is necessary; `isomorphic` decides the sharper
question and is what the round needs, because the whole point is that the
geometry changes from field to field while the graph does not.
"""


def cap_spectrum(n, adj):
    """counts[k] = number of k-subsets of pairwise non-adjacent vertices."""
    counts = [0] * (n + 1)

    def rec(candidates, size):
        counts[size] += 1
        for idx in range(len(candidates)):
            v = candidates[idx]
            rest = [u for u in candidates[idx + 1:] if not adj[v][u]]
            rec(rest, size + 1)

    rec(list(range(n)), 0)
    while len(counts) > 1 and counts[-1] == 0:
        counts.pop()
    return counts


def isomorphic(n, A, B):
    """An explicit isomorphism A -> B as a list, or None."""
    order = sorted(range(n), key=lambda v: (-sum(A[v]), v))
    mapping = [-1] * n
    used = [False] * n

    def degree(v, adj):
        return sum(adj[v])

    def compatible(u, v):
        for w in range(n):
            if mapping[w] != -1 and A[u][w] != B[v][mapping[w]]:
                return False
        return True

    def rec(k):
        if k == n:
            return True
        u = order[k]
        for v in range(n):
            if used[v] or degree(u, A) != degree(v, B):
                continue
            if not compatible(u, v):
                continue
            mapping[u] = v
            used[v] = True
            if rec(k + 1):
                return True
            mapping[u] = -1
            used[v] = False
        return False

    return list(mapping) if rec(0) else None
