#!/usr/bin/env python3
"""Independent recount of maximum Sidon (game-sense: all pair sums of distinct
pairs are distinct as vectors) subsets of {0,1}^d containing 0.

Code-shared with nothing from the JS side: no difference classes, direct
pair-sum sets, plain combination DFS in index order over the same exactly-once
(w, p[, r]) partition (min-weight w, min index p within that weight, optional
min index r of the rest).

Usage: count0_py.py <d> <target> <w> <p> [r|-]
Prints JSON: {d, target, w, p, r, count, nodes}
"""
import json
import sys

d = int(sys.argv[1])
target = int(sys.argv[2])
w = int(sys.argv[3])
P = int(sys.argv[4])
R = -1 if len(sys.argv) < 6 or sys.argv[5] == '-' else int(sys.argv[5])

N = 1 << d
wt = [bin(i).count('1') for i in range(N)]


def psum(a, b):
    return tuple(((a >> k) & 1) + ((b >> k) & 1) for k in range(d))


def main():
    if wt[P] != w or P == 0:
        print(json.dumps({'error': 'bad job'}))
        return
    S0 = [0, P]
    if R > 0:
        # r = min index of S\{0,p}; may be < p (see count0.js fix note)
        if R == P or R == 0 or wt[R] < w or (wt[R] == w and R < P):
            print(json.dumps({'error': 'bad r'}))
            return
        S0 = S0 + [R]
    used = set()
    for i in range(len(S0)):
        for j in range(i + 1, len(S0)):
            used.add(psum(S0[i], S0[j]))
    universe = []
    for q in range(1, N):
        if q in S0:
            continue
        if wt[q] < w:
            continue
        if wt[q] == w and q < P:
            continue
        if R > 0 and q < R:
            continue
        universe.append(q)

    cnt = 0
    nodes = 0
    S = list(S0)

    def compatible(c):
        for s in S:
            if psum(c, s) in used:
                return False
        return True

    def add(c):
        for s in S:
            used.add(psum(c, s))
        S.append(c)

    def remove(c):
        S.pop()
        for s in S:
            used.discard(psum(c, s))

    def dfs(idx, k):
        nonlocal cnt, nodes
        nodes += 1
        if k == target:
            cnt += 1
            return
        if k + (len(universe) - idx) < target:
            return
        for i in range(idx, len(universe)):
            if k + (len(universe) - i) < target:
                return
            c = universe[i]
            if compatible(c):
                add(c)
                dfs(i + 1, k + 1)
                remove(c)

    dfs(0, len(S0))
    print(json.dumps({'d': d, 'target': target, 'w': w, 'p': P, 'r': R,
                      'count': cnt, 'nodes': nodes}))


if __name__ == '__main__':
    main()
