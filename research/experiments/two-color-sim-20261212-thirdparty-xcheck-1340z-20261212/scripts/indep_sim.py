"""Independent retrograde solver for two-color geometric Sim (xcheck axis S5).

Written from scratch for the third-party verification of
research/experiments/two-color-sim-20261212 (K2196). Shares NO code with
brute.py or solver/main.go.

Independent design choices:
  - forbidden 4-sets found via Fraction-based Gaussian elimination rank
    (brute.py: Laplace determinant; main.go: its own determinant)
  - per-point completion test precomputed as a 2^N bytearray over own-color
    masks (triple-superset table), instead of scanning triple lists
  - states encoded as a single int a | (b << N); BFS over frontier lists
  - retrograde WITHOUT predecessor lists or queues: every move adds a
    stone, so the reachable state graph is a DAG layered by stone count;
    the BFS discovery order is a topological order, and outcomes are
    computed by one reverse scan over the state list.

Rules (per kit README):
  - players alternate placing their own color; a move completing a
    forbidden 4-set (cocircular or collinear: rank<4 of
    [[x^2+y^2, x, y, 1]] rows) in the mover's color is a suicide and the
    mover loses immediately
  - a player with empties remaining but no non-suicide move loses
  - a filled board with no completion is a draw
  - mover prefers win > draw > loss
"""

import itertools
import json
import sys
from fractions import Fraction


def forbidden_quads(n):
    N = n * n
    pts = [(x, y) for y in range(n) for x in range(n)]
    out = []
    for quad in itertools.combinations(range(N), 4):
        M = [[Fraction(pts[i][0] ** 2 + pts[i][1] ** 2), Fraction(pts[i][0]),
              Fraction(pts[i][1]), Fraction(1)] for i in quad]
        rank = 0
        for col in range(4):
            piv = None
            for r in range(rank, 4):
                if M[r][col] != 0:
                    piv = r
                    break
            if piv is None:
                continue
            M[rank], M[piv] = M[piv], M[rank]
            pr = M[rank][col]
            for r in range(rank + 1, 4):
                if M[r][col] != 0:
                    f = M[r][col] / pr
                    for c in range(col, 4):
                        M[r][c] -= f * M[rank][c]
            rank += 1
        if rank < 4:
            out.append(quad)
    return out


def build_win_tables(n, quads):
    """win[p][m] == 1 iff placing p onto own-color mask m completes a quad."""
    N = n * n
    ALL = (1 << N) - 1
    win = []
    for p in range(N):
        w = bytearray(1 << N)
        for quad in quads:
            if p in quad:
                t = 0
                for q in quad:
                    if q != p:
                        t |= 1 << q
                free = ALL & ~t
                sub = free
                while True:
                    w[t | sub] = 1
                    if sub == 0:
                        break
                    sub = (sub - 1) & free
        win.append(w)
    return win


def solve(n):
    N = n * n
    quads = forbidden_quads(n)
    win = build_win_tables(n, quads)
    ALL = (1 << N) - 1

    # pass 1: BFS enumerate reachable states (edges = all empty-point moves,
    # including suicides, matching the kit's edge definition)
    index = {0: 0}
    states = [0]
    edges = 0
    head = 0
    while head < len(states):
        st = states[head]
        head += 1
        a = st & ALL
        b = st >> N
        occ = a | b
        turn1 = bin(a).count("1") == bin(b).count("1")
        own = a if turn1 else b
        for p in range(N):
            if (occ >> p) & 1:
                continue
            edges += 1
            if win[p][own]:
                continue
            if turn1:
                ns = (a | (1 << p)) | (b << N)
            else:
                ns = a | ((b | (1 << p)) << N)
            if ns not in index:
                index[ns] = len(states)
                states.append(ns)
    S = len(states)

    # pass 2: reverse topological scan (BFS order is topological: every
    # edge adds a stone, so successors appear later in `states`)
    outcome = bytearray(S)  # 0 draw, 1 P1 wins, 2 P2 wins
    for i in range(S - 1, -1, -1):
        st = states[i]
        a = st & ALL
        b = st >> N
        occ = a | b
        if occ == ALL:
            continue  # filled: draw
        turn1 = bin(a).count("1") == bin(b).count("1")
        own = a if turn1 else b
        mywin = 1 if turn1 else 2
        opp = 3 - mywin
        best = 0  # 0 loss, 1 draw, 2 win (mover's perspective)
        has_safe = False
        for p in range(N):
            if (occ >> p) & 1:
                continue
            if win[p][own]:
                continue  # suicide option: loss, never better than draw
            has_safe = True
            if turn1:
                ns = (a | (1 << p)) | (b << N)
            else:
                ns = a | ((b | (1 << p)) << N)
            oc = outcome[index[ns]]
            if oc == mywin:
                best = 2
                break
            if oc == 0 and best < 1:
                best = 1
        if best == 2:
            outcome[i] = mywin
        elif best == 1:
            outcome[i] = 0
        elif has_safe:
            outcome[i] = opp  # all safe moves lose; suicide also loses
        else:
            outcome[i] = opp  # forced suicide

    res0 = outcome[0]
    name = "draw" if res0 == 0 else ("first" if res0 == 1 else "second")
    return {
        "outcome": name,
        "states": S,
        "edges": edges,
        "nquads": len(quads),
        "p1_win_states": outcome.count(1),
        "p2_win_states": outcome.count(2),
        "draw_states": outcome.count(0),
    }


if __name__ == "__main__":
    n = int(sys.argv[1])
    r = solve(n)
    print(json.dumps(r))
