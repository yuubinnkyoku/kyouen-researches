#!/usr/bin/env python3
# Independent Python xcheck for the DEF5-D3 collapse claim: H(s-5, X, s-8), s=8..24.
# Raw recursion engine (independent of the JS engine), independent law port.
import sys
from xcheck_common import partitions, H

def par(s): return 2 * (1 - (s % 2))

def law(s, X):
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y: return 0          # ones -> 0 uniformly
    if r == 0: return 1         # non-ones, no 1s -> 1 uniformly
    return par(s)               # r >= 1 -> par(s)

tot = bad = 0
for s in range(8, 25):
    for X in partitions(s):
        v = H(s - 5, X, s - 8)
        p = law(s, X)
        tot += 1
        if v != p:
            bad += 1
            if bad <= 10: print('BAD s=%d X=%s engine=%d law=%d' % (s, X, v, p))
print('DEF5-D3 python xcheck: s=8..24 fams=%d bad=%d' % (tot, bad))
sys.exit(0 if bad == 0 else 1)
