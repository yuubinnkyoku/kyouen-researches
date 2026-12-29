#!/usr/bin/env python3
"""rowengine.py - c-invariant row recursion, derived from pinned engine semantics.

Row_c(X, y) = H(y + B(X) - c, X, y)  (w = B - c diagonal coords; corner row c=1).
Derived recursion (c invariant under all engine moves; R = y+B(X)-c):
  R == 0            -> 0            (engine base case)
  otherwise         -> mex( {Row_c(Xs,y)} u {Row_c(Xr,y+1)} u {1^Row_c(X,y-1)} )
children have s-1 stones; well-founded on (s, y) lex (removal child: s-1, y+1).
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)

def B(X):
    return sum(X) + len(X) - 1

@lru_cache(maxsize=None)
def row(c, X, y):
    if y + B(X) - c == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(row(c, Y, y))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(row(c, Y, y + 1))
    if y >= 1:
        opts.add(1 ^ row(c, X, y - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def row_window(c, X, ymax):
    return [row(c, X, y) for y in range(ymax + 1)]
