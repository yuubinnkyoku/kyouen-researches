#!/usr/bin/env python3
"""indep_engine.py - independent implementation of the documented H rules.

Rules (transcribed from the game definition, NOT from engine.py source):
A position is (R, X, z) with R>=0 a move budget, X a multiset of pile sizes,
z >= 0 a toggle counter. Value V(R, X, z):
  - R == 0  ->  0.
  - Otherwise the player picks one move:
      * choose a pile size value v present in X:
          - if v >= 2: replace one pile of size v by v-1. Child (R-1, X', z).
          - if v == 1: remove one pile of size 1. Child (R-1, X', z+1).
        (choosing among equal pile sizes gives the same child, so the move
         is indexed by the distinct VALUES only)
      * if z >= 1: "toggle move": child position (R-1, X, z-1) but its value
        counts as 1 XOR V(R-1, X, z-1).
  - Value = mex of the set of child values.
Implementation: explicit memo dict, iterative post-order via an explicit
stack (no lru_cache, no recursion), sorted-tuple keys - a different code
path from the pinned engine.
"""
import hashlib
import os

def V(R, X, z, _memo=None, _stack_limit=10**7):
    if _memo is None:
        _memo = {}
    key = (R, X, z)
    if key in _memo:
        return _memo[key]
    stack = [key]
    while stack:
        (r, x, zz) = stack[-1]
        k = (r, x, zz)
        if k in _memo:
            stack.pop()
            continue
        if r == 0:
            _memo[k] = 0
            stack.pop()
            continue
        # gather children keys
        children = []
        vals = sorted(set(x), reverse=True)
        for v in vals:
            lst = list(x)
            lst.remove(v)
            if v >= 2:
                lst.append(v - 1)
                children.append((r - 1, tuple(sorted(lst, reverse=True)), zz))
            else:
                children.append((r - 1, tuple(sorted(lst, reverse=True)), zz + 1))
        if zz >= 1:
            children.append((r - 1, x, zz - 1))
        missing = [c for c in children if c not in _memo]
        if missing:
            stack.extend(missing)
            continue
        opts = set()
        for i, v in enumerate(vals):
            lst = list(x)
            lst.remove(v)
            if v >= 2:
                opts.add(_memo[children[i]])
            else:
                opts.add(_memo[children[i]])
        if zz >= 1:
            opts.add(1 ^ _memo[(r - 1, x, zz - 1)])
        g = 0
        while g in opts:
            g += 1
        _memo[k] = g
        stack.pop()
    return _memo[key]
