#!/usr/bin/env python3
# Independent Python xcheck for the DEF4-D4 claim: H(s-4, X, s-8), s=8..24.
# Raw recursion engine (independent of the JS engine), independent law port.
import sys
from xcheck_common import partitions, H

def parp(s): return 2 * (s % 2)

def law(s, X):
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y: return parp(s)                     # ones
    if len(Y) == 1:                              # m1
        if Y[0] == 2: return 1                   # m=2 singularity
        if r == 0: return 0
        if r == 1: return 1
        return parp(s)                           # r >= 2
    if all(y == 2 for y in Y):                    # p2
        return 1 if r == 1 else parp(s)
    mu = Y[-1]
    if mu >= 3:                                  # p3/mu3/mu4/mu5 unified
        if r == 0: return 0
        if r == 1: return 1
        return parp(s)                           # r >= 2
    # mu2 (min=2, mixed)
    return 1 if r == 1 else parp(s)

tot = bad = 0
for s in range(8, 25):
    for X in partitions(s):
        v = H(s - 4, X, s - 8)
        p = law(s, X)
        tot += 1
        if v != p:
            bad += 1
            if bad <= 10: print('BAD s=%d X=%s engine=%d law=%d' % (s, X, v, p))
print('DEF4-D4 python xcheck: s=8..24 fams=%d bad=%d' % (tot, bad))
sys.exit(0 if bad == 0 else 1)
