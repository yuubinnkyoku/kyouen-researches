#!/usr/bin/env python3
"""engine_mine.py - INDEPENDENT re-implementation of the pinned engine
semantics (written from the documented rules only, structurally different:
value-grouped dedup, explicit mex scan, bounded dict memo). Used as an
independent cross-implementation of engine_ref.py."""
import sys
sys.setrecursionlimit(1000000)

LIMIT = 300_000
memo = {}

def H(R, X, z):
    key = (R, X, z)
    if key in memo:
        return memo[key]
    if R == 0:
        memo[key] = 0
        return 0
    opts = set()
    byval = {}
    for x in X:
        byval.setdefault(x, 0)
        byval[x] += 1
    for x in byval:
        rest = list(X)
        rest.remove(x)
        if x >= 2:
            child = tuple(sorted(rest + [x - 1], reverse=True))
            opts.add(H(R - 1, child, z))
        else:
            child = tuple(sorted(rest, reverse=True))
            opts.add(H(R - 1, child, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    if len(memo) >= LIMIT:
        memo.clear()
    memo[key] = g
    return g

def cache_clear():
    memo.clear()

def partitions(s):
    """Independent partition generator (recursive descent over parts)."""
    out = []
    def rec(rem, maxpart, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        if maxpart == 0:
            return
        for first in range(min(maxpart, rem), 0, -1):
            cur.append(first)
            rec(rem - first, first, cur)
            cur.pop()
    rec(s, s, [])
    return out
