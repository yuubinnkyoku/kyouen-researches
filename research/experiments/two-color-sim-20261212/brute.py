"""Independent Python retrograde solver for two-color geometric Sim.

Different code path from solver/main.go: Laplace-expansion determinant,
dict-based state graph, explicit predecessor lists for n<=3 (and BFS-only
state/edge counting for n=4 in run_all.py checks).
"""

import itertools


def int_det(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    total = 0
    for j in range(n):
        v = mat[0][j]
        if v == 0:
            continue
        minor = [row[:j] + row[j + 1:] for row in mat[1:]]
        total += ((-1) ** j) * v * int_det(minor)
    return total


def quad_data(n):
    N = n * n
    pts = [(x, y) for y in range(n) for x in range(n)]  # index = x + n*y
    quads = []
    triples_at = [[] for _ in range(N)]
    for quad in itertools.combinations(range(N), 4):
        rows = []
        for idx in quad:
            x, y = pts[idx]
            rows.append([x * x + y * y, x, y, 1])
        if int_det(rows) == 0:
            quads.append(quad)
            full = 0
            for p in quad:
                full |= 1 << p
            for p in quad:
                triples_at[p].append(full & ~(1 << p))
    return quads, triples_at


def popcnt(x):
    return bin(x).count("1")


def solve(n):
    """Full retrograde. Returns dict with outcome/states/edges/regions."""
    N = n * n
    quads, triples_at = quad_data(n)

    def completes(mask, p):
        return any(mask & t == t for t in triples_at[p])

    def p1_turn(a, b):
        return popcnt(a) == popcnt(b)

    # BFS
    index = {(0, 0): 0}
    states = [(0, 0)]
    preds = [[]]
    edges = 0
    head = 0
    while head < len(states):
        a, b = states[head]
        head += 1
        occ = a | b
        for p in range(N):
            if (occ >> p) & 1:
                continue
            edges += 1
            if p1_turn(a, b):
                if completes(a, p):
                    continue
                ns = (a | (1 << p), b)
            else:
                if completes(b, p):
                    continue
                ns = (a, b | (1 << p))
            if ns not in index:
                index[ns] = len(states)
                states.append(ns)
                preds.append([])
            preds[index[ns]].append(index[(a, b)])

    S = len(states)
    rem = [0] * S
    outcome = [0] * S  # 1=P1 wins, 2=P2 wins
    from collections import deque

    q = deque()
    for i, (a, b) in enumerate(states):
        occ = a | b
        moves = [p for p in range(N) if not (occ >> p) & 1]
        rem[i] = len(moves)
        own = a if p1_turn(a, b) else b
        comp = sum(1 for p in moves if completes(own, p))
        rem[i] -= comp
        if moves and rem[i] == 0:
            outcome[i] = 2 if p1_turn(a, b) else 1
            q.append(i)

    while q:
        i = q.popleft()
        oc = outcome[i]
        for pi in preds[i]:
            if outcome[pi] != 0:
                continue
            a, b = states[pi]
            mywin = 1 if p1_turn(a, b) else 2
            if oc == mywin:
                outcome[pi] = oc
                q.append(pi)
            else:
                rem[pi] -= 1
                if rem[pi] == 0:
                    outcome[pi] = 3 - mywin
                    q.append(pi)

    res0 = outcome[0]
    name = "draw" if res0 == 0 else ("first" if res0 == 1 else "second")
    win_first = []
    if res0 == 1:
        for p in range(N):
            ns = (1 << p, 0)
            if ns in index and outcome[index[ns]] == 1 and not completes(0, p):
                win_first.append(p)
    return {
        "outcome": name,
        "states": S,
        "edges": edges,
        "nquads": len(quads),
        "p1_win_states": outcome.count(1),
        "p2_win_states": outcome.count(2),
        "draw_states": outcome.count(0),
        "winning_first_moves": win_first,
    }


def count_graph(n):
    """BFS-only state/edge count (no solving) — used to cross-check n=4."""
    N = n * n
    quads, triples_at = quad_data(n)

    def completes(mask, p):
        return any(mask & t == t for t in triples_at[p])

    seen = {(0, 0)}
    frontier = [(0, 0)]
    edges = 0
    while frontier:
        nxt = []
        for a, b in frontier:
            occ = a | b
            turn1 = popcnt(a) == popcnt(b)
            for p in range(N):
                if (occ >> p) & 1:
                    continue
                edges += 1
                if turn1:
                    if completes(a, p):
                        continue
                    ns = (a | (1 << p), b)
                else:
                    if completes(b, p):
                        continue
                    ns = (a, b | (1 << p))
                if ns not in seen:
                    seen.add(ns)
                    nxt.append(ns)
        frontier = nxt
    return {"states": len(seen), "edges": edges, "nquads": len(quads)}
