#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem W' verification: general constructive chains for F(p,q), ALL p != q >= 1.

Left branch (k <= d, hole H = A+k), p >= 1, q >= 2, k >= p+q+3:
  phase 1 (q steps):   (x,y) = (A-i+1, H-i),  i = 1..q        inc = 2k
  phase 2 (p+1 steps): (x,y) = (A+2-j, H-q-j), j = 1..p+1     inc = 2k-2q-2
  total = 2k(p+q+1) - 2(p+1)(q+1) = F(p,q)
  witness: {A-p, A-q} U [A+2, A+2d] \\ {H-(p+q+1)}
The q=1 case (p >= 2) is Theorem W (F(u) chain, phase 1: u steps, phase 2: 2 steps).
Together: ALL F(p,q), p != q >= 1, have constructive chains (left branch).

Right branch (k > d, j = 2d-k = m): pattern extracted by path BFS, verified here.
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
    if k <= d:
        return tuple(sorted({A-p, A-q} | (set(range(A+2, B+1)) - {H-s})))
    else:
        return tuple(sorted({B+1, B+p+q-1} | (set(range(A, B-1)) - {H+s})))

def fpq_value(d, k, p, q):
    if k <= d:
        return 2*k*(p+q+1) - 2*(p+1)*(q+1)
    return 2*(2*d-k)*(p+q+1) - 4*(p+q)

def fpq_chain_steps(d, k, p, q):
    """Theorem W' chain steps (left branch, q >= 2; right branch pattern)."""
    W, A, H, B = window_params(d, k)
    if k <= d:
        assert q >= 2 and k >= p + q + 3
        steps = [(A - i + 1, H - i) for i in range(1, q + 1)]
        steps += [(A + 2 - j, H - q - j) for j in range(1, p + 2)]
        incs = [2*k] * q + [2*k - 2*q - 2] * (p + 1)
        return steps, incs
    else:
        # right branch: pattern extracted by path BFS (fpq_right_probe.py):
        #   steps 1-4: (H+1, B), (H+2, B-1), (H+3, B+1), (H+4, B)
        #   steps i = 5..p+q+1: (H+i, B+i-3)
        #   incs: [2j, 2j-4, 2j-2, 2j-6] + [2j-4]*(p+q-3)
        #   total = 2j(p+q+1) - 4(p+q)
        j = 2 * d - k
        assert j >= p + q + 3
        steps = [(H + 1, B), (H + 2, B - 1), (H + 3, B + 1), (H + 4, B)]
        steps += [(H + i, B + i - 3) for i in range(5, p + q + 2)]
        incs = [2*j, 2*j - 4, 2*j - 2, 2*j - 6] + [2*j - 4] * (p + q - 3)
        assert len(steps) == p + q + 1 and len(incs) == len(steps)
        return steps, incs

def verify_box(pmax=6, kmax=40, dmax=40):
    print(f"== Theorem W' box: 1<=p<q<={pmax}, all k>=p+q+3 (k<=d<=min(dmax,2k)), both branches")
    n = 0
    for p in range(1, pmax):
        for q in range(p + 1, pmax + 1):
            for d in range(p + q + 3, dmax + 1):
                for k in range(1, 2 * d):
                    m = min(k, 2 * d - k)
                    if m < p + q + 3 or m > kmax:
                        continue
                    if k > d and 2 * d - k < p + q + 3:
                        continue
                    if k <= d and k < p + q + 3:
                        continue
                    if k > d and d < p + q + 3:
                        continue
                    W, A, H, B = window_params(d, k)
                    steps, incs = fpq_chain_steps(d, k, p, q)
                    cur = W
                    got = []
                    for (x, y) in steps:
                        cur = apply_exchange(cur, x, y)
                        got.append(norm_of(cur))
                    mu1 = norm_of(W)
                    got = [g - mu1 for g in got]
                    # cumulative increments per step:
                    diffs = [got[0]] + [got[i] - got[i-1] for i in range(1, len(got))]
                    assert diffs == incs, (d, k, p, q, diffs, incs)
                    assert cur == fpq_witness(d, k, p, q), (d, k, p, q)
                    assert sum(diffs) == fpq_value(d, k, p, q), (d, k, p, q, sum(diffs))
                    n += 1
    print(f"Theorem W' PASS ({n} chains)")
    return n

def verify_q1_fallback():
    print("== q=1 (Theorem W F(u) chains) still valid: spot check u=2..6")
    for u in range(2, 7):
        for (d, k) in [(2*(u+4), u+4), (u+5, u+4), (3*(u+4), u+4)]:
            m = min(k, 2*d-k)
            if m < u + 4:
                continue
            W, A, H, B = window_params(d, k)
            if k <= d:
                steps = [(A - i + 1, H - i) for i in range(1, u + 1)]
                steps += [(A + 1, H - u - 1), (A, H - u - 2)]
            else:
                steps = [(H + i, B + i - 1) for i in range(1, u + 1)]
                steps += [(H + u + 1, B - 1), (H + u + 2, B)]
            cur = W
            for (x, y) in steps:
                cur = apply_exchange(cur, x, y)
            assert cur == fpq_witness(d, k, u, 1), (d, k, u)
            assert norm_of(cur) - norm_of(W) == fpq_value(d, k, u, 1)
    print("q=1 fallback PASS")

if __name__ == "__main__":
    verify_box()
    verify_q1_fallback()
    print("ALL PASS")
