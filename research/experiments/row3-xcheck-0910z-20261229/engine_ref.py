#!/usr/bin/env python3
"""engine_ref.py - pinned raw engine H(R,X,z), byte-identical semantics to the
0915z row3-master kit engine.py (pinned git blob 447f639d semantics), with a
BOUNDED memo (cleared when it exceeds LIMIT entries; pure function so this
only affects speed, never values).

H(R, X, z):
  R == 0 -> 0
  options:
    for each DISTINCT pile value x in X:
      x >= 2: stone child (x -> x-1), same z           -> H(R-1, Y, z)
      x == 1: removal child (drop the 1), z+1          -> H(R-1, Y, z+1)
    z >= 1: toggle                                     -> 1 ^ H(R-1, X, z-1)
  return mex(options)
"""
import sys
sys.setrecursionlimit(1000000)

LIMIT = 300_000
memo = {}

def H(R, X, z):
    key = (R, X, z)
    v = memo.get(key)
    if v is not None:
        return v
    if R == 0:
        memo[key] = 0
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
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
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out
