#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Probe: explicit chains for F(p,q) with p,q >= 2 (left branch).

Hand-derived F(2,3) chain at register (d,k), k <= d, H = A+k, s = p+q+1 = 6:
  steps: (A, H-1), (A-1, H-2), (A+1, H-3), (A, H-4), (A-2, H-5), (A-1, H-6)
  incs:  2k,    2k,     2k-6,     2k-6,     2k-4,     2k-8      total 12k-24
  = F(2,3) = 2k(p+q+1) - 2(p+1)(q+1) = 12k - 24.
Validity needs the last step's block [A+2, H-6] nonempty: k >= 9? (check),
and intermediate tops. Verify over a box, then path-BFS F(3,4) / F(2,5) to
extract their chains and look for a general F(p, p+1) pattern.
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of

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
    assert bs[1][0] == H + 1 and B - A == 2 * d and H - A == k
    return W, A, H, B

def apply_exchange(T, x, y):
    bs = blocks_of(T)
    bottoms = set(a for a, _ in bs)
    tops = set(b for _, b in bs)
    assert x in bottoms and y in tops and x != y and x - 1 != y + 1
    S = set(T)
    assert (x - 1) not in S and (y + 1) not in S
    return tuple(sorted((S - {x, y}) | {x - 1, y + 1}))

def fpq_witness(d, k, p, q):
    W, A, H, B = window_params(d, k)
    s = p + q + 1
    assert k <= d
    return tuple(sorted({A-p, A-q} | (set(range(A+2, B+1)) - {H-s})))

def fpq_value(k, p, q):
    return 2*k*(p+q+1) - 2*(p+1)*(q+1)

def f23_chain_check():
    print("== F(2,3) explicit chain: 6 steps, box k=9..40 (d=k), plus k=9 d=12..40")
    n = 0
    for d in range(9, 41):
        for k in range(9, d + 1):
            W, A, H, B = window_params(d, k)
            steps = [(A, H-1), (A-1, H-2), (A+1, H-3), (A, H-4), (A-2, H-5), (A-1, H-6)]
            cur = W
            incs = []
            for (x, y) in steps:
                nxt = apply_exchange(cur, x, y)
                incs.append(norm_of(nxt) - norm_of(cur))
                cur = nxt
            exp = [2*k, 2*k, 2*k-6, 2*k-6, 2*k-4, 2*k-8]
            assert incs == exp, (d, k, incs, exp)
            assert cur == fpq_witness(d, k, 2, 3), (d, k)
            assert sum(incs) == fpq_value(k, 2, 3) == 12*k - 24, (d, k, sum(incs))
            n += 1
    print(f"F(2,3) chain PASS ({n} registers, k=9..40, all d>=k)")
    return n

def path_bfs(d, k, p, q, max_depth=12):
    """BFS with parent pointers; return step list to the F(p,q) witness."""
    W, A, H, B = window_params(d, k)
    X = fpq_witness(d, k, p, q)
    mu1 = norm_of(W)
    target = fpq_value(k, p, q)
    cap = mu1 + target
    from collections import deque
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

def extract_chain(d, k, p, q, max_depth=12):
    steps = path_bfs(d, k, p, q, max_depth)
    assert steps is not None, (d, k, p, q)
    W, A, H, B = window_params(d, k)
    cur = W
    incs = []
    for (x, y) in steps:
        nxt = apply_exchange(cur, x, y)
        incs.append(norm_of(nxt) - norm_of(cur))
        cur = nxt
    assert cur == fpq_witness(d, k, p, q), (d, k, p, q)
    return steps, incs

def relabel(steps, A, H):
    out = []
    for (x, y) in steps:
        out.append((x - A, y - H))
    return out

if __name__ == "__main__":
    f23_chain_check()
    print("\n== path-BFS chain extraction for F(3,4)@(26,13), F(2,5)@(34,17), F(3,5)@(40,17)")
    for (d, k, p, q) in [(26, 13, 3, 4), (34, 17, 2, 5), (40, 17, 3, 5), (22, 11, 2, 4)]:
        W, A, H, B = window_params(d, k)
        steps, incs = extract_chain(d, k, p, q)
        tot = sum(incs)
        assert tot == fpq_value(k, p, q), (d, k, p, q, tot)
        print(f"(d={d},k={k}) F({p},{q}) inc={tot}: depth={len(steps)}")
        print(f"  steps (A,H)-relative: {relabel(steps, A, H)}")
        print(f"  incs: {incs}")
