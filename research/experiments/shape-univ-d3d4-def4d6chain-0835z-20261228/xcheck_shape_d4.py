#!/usr/bin/env python3
# Independent Python xcheck for the S4 shape law at kappa=3,4, s<=20.
# Raw recursion engine (independent of the JS engine), independent law port.
import sys
from xcheck_common import partitions, H

def par(s): return 2 * (1 - (s % 2))
def parp(s): return 2 * (s % 2)

def s4(s, X, P):
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y: return P(s)
    if len(Y) == 1:
        if Y[0] == 2: return 1
        if r == 0: return 0
        if r == 1: return 1
        return P(s)
    if all(y == 2 for y in Y): return 1 if r == 1 else P(s)
    mu = Y[-1]
    if mu >= 3:
        if r == 0: return 0
        if r == 1: return 1
        return P(s)
    return 1 if r == 1 else P(s)

tot = bad = 0
for kap in (3, 4):
    P = par if kap % 2 == 1 else parp
    for s in range(kap + 4, 21):
        for X in partitions(s):
            v = H(s - kap, X, s - kap - 4)
            p = s4(s, X, P)
            tot += 1
            if v != p:
                bad += 1
                if bad <= 10: print('BAD kap=%d s=%d X=%s engine=%d law=%d' % (kap, s, X, v, p))
print('S4 python xcheck: kap=3,4 s<=20 fams=%d bad=%d' % (tot, bad))
sys.exit(0 if bad == 0 else 1)
