"""Exact normal-play game solver for Kyouen on B_n (q=4).

A position is a safe subset of B_n (bitmask over n*n points).  For every
safe position we compute its outcome (N = next player wins, P = previous
player wins).  Legal moves are points p not in S such that S+{p} is safe.
"""
from collections import deque

from kyouen_lib import forbidden_sets, point_coord


def build_completers(n):
    """Map triple-bitmask Q -> bitmask of points p with Q+{p} forbidden."""
    comp = {}
    for f in forbidden_sets(n):
        pts = []
        mm = f
        while mm:
            lb = mm & -mm
            pts.append(lb)
            mm ^= lb
        for bp in pts:
            q = f ^ bp
            comp[q] = comp.get(q, 0) | bp
    return comp


class GameTable:
    def __init__(self, n):
        self.n = n
        self.N = n * n
        self.all_mask = (1 << self.N) - 1
        self.completers = build_completers(n)
        self.blocked_cache = {0: 0}
        self.states_by_size = [[] for _ in range(self.N + 1)]
        self.states_by_size[0].append(0)
        self._enumerate()
        self.outcome = {}
        self._solve_all()

    def blocked(self, mask):
        val = self.blocked_cache.get(mask)
        if val is not None:
            return val
        lb = mask & -mask
        rest = mask ^ lb
        base = self.blocked(rest)
        comp = self.completers
        out = base
        bb = rest
        while bb:
            lb1 = bb & -bb
            bb ^= lb1
            cc = bb
            while cc:
                lb2 = cc & -cc
                cc ^= lb2
                out |= comp.get(lb | lb1 | lb2, 0)
        self.blocked_cache[mask] = out
        return out

    def _enumerate(self):
        seen = {0}
        stack = [0]
        all_mask = self.all_mask
        while stack:
            m = stack.pop()
            blocked = self.blocked(m)
            moves = all_mask & ~m & ~blocked
            while moves:
                lb = moves & -moves
                moves ^= lb
                nm = m | lb
                if nm not in seen:
                    seen.add(nm)
                    self.states_by_size[nm.bit_count()].append(nm)
                    stack.append(nm)
        self.num_safe_positions = len(seen)

    def _solve_all(self):
        outcome = self.outcome
        all_mask = self.all_mask
        for k in range(self.N, -1, -1):
            for m in self.states_by_size[k]:
                blocked = self.blocked(m)
                moves = all_mask & ~m & ~blocked
                win = False
                while moves:
                    lb = moves & -moves
                    moves ^= lb
                    if not outcome[m | lb]:
                        win = True
                        break
                outcome[m] = win

    def is_N(self, mask):
        return self.outcome[mask]

    def p_pair_graph(self, c):
        """Return (edges, degrees, degree0_points) for opening point c."""
        n = self.n
        N = self.N
        base = 1 << c
        verts = [p for p in range(N) if p != c]
        deg = {p: 0 for p in verts}
        edges = []
        for i in range(len(verts)):
            x = verts[i]
            for j in range(i + 1, len(verts)):
                y = verts[j]
                mask = base | (1 << x) | (1 << y)
                if not self.outcome[mask]:  # P-position
                    edges.append((x, y))
                    deg[x] += 1
                    deg[y] += 1
        degrees_desc = sorted(deg.values(), reverse=True)
        degree0 = [list(point_coord(n, p)) for p in verts if deg[p] == 0]
        return edges, degrees_desc, degree0


def max_matching_general(V, edges):
    """Edmonds' blossom algorithm for maximum cardinality matching."""
    adj = [[] for _ in range(V)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    match = [-1] * V
    p = [-1] * V
    base = list(range(V))
    used = [False] * V
    blossom = [False] * V

    def lca(a, b):
        used_path = [False] * V
        while True:
            a = base[a]
            used_path[a] = True
            if match[a] == -1:
                break
            a = p[match[a]]
        while True:
            b = base[b]
            if used_path[b]:
                return b
            b = p[match[b]]

    def mark_path(v, b, children):
        while base[v] != b:
            blossom[base[v]] = True
            blossom[base[match[v]]] = True
            p[v] = children
            children = match[v]
            v = p[match[v]]

    def find_path(root):
        for i in range(V):
            used[i] = False
            p[i] = -1
            base[i] = i
        q = deque([root])
        used[root] = True
        while q:
            v = q.popleft()
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and p[match[to]] != -1):
                    curbase = lca(v, to)
                    for i in range(V):
                        blossom[i] = False
                    mark_path(v, curbase, to)
                    mark_path(to, curbase, v)
                    for i in range(V):
                        if blossom[base[i]]:
                            base[i] = curbase
                            if not used[i]:
                                used[i] = True
                                q.append(i)
                elif p[to] == -1:
                    p[to] = v
                    if match[to] == -1:
                        cur = to
                        while cur != -1:
                            pv = p[cur]
                            nv = match[pv] if pv != -1 else -1
                            match[cur] = pv
                            if pv != -1:
                                match[pv] = cur
                            cur = nv
                        return True
                    else:
                        nxt = match[to]
                        used[nxt] = True
                        q.append(nxt)
        return False

    for v in range(V):
        if match[v] == -1:
            find_path(v)
    size = sum(1 for v in range(V) if match[v] != -1) // 2
    return size, match
