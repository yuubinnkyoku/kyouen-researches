#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Path-BFS extraction of RIGHT-branch F(p,q) chains (k > d), to find the pattern."""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from collections import deque

def blocks_of(T):
    bs = []
    a = T[0]; prev = T[0]
    for t in T[1:]:
        if t == prev + 1:
            prev = t
        else:
            bs.append((a, prev)); a = t; prev = t
    bs.append((a, prev))
    return bs

def window_params(d, k):
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    bs = blocks_of(W)
    A = bs[0][0]; H = bs[0][1] + 1; B = bs[1][1]
    return W, A, H, B

def fpq_witness(d, k, p, q):
    W, A, H, B = window_params(d, k)
    s = p + q + 1
    if k <= d:
        return tuple(sorted({A-p, A-q} | (set(range(A+2, B+1)) - {H-s})))
    return tuple(sorted({B+1, B+p+q-1} | (set(range(A, B-1)) - {H+s})))

def fpq_value(d, k, p, q):
    if k <= d:
        return 2*k*(p+q+1) - 2*(p+1)*(q+1)
    return 2*(2*d-k)*(p+q+1) - 4*(p+q)

def path_bfs(d, k, p, q):
    W, A, H, B = window_params(d, k)
    X = fpq_witness(d, k, p, q)
    mu1 = norm_of(W)
    cap = mu1 + fpq_value(d, k, p, q)
    par = {W: None}
    dq = deque([W])
    while dq:
        w = dq.popleft()
        if w == X:
            steps = []
            node = w
            while par[node] is not None:
                node, st = par[node]
                steps.append(st)
            return steps[::-1]
        if norm_of(w) > cap:
            continue
        bs = blocks_of(w)
        bottoms = sorted(set(a for a, _ in bs))
        tops = sorted(set(b for _, b in bs))
        for x in bottoms:
            for y in tops:
                if x == y or x - 1 == y + 1:
                    continue
                Y = tuple(sorted([t for t in w if t != x and t != y] + [x-1, y+1]))
                if len(set(Y)) != len(w) or norm_of(Y) > cap or Y in par:
                    continue
                par[Y] = (w, (x, y))
                dq.append(Y)
    return None

if __name__ == "__main__":
    for (d, k, p, q) in [(13, 18, 2, 3), (17, 24, 3, 4), (13, 16, 2, 5), (11, 14, 1, 3), (17, 26, 2, 3)]:
        W, A, H, B = window_params(d, k)
        steps = path_bfs(d, k, p, q)
        assert steps is not None
        cur = W
        incs = []
        for (x, y) in steps:
            S = set(cur)
            nxt = tuple(sorted((S - {x, y}) | {x-1, y+1}))
            incs.append(norm_of(nxt) - norm_of(cur))
            cur = nxt
        assert cur == fpq_witness(d, k, p, q)
        assert sum(incs) == fpq_value(d, k, p, q), (sum(incs), fpq_value(d, k, p, q))
        rel = [(x - B, y - B) for (x, y) in steps]  # (B, H)-relative: H-B = -j
        print(f"(d={d},k={k}) j={2*d-k} F({p},{q}) inc={sum(incs)} depth={len(steps)}")
        print(f"  steps (B,0)-relative [x-B, y-B]: {rel}")
        print(f"  incs: {incs}")
