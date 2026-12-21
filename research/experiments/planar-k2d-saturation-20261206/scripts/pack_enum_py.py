#!/usr/bin/env python3
# pack_enum_py.py — independent Python re-implementation of the C1^C2^caps
# exhaustive enumeration (cross-check for pack_enum.js). No reflection filter.
# Usage: python3 pack_enum_py.py <a> <m> <quads.json>
import json, sys
from itertools import combinations

a, m = int(sys.argv[1]), int(sys.argv[2])
quads = [tuple(q) for q in json.load(open(sys.argv[3]))]
N = a * m
TARGET = 3 * a

triples = []
for y1, y2, y3 in combinations(range(m), 3):
    triples.append(((y1, y2, y3), (y1 + y2, y1 + y3, y2 + y3)))

col_rows = [[] for _ in range(a)]
row_xs = [[] for _ in range(m)]
sum_owner = [-1] * (2 * m)       # C1
row_sum_owner = [-1] * (2 * a + 1)  # C2
inw = [False] * N
nodes = 0
leaves = 0
witness = None

def has_forbidden():
    for q in quads:
        if inw[q[0]] and inw[q[1]] and inw[q[2]] and inw[q[3]]:
            return True
    return False

def dfs(x):
    global nodes, leaves, witness
    nodes += 1
    if x == a:
        leaves += 1
        if not has_forbidden():
            witness = [list(c) for c in col_rows]
        return
    for ys, sums in triples:
        ok = True
        for s in sums:
            o = sum_owner[s]
            if o != -1 and o != x:
                ok = False
                break
        if not ok:
            continue
        for y in ys:
            if len(row_xs[y]) >= 3:
                ok = False
                break
        if not ok:
            continue
        new_pairs = []
        for y in ys:
            for x2 in row_xs[y]:
                s = x + x2
                o = row_sum_owner[s]
                if o != -1 and o != y:
                    ok = False
                    break
                new_pairs.append((s, y))
            if not ok:
                break
        if not ok:
            continue
        # same-commit cross-row collisions
        seen = {}
        for s, y in new_pairs:
            if s in seen and seen[s] != y:
                ok = False
                break
            seen[s] = y
        if not ok:
            continue
        # commit
        for s in sums:
            sum_owner[s] = x
        for s, y in new_pairs:
            row_sum_owner[s] = y
        for y in ys:
            col_rows[x].append(y)
            row_xs[y].append(x)
            inw[x + a * y] = True
        dfs(x + 1)
        # backtrack
        for y in ys:
            col_rows[x].pop()
            row_xs[y].pop()
            inw[x + a * y] = False
        for s in sums:
            sum_owner[s] = -1
        for s, y in new_pairs:
            row_sum_owner[s] = -1
        if witness:
            return

dfs(0)
if witness:
    pts = sorted(x + a * y for x in range(a) for y in witness[x])
    print(json.dumps({'a': a, 'm': m, 'found': True, 'witness': pts, 'nodes': nodes, 'leaves': leaves}))
else:
    print(json.dumps({'a': a, 'm': m, 'found': False, 'nodes': nodes, 'leaves': leaves}))
