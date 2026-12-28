#!/usr/bin/env python3
# Independent Python xcheck for the DEF5-D6 claim: H(s-5, X, s-11), s=11..24.
# Raw recursion engine (independent of the JS engine), independent law port.
import sys
from xcheck_common import partitions, H

def par(s): return 2 * (1 - (s % 2))

def law(s, X):
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y: return par(s)                      # ones
    if len(Y) == 1:                              # m1
        if Y[0] == 2: return 0
        if r == 0: return 0
        if r == 1: return 1
        if r == 2: return 0
        return par(s)                           # r >= 3
    if all(y == 2 for y in Y):                   # p2
        return 0 if r == 2 else par(s)
    if all(y == 3 for y in Y):                   # p3
        if r == 1: return 1
        if r == 2: return 0
        return par(s)
    mu = Y[-1]
    R2 = [y for y in Y if y != 2]
    j = len(Y) - len(R2)
    if mu >= 4:                                  # mu4/mu5 unified
        if r == 0: return 0
        if r == 1: return 1
        if r == 2: return 0
        return par(s)
    if mu == 3:                                  # mu3 (same law as p3)
        if r == 1: return 1
        if r == 2: return 0
        return par(s)
    # mu2
    if r == 1: return par(s)
    if r == 2: return 0
    if r >= 3: return par(s)
    # r == 0
    if j == 1: return 1
    if len(R2) == 1 and R2[0] == 3: return 1
    return par(s)

tot = bad = 0
for s in range(11, 25):
    for X in partitions(s):
        v = H(s - 5, X, s - 11)
        p = law(s, X)
        tot += 1
        if v != p:
            bad += 1
            if bad <= 10: print('BAD s=%d X=%s engine=%d law=%d' % (s, X, v, p))
print('DEF5-D6 python xcheck: s=11..24 fams=%d bad=%d' % (tot, bad))
sys.exit(0 if bad == 0 else 1)
