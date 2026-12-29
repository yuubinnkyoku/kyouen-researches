#!/usr/bin/env python3
"""rowengine_mine.py - INDEPENDENT c-invariant row recursion.

Row_c(X, y) = H(y + B(X) - c, X, y),  B(X) = s + k - 1.

Derived independently from the pinned engine semantics:
  R == 0 -> 0
  stone child (x>=2): same y, B-1        -> Row_c(Xs, y)
  removal child (x==1): y+1, B-2         -> Row_c(Xr, y+1)
  toggle: y-1                             -> 1 ^ Row_c(X, y-1)
Well-founded: lex (s, -y); base R==0 and the empty composition (all rows 0).
Bounded memo (pure function; clearing only affects speed).
"""
import sys
sys.setrecursionlimit(1000000)

LIMIT = 250_000
memo = {}

def B(X):
    return sum(X) + len(X) - 1

def row(c, X, y):
    key = (c, X, y)
    if key in memo:
        return memo[key]
    R = y + B(X) - c
    if R == 0:
        memo[key] = 0
        return 0
    if len(X) == 0:
        # empty composition: engine has no piles; toggle-only chain -> all 0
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
            opts.add(row(c, child, y))
        else:
            child = tuple(sorted(rest, reverse=True))
            opts.add(row(c, child, y + 1))
    if y >= 1:
        opts.add(1 ^ row(c, X, y - 1))
    g = 0
    while g in opts:
        g += 1
    if len(memo) >= LIMIT:
        memo.clear()
    memo[key] = g
    return g

def cache_clear():
    memo.clear()

def row_window(c, X, ymax):
    return [row(c, X, y) for y in range(ymax + 1)]
