# Independent Python cross-check for the DEF2-D8 law (K3601 candidate):
#   raw recursion Hraw(R, X, z) (base cases only, own memo) vs an independently
#   written port of the law, over all families s=10..30.
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return out

memo = {}
def Hraw(R, Xtup, z):
    if R == 0: return 0
    key = (R, Xtup, z)
    v = memo.get(key)
    if v is not None: return v
    opts = set()
    seen = set()
    for i, x in enumerate(Xtup):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = list(Xtup[:i]) + [x - 1] + list(Xtup[i+1:])
            Y.sort(reverse=True)
            opts.add(Hraw(R - 1, tuple(Y), z))
        else:
            Y = list(Xtup[:i]) + list(Xtup[i+1:])
            Y.sort(reverse=True)
            opts.add(Hraw(R - 1, tuple(Y), z + 1))
    if z >= 1:
        opts.add(1 ^ Hraw(R - 1, Xtup, z - 1))
    v = min(set(range(max(opts) + 2)) - opts) if opts else 0
    memo[key] = v
    return v

def parp(s): return 2 * (s % 2)

def law(s, X):
    # independent port of claims_def2d8.js
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y: return parp(s)
    if len(Y) == 1:
        m = Y[0]
        if m == 2: return 1
        if r in (1, 3): return 1
        if m % 2 == 1 and r in (0, 2): return 0
        return parp(s)
    if all(y == 2 for y in Y):
        return 1 if r == 3 else parp(s)
    if all(y == 3 for y in Y):
        if r == 3: return 1
        if r == 2 and s % 2 == 1: return 0
        return parp(s)
    mu = Y[-1]
    if mu >= 5:
        if r == 0: return 0
        if r in (1, 3): return 1
        if r == 2: return 0
        return parp(s)
    if mu == 4:
        if r in (1, 3): return 1
        if r == 2: return 0
        return parp(s)
    if mu == 3:
        if r == 0:
            n3 = sum(1 for y in Y if y == 3)
            R3 = [y for y in Y if y != 3]
            if n3 == 1 or R3 == [4]: return 1
            return parp(s)
        if r == 2: return 0
        if r == 3: return 1
        return parp(s)
    R = [y for y in Y if y != 2]
    j = len(Y) - len(R)
    mn = R[-1]
    rk = tuple(R)
    if r == 3: return 1
    if r == 0:
        if j == 1: return 1 if mn >= 4 else parp(s)
        if rk in ((5,), (4, 3), (3, 3, 3)): return 2
        return 0
    if r == 1:
        if j == 1: return 0
        return parp(s)
    return parp(s)

tot = 0; bad = 0
for s in range(10, 31):
    for fam in partitions(s):
        tot += 1
        v = Hraw(s - 2, fam, s - 10)
        c = law(s, list(fam))
        if v != c:
            bad += 1
            if bad <= 10: print('BAD s=%d X=%s v=%d claim=%d' % (s, fam, v, c))
    if s % 5 == 0:
        memo.clear()
print('tot=%d bad=%d' % (tot, bad))
