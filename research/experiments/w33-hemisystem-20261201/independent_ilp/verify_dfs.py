#!/usr/bin/env python3
# coding: utf-8
"""Third, solver-free cross-check of the W(3,3) maximum-set count.

  (1) Direct depth-first enumeration of all 0/1 solutions of A x = 2*1
      (every line exactly 2), with incremental constraint propagation.
      Compared against result.json.
  (2) Direct depth-first search for a partial ovoid (pairwise non-collinear
      point set); reports the maximum size found and whether an 8-set exists.
"""
import itertools
import json
import os
import sys
import time

T0 = time.time()
OUT = os.path.dirname(os.path.abspath(__file__))
sys.setrecursionlimit(10000)


def canon(v):
    for a in v:
        a %= 3
        if a:
            inv = 1 if a == 1 else 2
            return tuple((x * inv) % 3 for x in v)
    raise ValueError


points = sorted({canon(v) for v in itertools.product(range(3), repeat=4) if any(v)})
P = {p: i for i, p in enumerate(points)}


def symp(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % 3


def span2(u, v):
    return frozenset(canon(tuple((a * u[k] + b * v[k]) % 3 for k in range(4)))
                     for a in range(3) for b in range(3) if (a, b) != (0, 0))


spaces2 = {}
for i in range(40):
    for j in range(i + 1, 40):
        s = span2(points[i], points[j])
        spaces2[s] = spaces2.get(s, 0) + 1
lines = sorted(tuple(sorted(P[x] for x in s)) for s in spaces2
               if symp(*sorted(s)[:2]) == 0)
assert len(lines) == 40

lines_of = [[] for _ in range(40)]
for li, L in enumerate(lines):
    for p in L:
        lines_of[p].append(li)
for p in range(40):
    assert len(lines_of[p]) == 4

# ---------------------------------------------------------------- DFS 1
count = 0
sols = []
nodes = 0
cnt = [0] * 40
rem = [4] * 40
cap_nodes = 50_000_000


def dfs(p, chosen):
    global count, nodes
    nodes += 1
    if nodes > cap_nodes:
        raise RuntimeError("node cap reached")
    if p == 40:
        if all(c == 2 for c in cnt):
            count += 1
            sols.append(tuple(chosen))
        return
    # remaining counts for the lines through p drop by one from here on
    for li in lines_of[p]:
        rem[li] -= 1
    # branch x_p = 1
    if all(cnt[li] < 2 for li in lines_of[p]):
        for li in lines_of[p]:
            cnt[li] += 1
        chosen.append(p)
        if all(cnt[li] + rem[li] >= 2 for li in lines_of[p]):
            dfs(p + 1, chosen)
        chosen.pop()
        for li in lines_of[p]:
            cnt[li] -= 1
    # branch x_p = 0
    if all(cnt[li] + rem[li] >= 2 for li in lines_of[p]):
        dfs(p + 1, chosen)
    for li in lines_of[p]:
        rem[li] += 1


dfs(0, [])
print("DFS enumeration of {A x = 2}: %d solutions, %d nodes, %.2fs"
      % (count, nodes, time.time() - T0))

d = json.load(open(os.path.join(OUT, "result.json"), encoding="utf-8"))
ref = set(tuple(s) for s in d["maximum_sets"])
got = set(sols)
print("matches result.json:", got == ref, "| sizes:", len(got), len(ref))

# ---------------------------------------------------------------- DFS 2
t1 = time.time()
best = [0]
best_set = [None]
nodes2 = [0]
cap2 = 20_000_000
nbr = [[] for _ in range(40)]
for L in lines:
    for a, b in itertools.combinations(L, 2):
        nbr[a].append(b)
        nbr[b].append(a)
assert all(len(x) == 12 for x in nbr)


def dfs_ovoid(start, chosen, forbidden):
    """chosen: list of pairwise non-collinear points; forbidden: union of their lines."""
    nodes2[0] += 1
    if nodes2[0] > cap2 or time.time() - t1 > 60:
        raise RuntimeError("cap")
    if len(chosen) > best[0]:
        best[0] = len(chosen)
        best_set[0] = list(chosen)
    for q in range(start, 40):
        if q in forbidden:
            continue
        nf = set(forbidden)
        nf.add(q)
        nf.update(nbr[q])
        dfs_ovoid(q + 1, chosen + [q], nf)


try:
    dfs_ovoid(0, [], set())
    print("max partial ovoid size found: %d, nodes %d, %.2fs"
          % (best[0], nodes2[0], time.time() - t1))
    print("example:", sorted(best_set[0]))
except RuntimeError:
    print("partial-ovoid DFS hit the node cap; best so far", best[0])

print("total %.2fs" % (time.time() - T0))
