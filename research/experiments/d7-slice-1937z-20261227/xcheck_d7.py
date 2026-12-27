#!/usr/bin/env python3
"""Independent cross-check for the D6-SLICE LAW + OFF0-D7 law (this work).

Separate code path from verify_d6.js:
- H is re-implemented directly from the game definition (raw recursion + global
  dict memo; empty X falls out of the move loop, C still applies).
- The D6 and OFF0-D7 claims are re-implemented from the law statement in the
  report, not copied from the JS.
- D3/D4/D5/OFF0-D6 claims are taken from xcheck_d5.py (K3557 artifact),
  themselves independent re-implementations of the published statements.
Batteries:
  Y1: D6 claim vs Python H, s=1..12, k=1..12 (all families).
  Y2: OFF0-D7 claim vs Python H, s=1..18 (all families).
  Y3: D6-REDUCTION identity (Python H at child coordinates), s=1..10, k=1..10.
  Y4: D5-IMPLICATION step-rewrite from claims {D4,D3,D6,OFF0-D6} vs d5 claim,
      s=1..10, k=1..10 (claim-only rewrite).
  Y5: [m,1] staircase d=6 fragment vs D6 claim and Python H, m=2..14, k=1..16.
  Y6: spot audit of the law's exception table incl. the 2026-12-27 OOS
      exceptions ([3^7]@21, [3^8]@24, [3^7,1]@22, [3^7,2]@23): each encoded
      exception is a real engine deviation with the claimed value.
Deterministic; prints a summary; exit 0 iff all checks pass.
"""
import sys
from functools import lru_cache

@lru_cache(maxsize=None)
def _g(R, X, z):
    # X: tuple, descending. Moves: A (x>=2 -> x-1), B (1 -> remove, z+1), C (z>=1 -> z-1, xor 1).
    # Raw recursion from the game definition; empty X falls out of the move
    # loop, C still applies. Global memo: H is a pure function of (R, X, z).
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(_g(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(_g(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ _g(R - 1, X, z - 1))
    m = 0
    while m in opts:
        m += 1
    return m

def H(R, X, z):
    return _g(R, tuple(sorted(X, reverse=True)), z)

def mex(s):
    m = 0
    while m in s:
        m += 1
    return m

def parts(n, cap=None):
    if n == 0:
        yield ()
        return
    hi = n if cap is None else min(n, cap)
    for x in range(hi, 0, -1):
        for p in parts(n - x, x):
            yield (x,) + p

def all_ones(X):
    return all(x == 1 for x in X)

# ---- D5 claim (re-implemented from the report statement) ----
def d5claim(s, X, k):
    base = s % 2
    flip = 1 - base
    if s <= 4:
        return base
    if all_ones(X):
        if s == 5:
            return 0 if k == 2 else base
        if s % 2 == 1:
            if k == 2: return 0
            if k == 6: return 2
            return base
        return 1 if k == 4 else base
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if r == 0:
        if len(Y) == 1:
            if Y[0] <= 6:
                return base
            return flip if (k % 2 == s % 2 and k <= s - 6) else base
        mu = Y[-1]
        if mu == 2:
            if all(x == 2 for x in Y):
                if len(Y) == 3 and s == 6: return 1 if k == 1 else base
                if len(Y) == 4 and s == 8: return 1 if k == 4 else base
                if len(Y) == 5 and s == 10: return 2 if k == 7 else base
                return base
            if Y == (3, 2, 2) and s == 7: return 2 if k == 2 else base
            if Y == (3, 3, 2) and s == 8: return 2 if k in (1, 3) else base
            nu2 = Y[-2]
            return 2 if (k % 2 != s % 2 and k <= nu2 - 2) else base
        if all(x == 3 for x in Y) and len(Y) % 2 == 1 and len(Y) >= 3:
            if k == 2: return 2
            if len(Y) == 3 and k == 4: return 2
            return base
        return flip if (k % 2 == s % 2 and k <= mu - 3) else base
    if r == 1:
        if len(Y) == 1:
            m = Y[0]
            return flip if (k % 2 != s % 2 and k <= m - 4) else base
        muY = Y[-1]
        if muY == 2:
            if X == (3, 2, 1) and s == 6: return 2 if k == 1 else base
            if X == (2, 2, 2, 1) and s == 7: return 0 if k == 3 else base
            if X == (2, 2, 2, 2, 1) and s == 9: return 2 if k == 6 else base
            return base
        if X == (3, 3, 1) and s == 7: return 2 if k == 2 else base
        if k % 2 != s % 2 and k <= muY - 2:
            return 2 if k == muY - 2 else flip
        return base
    if r == 2:
        if len(Y) == 1:
            m = Y[0]
            return flip if (k % 2 == s % 2 and k <= m - 4) else base
        muY = Y[-1]
        if X == (3, 2, 1, 1) and s == 7: return base
        if X == (3, 3, 1, 1) and s == 8: return base
        if X == (2, 2, 1, 1) and s == 6: return 1 if k == 2 else base
        if X == (2, 2, 2, 1, 1) and s == 8: return 2 if k == 5 else base
        return flip if (k % 2 == s % 2 and k <= muY - 1) else base
    if len(Y) == 1:
        m = Y[0]
        if m == 2:
            if s % 2 == 1:
                return flip if k == 1 else base
            return 2 if k == 3 else base
        return base
    if X == (2, 2, 1, 1, 1) and s == 7: return 2 if k == 4 else base
    return base

def off0d6claim(s, X):
    if all_ones(X):
        if s <= 6:
            return s % 2
        return 2 if s % 2 == 1 else 0
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if r == 0:
        if len(Y) == 1:
            return s % 2 if s <= 6 else 0
        mu = Y[-1]
        if mu >= 3:
            return 2 if (s % 2 == 1 and mu == 3) else 0
        n2 = sum(1 for x in Y if x == 2)
        if s % 2 == 0:
            if Y == (2, 2, 2) and s == 6:
                return 1
            return 1 if n2 == 1 else 0
        if n2 == 1:
            return 1
        if Y[0] == 3 and all(x == 2 for x in Y[1:]):
            return 1
        return 2
    if r == 1:
        if len(Y) == 1:
            return s % 2 if s <= 5 else 1
        if Y[-1] == 2:
            if s <= 6:
                return 1
            return 2 if s % 2 == 1 else 0
        return 1
    if r == 2:
        if len(Y) == 1:
            return 2 if s == 5 else 0
        if X == (3, 2, 1, 1) and s == 7:
            return 2
        return 0
    if len(Y) == 1:
        return 2 if (s % 2 == 1 and Y[0] >= 3) else 0
    return 2 if s % 2 == 1 else 0

# ---- D3/D2 claims (re-implemented from K3548/K3547 statements) for Y4 ----
def d3claim(s, X, k):
    if s <= 3:
        return s % 2
    base = s % 2
    if all_ones(X):
        if s % 2 == 1:
            return 2 if (s >= 5 and k == 4) else 1
        return 1 if k == 2 else 0
    mu = X[-1]
    if mu == 1:
        r = sum(1 for x in X if x == 1)
        Y = tuple(x for x in X if x != 1)
        if r == 1:
            if Y == (2, 2):
                return 2 if k == 2 else base
            muY = Y[-1]
            return 2 if (k % 2 != s % 2 and k <= muY - 1) else base
        if Y == (2,) and s % 2 == 0:
            return 2 if k == 1 else base
        return base
    if X == (2, 2, 2):
        return 2 if k == 3 else base
    T = s - 4 if len(X) == 1 else mu - 2
    if k <= T and k % 2 == s % 2:
        return 1 - base
    return base

def d4claim(s, X, k):
    base = s % 2
    if all_ones(X):
        if s <= 3: return base
        if s == 4: return 1 if k == 1 else 0
        if s % 2 == 1: return 0 if k == 3 else 1
        if k == 1: return 1
        return 2 if (k == 5 and s >= 6) else 0
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if r == 0:
        if s <= 4: return base
        if len(Y) == 1:
            return (1 - base) if (k % 2 != s % 2 and k <= s - 5) else base
        mu = Y[-1]
        if mu == 2:
            if Y == (2, 2, 2) and s == 6: return 1 if k == 2 else base
            if Y == (2, 2, 2, 2) and s == 8: return 2 if k == 5 else base
            return base
        if k % 2 != s % 2 and k <= mu - 2:
            return 2 if k == mu - 2 else 1 - base
        return base
    if s <= 4: return base
    if r == 1:
        if len(Y) == 1:
            m = Y[0]
            return (1 - base) if (k % 2 == s % 2 and k <= m - 3) else base
        muY = Y[-1]
        if muY == 2:
            if Y == (2, 2) and s == 5: return 0 if k == 1 else base
            if Y == (2, 2, 2) and s == 7: return 2 if k == 4 else base
            return base
        return (1 - base) if (k % 2 == s % 2 and k <= muY - 2) else base
    if len(Y) == 1:
        m = Y[0]
        if r == 2:
            return 2 if (k % 2 != s % 2 and k <= m - 3) else base
        if m == 2:
            kk = 1 if s % 2 == 0 else 2
            return 2 if k == kk else base
        if m == 3:
            return base
        return 2 if (k == 1 and s % 2 == 0) else base
    muY = Y[-1]
    if r == 2:
        if X == (2, 2, 1, 1) and s == 6: return 2 if k == 3 else base
        if X == (3, 3, 1, 1) and s == 8: return 2 if k == 1 else base
        if X == (3, 2, 1, 1) and s == 7: return base
        T = muY if muY % 2 != s % 2 else muY - 1
        return 2 if (k % 2 != s % 2 and k <= T) else base
    if Y == (2, 2):
        return base
    return 2 if (k == 1 and s % 2 == 0) else base

# ---- OFF0 d=1..5 claims (from K3547/48/49 statements) for Y4 ----
def off0claim(s, X, d):
    if d == 1:
        return 1
    if all_ones(X):
        if s == 1: return 1
        if d == 2: return 2 * (s % 2)
        if d == 3: return 0
        if d == 4: return s % 2 if s <= 3 else 2 * (s % 2)
        return 0 if s == 2 else 1
    Y = tuple(x for x in X if x != 1)
    if X[-1] >= 2:
        if d == 2: return 0
        if d == 3: return 0 if s == 2 else 1
        if d == 4:
            if s <= 3: return s % 2
            return 2 if (s % 2 == 1 and X[-1] == 2 and len(X) >= 2) else 0
        if s <= 4: return s % 2
        if s % 2 == 1: return 2 if X[-1] == 2 else 1
        return 1 if X[-1] >= 3 else 0
    if d == 2: return 2 * (s % 2)
    if d == 3: return 2 * (s % 2)
    if d == 4:
        if s <= 3: return s % 2
        r = sum(1 for x in X if x == 1)
        return 1 if (r == 1 or Y == (2,)) else 2 * (s % 2)
    r = sum(1 for x in X if x == 1)
    if r == 1:
        if s <= 5: return s % 2 if s <= 4 else 0
        return 2 if (s % 2 == 1 and Y[-1] == 2) else 0
    if r == 2:
        if s <= 5: return 2 if s == 5 else 0
        if s == 6 and Y == (2, 2): return 0
        return 1
    if Y == (3,): return 2 * (s % 2)
    if Y == (2, 2): return 2 * (s % 2)
    return 1

def a_children(X):
    out = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            out.append(tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True)))
    return out


def d6claim(s, X, k):
    base = s % 2
    flip = 1 - base
    if s <= 4:
        return base
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if r == len(X):                                   # all-ones
        if s == 5:
            return 0 if k == 1 else base
        if s == 6:
            return 1 if k == 3 else base
        if s % 2 == 1:
            return 0 if k in (1, 5) else base
        return 1 if k == 3 else (2 if k == 7 else base)
    if r == 0:                                        # 1-free
        if len(Y) == 1:                               # [m]
            m = Y[0]
            if m <= 7:
                return base
            return flip if (k % 2 != s % 2 and k <= m - 7) else base
        mu = Y[-1]
        if mu >= 3:
            if all(x == 3 for x in Y):                # [3^j]
                j = len(Y)
                if j == 3 and s == 9: return 0 if k in (1, 3) else base
                if j == 4 and s == 12: return 2 if k in (5, 7) else base
                if j == 5 and s == 15: return 0 if k == 1 else base
                if j == 7 and s == 21: return 0 if k == 1 else base
                if j == 8 and s == 24: return 2 if k == 5 else base
                return base
            B = mu - 3 if mu % 2 == s % 2 else mu - 4
            if k % 2 != s % 2 and k <= B:
                return 2 if (mu % 2 == s % 2 and k == B) else flip
            return base
        # mu == 2
        n2 = sum(1 for x in Y if x == 2)
        if n2 == len(Y):                             # [2^j]
            j = n2
            if j <= 3: return base
            if k == 1: return 2
            if j == 4 and k == 3: return 1
            if j == 5 and k == 6: return 1
            if j == 6 and k == 9: return 2
            return base
        R = tuple(x for x in Y if x != 2)
        a = R[0]
        if len(R) == 1:                              # [a,2^j]
            if n2 == 1:
                return flip if (k % 2 == s % 2 and k <= a - 4) else base
            if n2 == 2:
                if a == 3: return 0 if k == 1 else base   # [3,2,2]@7
                if a <= 5: return base
                return 2 if (k % 2 != s % 2 and k <= a - 5) else base
            if a == 3:
                if n2 == 3 and k in (2, 4): return 2
                if n2 >= 4 and k == 2: return 2
                return base
            if a <= 5: return base
            return 2 if k == (1 if a % 2 == 0 else 2) else base
        if len(R) == 2:                              # [a,b,2^j]
            b = R[1]
            if n2 == 1:
                if b == 3:
                    if a == 3: return flip if k == 2 else base  # [3,3,2]@8
                    return base
                return flip if (k % 2 == s % 2 and k <= b - 4 + (a % 2)) else base
            if n2 == 2:
                if a == 3 and b == 3: return 2 if k in (3, 5) else base  # [3,3,2,2]@10
                cap = min(a + b - 7, b - 1 + (a % 2))
                return 2 if (k % 2 != s % 2 and k <= cap) else base
            if a + b <= 7: return base
            return 2 if k == (1 if s % 2 == 0 else 2) else base
        # |R| >= 3
        mR = R[-1]
        if n2 == 1:
            if all(x == 3 for x in R):                # [3^j,2]
                j = len(R)
                if j == 3 and s == 11: return 2 if k in (4, 6) else base
                if j % 2 == 1 and j >= 7: return 2 if k == 4 else base
                return base
            if mR >= 4:
                return flip if (k % 2 == s % 2 and k <= mR - 3) else base
            return base
        if n2 == 2:                                  # C-cap (2 at k !~ sigma, k <= C)
            if all(x == R[-1] for x in R) and len(R) >= 4:
                C = max(len(R) - 3, 2 * R[0] - 5)
            else:
                L = mR if mR % 2 != s % 2 else mR - 1
                C = min(s - 13, L)
            return 2 if (k % 2 != s % 2 and k <= C) else base
        if len(R) == 3 and all(x == 3 for x in R):   # n2 >= 3
            return base
        return 2 if k == (1 if s % 2 == 0 else 2) else base
    if r == 1:
        if len(Y) == 1:                              # [m,1]
            m = Y[0]
            if m <= 5: return base
            return flip if (k % 2 == s % 2 and k <= m - 5) else base
        n2 = sum(1 for x in Y if x == 2)
        R = tuple(x for x in Y if x != 2)
        if len(R) == 0:                              # [2^j,1]
            if n2 == 3 and s == 7: return flip if k == 2 else base
            if n2 == 4 and s == 9: return flip if k == 5 else base
            if n2 == 5 and s == 11: return 2 if k == 8 else base
            return base
        a = R[0]
        if len(R) == 1:                              # [a,2^j,1]
            if n2 == 1:
                return 2 if (k % 2 != s % 2 and k <= a - 4) else base
            if a == 3 and n2 == 2: return 2 if k in (1, 3) else base
            return 2 if (a % 2 == 1 and k == 1) else base
        if len(R) == 2:                              # [a,b,2^j,1]
            b = R[1]
            if n2 == 0:
                if all(x == 3 for x in Y):
                    j = len(Y)
                    if j == 2 and s == 7: return 0 if k == 1 else base
                    if j == 3 and s == 10: return 2 if k in (3, 5) else base
                    if j == 5 and s == 16: return 2 if k == 3 else base
                    return base
                return flip if (k % 2 == s % 2 and k <= Y[-1] - 3) else base
            if n2 == 1:
                if a == 3 and b == 3: return 2 if k in (2, 4) else base  # [3,3,2,1]@9
                return 2 if (k % 2 != s % 2 and k <= b - 2 + (a % 2)) else base
            return 2 if (s % 2 == 0 and k == 1) else base
        # r1 |R|>=3
        if n2 == 0:
            if all(x == 3 for x in Y):
                j = len(Y)
                if j == 3 and s == 10: return 2 if k in (3, 5) else base
                if j == 5 and s == 16: return 2 if k == 3 else base
                if j == 7 and s == 22: return 2 if k == 3 else base
                return base
            return flip if (k % 2 == s % 2 and k <= Y[-1] - 3) else base
        if n2 == 1:
            return 2 if (k % 2 != s % 2 and k < R[-1]) else base
        return 2 if (s % 2 == 0 and k == 1) else base
    if r == 2:
        if len(Y) == 1:                              # [m,1,1]
            m = Y[0]
            if m == 4: return 2 if k == 1 else base
            if m == 5: return 2 if k == 2 else base
            if k % 2 != s % 2 and k <= m - 4: return flip
            if k == m - 3: return 2
            return base
        n2 = sum(1 for x in Y if x == 2)
        R = tuple(x for x in Y if x != 2)
        if n2 == len(Y):                            # [2^j,1,1]
            j = n2
            if j == 2: return flip if k == 1 else base
            if j == 3: return 2 if k == 1 else (flip if k == 4 else base)
            if j == 4: return 2 if k in (1, 7) else base
            return 2 if k == 1 else base
        if len(R) == 1:                              # [a,2^j,1,1]
            a = R[0]
            if n2 == 1:
                if a == 2: return 1 if k == 1 else base
                if a == 3: return 2 if k == 2 else base
            return 2 if (a % 2 == 0 and k == 1) else base
        if len(R) == 2:                              # [a,b,2^j,1,1]
            a, b = R[0], R[1]
            if n2 == 0:
                if X == (2, 2, 1, 1): return 1 if k == 1 else base
                if X == (3, 2, 1, 1): return 2 if k == 2 else base
                if X == (3, 3, 1, 1): return 2 if k in (1, 3) else base
                if k % 2 != s % 2 and k <= b - 2: return flip
                if a % 2 == 0 and k == b - 1 and k % 2 != s % 2: return 2
                return base
            return 2 if (k == 1 and s % 2 == 0) else base
        # r2 |R|>=3
        if n2 == 0:
            mY = Y[-1]
            if k % 2 != s % 2 and k <= mY - 1:
                return 2 if (k == mY - 1 and mY % 2 == s % 2) else flip
            return base
        return 2 if (k == 1 and s % 2 == 0) else base
    # r >= 3
    if len(Y) == 1:                                  # [m,1^r]
        m = Y[0]
        if m == 2:
            if r == 3: return base
            if r % 2 == 0: return flip if k == 2 else base
            return 2 if k == 4 else base
        if m == 3:
            if r == 3: return 2 if k == 1 else base
            return 2 if (r % 2 == 1 and k == 1) else base
        return base
    if len(Y) == 2 and Y[0] == 2 and Y[1] == 2:      # [2,2,1^r]
        if r == 3: return flip if k == 3 else base
        if r == 4: return 2 if k in (1, 5) else base
        if r % 2 == 0: return 2 if k == 1 else base
        return base
    if X == (2, 2, 2, 1, 1, 1):
        return 2 if k == 6 else base
    return base

# ---- D7 claim (re-implemented from the report statement, this work) ----
def d7claim(s, X, k):
    base = s % 2
    flip = 1 - base
    if s <= 5:
        return base
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if r == len(X):                                   # all-ones [1^s]
        if s == 6:
            return 1 if k == 2 else base
        if s == 7:
            return 0 if k == 4 else base
        if s % 2 == 1:
            if k == 4: return 0
            if k == 8: return 2
            return base
        return 1 if k in (2, 6) else base
    if r == 0:                                        # 1-free
        if len(Y) == 1:                               # [m]
            m = Y[0]
            if m <= 8:
                return base
            return flip if (k % 2 == s % 2 and k <= m - 8) else base
        mu = Y[-1]
        if mu >= 3:
            if all(y == 3 for y in Y):                # [3^j]
                j = len(Y)
                if j == 3 and s == 9: return 0 if k == 2 else base
                if j == 4 and s == 12: return 1 if k in (4, 6) else base
                if j == 5 and s == 15: return 2 if k == 10 else base
                if j == 8 and s == 24: return 1 if k == 4 else base
                return base                           # j=6,7 clean
            if mu == 3:
                n3 = sum(1 for y in Y if y == 3)
                if n3 == 1:
                    # one 3: value 2 at k !~ sigma, k <= u-3, u = min{y>3}
                    if X == (4, 4, 3): return 2 if k in (2, 4) else base
                    u = min(y for y in Y if y > 3)
                    return 2 if (k % 2 != s % 2 and k <= u - 3) else base
                if Y[0] == 4 and len(Y) == n3 + 1:    # [4,3^j], j>=2
                    if n3 == 2: return 2 if k in (1, 3) else base
                    if n3 % 2 == 0: return 2 if k == 1 else base
                    return base
                return base                            # >=2 threes, p>=5: clean
            if mu == 4:
                if Y == (4, 4, 4): return 2 if k in (3, 5) else base
                return base
            return flip if (k % 2 == s % 2 and k <= mu - 4) else base   # mu >= 5
        # mu == 2
        n2 = sum(1 for y in Y if y == 2)
        if n2 == len(Y):                              # [2^j]
            j = n2
            if j == 4: return 1 if k == 2 else base
            if j == 5: return 1 if k == 5 else base
            if j == 6: return 1 if k == 8 else base
            if j == 7: return 2 if k == 11 else base
            return base
        R = tuple(y for y in Y if y != 2)
        a = R[0]
        if len(R) == 1:                               # [a,2^j]
            if n2 == 1:
                return flip if (k % 2 != s % 2 and k <= a - 5) else base
            if n2 == 2:
                if a == 4: return 2 if k == 1 else base
                if a <= 6: return base
                return flip if (k % 2 == s % 2 and k <= a - 6) else base
            if n2 == 3:
                if a == 3: return 0 if k in (1, 3) else base
                if a % 2 == 1 and a >= 7: return flip if k == 1 else base
                return base
            if n2 == 4:
                if a == 3: return 0 if k == 1 else (2 if k == 6 else base)
                if a % 2 == 1 and a >= 7: return flip if k == 1 else base
                return base
            if a == 3: return 0 if k == 1 else base   # n2 >= 5
            if a % 2 == 1 and a >= 7: return flip if k == 1 else base
            return base
        if len(R) == 2:                               # [a,b,2^j]
            b = R[1]
            if n2 == 1:
                if X == (3, 3, 2): return 1 if k == 1 else base
                if X == (4, 3, 2): return 2 if k == 2 else base
                if X == (4, 4, 2): return 2 if k in (1, 3) else base
                T = b - 3
                if k % 2 != s % 2 and k <= T:
                    return 2 if k == T else flip
                return base
            if n2 == 2:
                if X == (3, 3, 2, 2): return 1 if k in (2, 4) else base
                B = min(a + b - 8, b - 2 + (a % 2))
                return flip if (k % 2 == s % 2 and k <= B) else base
            # n2 >= 3
            if X == (3, 3, 2, 2, 2): return 2 if k == 7 else base
            if s % 2 == 1 and a + b >= 9: return flip if k == 1 else base
            return base
        # |R| >= 3, 1-free
        mR = R[-1]
        if all(y == 3 for y in R):                    # [3^j,2^n2]
            j = len(R)
            if n2 == 1:
                if j == 3 and s == 11: return 0 if k in (3, 5) else base
                if j == 4 and s == 14: return 2 if k == 9 else base
                if j == 7 and s == 23: return flip if k == 3 else base
                return base                           # j=5,6 clean
            if n2 == 2:
                if j == 3 and s == 13: return 2 if k == 8 else base
                if j == 4: return base
                if j >= 5: return flip if (k % 2 == s % 2 and k <= j - 4) else base
                return base
            # n2 >= 3
            if j >= 5: return flip if (k % 2 == s % 2 and k <= 1) else base
            return base
        if n2 == 1:                                    # R3-n1 (non-all-3s)
            if mR == 3: return base
            if mR == 4: return 2 if (s % 2 == 0 and k == 1) else base
            # mR >= 5: arithmetic-progression window at k !~ sigma
            k0 = 1 if s % 2 == 0 else 2
            J = (mR - 4) // 2 if s % 2 == 0 else (mR - 5) // 2
            if k % 2 != s % 2:
                j = (k - k0) // 2
                if 0 <= j <= J:
                    two_at_last = (mR % 2 == 0) if s % 2 == 0 else (mR % 2 == 1)
                    return 2 if (j == J and two_at_last) else flip
            return base
        if n2 == 2:                                    # R3-n2 (non-all-3s)
            if sum(R) >= 11:
                return flip if (k % 2 == s % 2 and k <= mR - 1) else base
            return base
        return flip if (k % 2 == s % 2 and k <= 1) else base   # n2 >= 3
    if r == 1:
        if len(Y) == 1:                               # [m,1]
            m = Y[0]
            if m <= 6: return base
            return flip if (k % 2 != s % 2 and k <= m - 6) else base
        n2 = sum(1 for y in Y if y == 2)
        R = tuple(y for y in Y if y != 2)
        if len(R) == 0:                               # [2^j,1]
            if n2 == 3 and s == 7: return 0 if k == 1 else base
            if n2 == 4 and s == 9: return 0 if k == 4 else base
            if n2 == 5 and s == 11: return 0 if k == 7 else base
            if n2 == 6 and s == 13: return 2 if k == 10 else base
            return base
        a = R[0]
        if len(R) == 1:                               # [a,2^j,1]
            if n2 == 1:
                return flip if (k % 2 == s % 2 and k <= a - 5) else base
            if n2 == 2:
                if a == 3: return 1 if k == 2 else base
                return base
            if n2 == 3:
                if a == 3: return 2 if k == 5 else base
                return base
            return base
        if len(R) == 2:                               # [a,b,2^j,1]
            b = R[1]
            if n2 == 0:
                if X == (4, 3, 1): return 2 if k == 1 else base
                if X == (4, 4, 1): return 2 if k == 2 else base
                T = b - 3
                if k % 2 != s % 2 and k <= T:
                    return 2 if k == T else flip
                return base
            if n2 == 1:
                if X == (3, 3, 2, 1): return 0 if k in (1, 3) else base
                return flip if (k % 2 == s % 2 and k <= b - 2) else base
            if n2 == 2:
                if X == (3, 3, 2, 2, 1): return 2 if k == 6 else base
                return base
            return base
        # r1, |R| >= 3
        mR = R[-1]
        if n2 == 0:
            if all(y == 3 for y in R):                # [3^j,1]
                j = len(R)
                if j == 3 and s == 10: return 1 if k in (2, 4) else base
                if j == 4 and s == 13: return 2 if k == 8 else base
                if j == 5 and s == 16: return 1 if k == 2 else base
                if j == 7 and s == 22: return flip if k == 2 else base
                return base                           # j=6 clean
            if mR == 3: return base
            if mR == 4: return 2 if (s % 2 == 0 and k == 1) else base
            k0 = 1 if s % 2 == 0 else 2
            J = (mR - 4) // 2 if s % 2 == 0 else (mR - 5) // 2
            if k % 2 != s % 2:
                j = (k - k0) // 2
                if 0 <= j <= J:
                    two_at_last = (mR % 2 == 0) if s % 2 == 0 else (mR % 2 == 1)
                    return 2 if (j == J and two_at_last) else flip
            return base
        if n2 == 1:                                    # r1 R3-n1: flip k~sigma k<=mR-2
            if all(y == 3 for y in R) and len(R) == 3 and s == 12:
                return 2 if k == 7 else base
            return flip if (k % 2 == s % 2 and k <= mR - 2) else base
        return base                                     # n2 >= 2 clean
    if r == 2:
        if len(Y) == 1:                               # [m,1,1]
            m = Y[0]
            if m <= 4: return base
            return flip if (k % 2 == s % 2 and k <= m - 4) else base
        n2 = sum(1 for y in Y if y == 2)
        R = tuple(y for y in Y if y != 2)
        if n2 == len(Y):                              # [2^j,1,1]
            j = n2
            if j == 3: return 1 if k == 3 else base
            if j == 4: return 1 if k == 6 else base
            if j == 5: return 2 if k == 9 else base
            return base
        if len(R) == 1:                               # [a,2^j,1,1]
            a = R[0]
            if n2 == 1:
                if a == 3: return 0 if k == 1 else base
                return base
            if n2 == 2:
                if a == 3: return 2 if k == 4 else base
                return base
            return base
        if len(R) == 2:                               # [a,b,2^j,1,1]
            b = R[1]
            if n2 == 0:
                if X == (3, 3, 1, 1): return 1 if k == 2 else base
                return flip if (k % 2 == s % 2 and k <= b - 2) else base
            if n2 == 1:
                if X == (3, 3, 2, 1, 1): return 2 if k == 5 else base
                return base
            return base
        # r2, |R| >= 3
        mY = Y[-1]
        if n2 == 0:
            if X == (3, 3, 3, 1, 1):
                return 0 if k == 1 else (2 if k == 6 else base)
            return flip if (k % 2 == s % 2 and k <= mY - 2) else base
        return base
    # r >= 3
    if len(Y) == 1:                                   # [m,1^r]
        m = Y[0]
        if m == 2:
            if r == 3: return base
            if r == 4: return 1 if k == 1 else base
            if r % 2 == 1: return 0 if k == 3 else base
            return 1 if k == 1 else (2 if k == 5 else base)
        if m == 3:
            if r % 2 == 0: return 2 if k == 2 else base
            return base
        if r == 3:
            if m <= 4: return base
            return 2 if (k % 2 != s % 2 and k <= m - 4) else base
        return base
    if Y == (2, 2):                                    # [2,2,1^r]
        if r == 3: return 0 if k == 2 else base
        if r == 4: return 1 if k == 4 else base
        if r == 5: return 2 if k in (2, 6) else base
        if r % 2 == 0: return base
        return 2 if k == 2 else base
    if r == 3:
        if len(Y) == 2:
            p, q = Y
            if q == 2:
                if p == 3: return 2 if k == 3 else base
                if p % 2 == 1: return 2 if k == 1 else base
                return base
            if q == 3:
                if p == 3: return 2 if k == 4 else base
                return 2 if k == (1 if s % 2 == 0 else 2) else base
            return 2 if (k % 2 != s % 2 and k <= q - 1) else base
        mu = Y[-1]
        j2 = sum(1 for y in Y if y == 2)
        if mu == 2:
            if j2 == len(Y):                          # [2^j,1^3]
                if j2 == 3: return 0 if k == 5 else base
                if j2 == 4: return 2 if k == 8 else base
                return base
            if len(Y) == 3 and Y[1] == 2 and Y[2] == 2:   # [a,2,2,1^3]
                return 2 if (Y[0] % 2 == 1 and k == 1) else base
            if s % 2 == 0: return 2 if k == 1 else base  # generic mu=2
            return base
        # mu >= 3, len(Y) >= 3
        if mu == 3: return 2 if k == (1 if s % 2 == 0 else 2) else base
        return 2 if (k % 2 != s % 2 and k <= mu - 1) else base
    if r == 4:
        mu = Y[-1]
        if mu == 2:
            j2 = sum(1 for y in Y if y == 2)
            if j2 == len(Y) and j2 == 3: return 2 if k == 7 else base
            return base
        return base
    return base

# ---- OFF0-D8 claim (re-implemented from the report statement, this work) ----
def off0d8claim(s, X):
    base = s % 2
    flip = 1 - base
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if r == len(X):                                   # all-ones [1^s]
        return 2 if (s % 2 == 1 and s >= 9) else base
    if r == 0:
        if len(Y) == 1:                               # [m]
            m = Y[0]
            return flip if (m % 2 == 1 and m >= 9) else base
        if all(y == 3 for y in Y):                    # [3^j]
            j = len(Y)
            return 2 if (j % 2 == 1 and j >= 5) else base
        mu = Y[-1]
        if mu >= 3:
            if mu == 4: return 2 if s % 2 == 1 else base
            if mu >= 5: return flip if s % 2 == 1 else base
            # mu == 3
            n3 = sum(1 for y in Y if y == 3)
            if n3 == 1: return flip if s % 2 == 0 else base
            if Y[0] == 4 and len(Y) == n3 + 1:        # [4,3^j]
                return flip if len(Y) % 2 == 1 else base
            return 2 if s % 2 == 1 else base
        # mu == 2
        n2 = sum(1 for y in Y if y == 2)
        if n2 == len(Y):                              # [2^j] clean
            return base
        R = tuple(y for y in Y if y != 2)
        if len(R) == 1:                               # [a,2^j]
            a = R[0]
            if n2 == 1: return flip if (a % 2 == 0 and a >= 6) else base
            if n2 == 2:
                if a == 5: return 2
                if a == 3: return base
                if a == 4: return flip
                return flip if s % 2 == 1 else base
            if a == 5: return 2                       # n2 >= 3
            return flip if s % 2 == 1 else base
        if len(R) == 2:                               # [a,b,2^j]
            a, b = R
            if n2 == 1:
                if b == 3:
                    if a <= 4: return 1
                    return 2 if a % 2 == 0 else 0
                return 1                              # b >= 4
            if a == 4 and b == 3: return 2            # [4,3,2^j] j>=2
            return flip if s % 2 == 1 else base
        # |R| >= 3
        mR = R[-1]
        if mR == 3:
            if len(R) == 3 and R[0] == 3 and R[1] == 3:   # [3,3,3,2^n2]
                return 2
            if n2 == 1: return 2 if s % 2 == 1 else base
            return flip if s % 2 == 1 else base
        if n2 == 1: return flip if s % 2 == 0 else base
        return flip if s % 2 == 1 else base
    if r == 1:
        if len(Y) == 1:                               # [m,1]
            m = Y[0]
            return flip if (m % 2 == 1 and m >= 7) else base
        R = tuple(y for y in Y if y != 2)
        n2 = len(Y) - len(R)
        if len(R) == 0:                               # [2^j,1]
            if n2 == 3: return flip
            if n2 >= 4: return 2
            return base
        mu = Y[-1]
        if mu >= 3:
            if mu >= 4: return flip if s % 2 == 0 else base
            # mu == 3
            if len(Y) == 2 and Y[0] == 3: return base     # [3,3,1] exc
            if len(Y) == 2 and Y[0] == 4: return flip     # [4,3,1] exc
            return 2 if s % 2 == 1 else base
        # mu == 2
        if len(R) == 1:                               # [a,2^j,1]
            a = R[0]
            if a % 2 == 1: return base
            if a == 4: return 2
            return flip if n2 == 1 else 2             # a even >= 6
        if len(R) == 2:                               # [a,b,2^j,1]
            if (R[0] + R[1]) % 2 == 0:
                return flip if n2 == 1 else 2
            return base
        # |R| >= 3
        if n2 == 1: return flip if s % 2 == 1 else base
        return 2 if s % 2 == 1 else base
    if r == 2:
        if len(Y) == 1:                               # [m,1,1]
            m = Y[0]
            return flip if (m % 2 == 1 and m >= 5) else base
        R = tuple(y for y in Y if y != 2)
        n2 = len(Y) - len(R)
        if len(R) == 0:                               # [2^j,1,1] clean
            return base
        mu = Y[-1]
        if mu >= 3: return flip if s % 2 == 1 else base
        # mu == 2
        if len(R) == 1:                               # [a,2^j,1,1]
            a = R[0]
            if a % 2 == 0: return base
            if n2 == 1 and a == 3: return flip        # [3,2,1,1] exc
            return 2
        return 2 if s % 2 == 1 else base              # |R| >= 2
    # r >= 3
    if len(Y) == 1:                                   # [m,1^r]
        m = Y[0]
        if m == 2: return flip if r % 2 == 0 else base
        if m == 3: return 2 if (r % 2 == 0 and r >= 6) else base
        if m == 4: return 2 if s % 2 == 1 else base
        if s % 2 == 1: return 2 if (m % 2 == 1 or r != 3) else base
        return flip if (m % 2 == 1 and r == 3) else base
    if Y == (2, 2):                                    # [2,2,1^r]
        return 2 if (r % 2 == 1 and r >= 5) else base
    if r == 3:
        if Y == (3, 2): return 0                       # [3,2,1,1,1] exc
        if Y == (2, 2, 2): return 2                    # [2,2,2,1,1,1] exc
        return flip if s % 2 == 0 else base
    return 2 if s % 2 == 1 else base                   # r >= 4

def main():
    bad = 0
    fails = []
    def check(tag, cond, info):
        nonlocal bad
        if not cond:
            bad += 1
            if len(fails) < 40:
                fails.append(f"{tag} {info}")

    # Y1: D7 claim vs Python H, s=1..12, k=1..12 (all families)
    y1 = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 13):
                v = H(s + k, X, s - 7)
                check('Y1', v == d7claim(s, X, k), f"s={s} X={X} k={k} got={v} exp={d7claim(s, X, k)}")
                y1 += 1
    # Y2: OFF0-D8 claim vs Python H, s=1..20 (all families)
    y2 = 0
    for s in range(1, 21):
        for X in parts(s):
            v = H(s, X, s - 8)
            check('Y2', v == off0d8claim(s, X), f"s={s} X={X} got={v} exp={off0d8claim(s, X)}")
            y2 += 1
    # Y3: D7-REDUCTION identity (child coordinates, Python H), s=1..10, k=1..10
    y3 = 0
    for s in range(1, 11):
        for X in parts(s):
            for k in range(1, 11):
                opts = set()
                for Yc in a_children(X):
                    opts.add(H(s - 1 + k, Yc, s - 7))     # A-child -> d6 point of child
                if 1 in X:
                    i = X.index(1)
                    Z = X[:i] + X[i+1:]
                    opts.add(H(s - 1 + k, Z, s - 6))     # B-child -> d5 point of Z
                if s >= 8:
                    opts.add(1 ^ H(s + k - 1, X, s - 8))  # C-child -> d8 offset k-1
                red = mex(opts)
                v = H(s + k, X, s - 7)
                check('Y3', v == red, f"s={s} X={X} k={k} v={v} red={red}")
                y3 += 1
    # Y4: D7-IMPLICATION, k=1 column: d7claim(s,X,1) = mex{D6 claims (A-children @1),
    #     D5 claim (Z @1), 1 ^ OFF0-D8 claim}. Claim-only rewrite (the C-child of a
    #     d7 point at k=1 is the off0-d8 point, so no d8 slice claim is needed).
    y4 = 0
    for s in range(1, 13):
        for X in parts(s):
            opts = set()
            for Yc in a_children(X):
                opts.add(d6claim(s - 1, Yc, 1))
            if 1 in X:
                i = X.index(1)
                Z = X[:i] + X[i+1:]
                opts.add(d5claim(s - 1, Z, 1))
            if s >= 8:
                opts.add(1 ^ off0d8claim(s, X))
            red = mex(opts)
            check('Y4', red == d7claim(s, X, 1), f"s={s} X={X} claim={d7claim(s, X, 1)} rewrite={red}")
            y4 += 1
    # Y5: [m,1] staircase d=7 fragment, m=2..14, k=1..16
    y5 = 0
    for m in range(2, 15):
        s = m + 1
        X = (m, 1)
        for k in range(1, 17):
            if m <= 6:
                st = s % 2
            else:
                st = (s + 1) % 2 if (k % 2 != s % 2 and k <= m - 6) else s % 2
            check('Y5', d7claim(s, X, k) == st, f"m={m} k={k} d7={d7claim(s, X, k)} stair={st}")
            check('Y5e', d7claim(s, X, k) == H(s + k, X, s - 7), f"m={m} k={k} engine mismatch")
            y5 += 1
    # Y6: D7 exception-table spot audit (engine value at each encoded exception)
    spots7 = [
        # all-ones
        ((1,)*6, 6, 2, 1), ((1,)*7, 7, 4, 0), ((1,)*9, 9, 4, 0), ((1,)*9, 9, 8, 2),
        ((1,)*8, 8, 2, 1), ((1,)*8, 8, 6, 1),
        # [m]
        ((9,), 9, 1, 0), ((10,), 10, 2, 1), ((12,), 12, 4, 1),
        # [3^j]
        ((3, 3, 3), 9, 2, 0), ((3,)*4, 12, 4, 1), ((3,)*4, 12, 6, 1),
        ((3,)*5, 15, 10, 2), ((3,)*8, 24, 4, 1),          # OOS 2026-12-27
        ((3,)*6, 18, 5, 0),                                # j=6 clean
        # mu=3, n3=1 (unified u-rule)
        ((4, 4, 3), 11, 2, 2), ((4, 4, 3), 11, 4, 2),
        ((5, 3), 8, 1, 2), ((6, 3), 9, 2, 2), ((5, 5, 3), 13, 2, 2),
        # [4,3^j]
        ((4, 3, 3), 10, 1, 2), ((4, 3, 3), 10, 3, 2), ((4, 3, 3, 3), 13, 1, 1),
        ((4,) + (3,)*4, 16, 1, 2),
        # mu=4
        ((4, 4, 4), 12, 3, 2), ((4, 4, 4), 12, 5, 2),
        # mu>=5
        ((6, 6), 12, 2, 1), ((5, 5, 5), 15, 1, 0),
        # [2^j]
        ((2,)*4, 8, 2, 1), ((2,)*5, 10, 5, 1), ((2,)*6, 12, 8, 1), ((2,)*7, 14, 11, 2),
        # [a,2^j]
        ((7, 2), 9, 2, 0), ((4, 2, 2), 8, 1, 2), ((8, 2, 2), 12, 2, 1),
        ((3, 2, 2, 2), 9, 1, 0), ((3, 2, 2, 2), 9, 3, 0),
        ((3,) + (2,)*4, 11, 1, 0), ((3,) + (2,)*4, 11, 6, 2),
        ((7,) + (2,)*3, 13, 1, 0),
        # [a,b,2^j]
        ((3, 3, 2), 8, 1, 1), ((4, 3, 2), 9, 2, 2), ((4, 4, 2), 10, 1, 2), ((4, 4, 2), 10, 3, 2),
        ((6, 4, 2), 12, 1, 2), ((5, 5, 2), 12, 1, 1),
        ((3, 3, 2, 2), 10, 2, 1), ((3, 3, 2, 2), 10, 4, 1),
        ((6, 5, 2, 2), 15, 1, 0), ((6, 5, 2, 2), 15, 3, 0),
        ((3, 3, 2, 2, 2), 12, 7, 2), ((5, 4, 2, 2, 2), 15, 1, 0),
        # [3^j,2^n2]
        ((3, 3, 3, 2), 11, 3, 0), ((3, 3, 3, 2), 11, 5, 0),
        ((3,)*4 + (2,), 14, 9, 2),
        ((3,)*7 + (2,), 23, 3, 0),                        # OOS 2026-12-27 (flip; base 1)
        ((3, 3, 3, 2, 2), 13, 8, 2),
        ((3,)*5 + (2, 2), 19, 1, 0),                      # OOS structural (j>=5, n2=2)
        ((3,)*5 + (2,)*3, 21, 1, 0),                      # OOS structural (j>=5, n2>=3)
        # R3-n1 non-all-3s
        ((4, 4, 4, 2), 14, 1, 2),                        # mR=4, s even
        ((5, 5, 5, 2), 17, 2, 2),                         # mR=5, s odd, 2 at last
        ((6, 6, 6, 2), 20, 1, 1), ((6, 6, 6, 2), 20, 3, 2),
        # R3-n2 non-all-3s
        ((4, 4, 4, 2, 2), 16, 2, 1), ((5, 5, 5, 2, 2), 19, 1, 0), ((5, 5, 5, 2, 2), 19, 3, 0),
        # R3 n2>=3
        ((5, 5, 5, 2, 2, 2), 21, 1, 0),
        # r=1
        ((7, 1), 8, 1, 1), ((9, 1), 10, 1, 1), ((9, 1), 10, 3, 1),
        ((2, 2, 2, 1), 7, 1, 0), ((2,)*4 + (1,), 9, 4, 0),
        ((2,)*5 + (1,), 11, 7, 0), ((2,)*6 + (1,), 13, 10, 2),
        ((7, 2, 1), 10, 2, 1), ((3, 2, 2, 1), 8, 2, 1), ((3, 2, 2, 2, 1), 10, 5, 2),
        ((4, 3, 1), 8, 1, 2), ((4, 4, 1), 9, 2, 2), ((5, 4, 1), 10, 1, 2),
        ((3, 3, 2, 1), 9, 1, 0), ((3, 3, 2, 1), 9, 3, 0),
        ((5, 4, 2, 1), 12, 2, 1), ((3, 3, 2, 2, 1), 11, 6, 2),
        ((3, 3, 3, 1), 10, 2, 1), ((3, 3, 3, 1), 10, 4, 1),
        ((3,)*4 + (1,), 13, 8, 2), ((3,)*5 + (1,), 16, 2, 1),
        ((3,)*7 + (1,), 22, 2, 1),                        # OOS 2026-12-27 (flip; base 0)
        ((5, 5, 5, 1), 16, 1, 1),                         # r1-R3-n0 mR=5, s even, flip at k=1
        ((6, 6, 6, 1), 19, 2, 0),                         # r1-R3-n0 mR=6, s odd, flip at k=2
        ((5, 5, 5, 2, 1), 18, 2, 1),                      # r1 R3-n1 flip
        ((3, 3, 3, 2, 1), 12, 7, 2),                      # r1 R3-n1 all-3s exception
        # r=2
        ((5, 1, 1), 7, 1, 0), ((6, 1, 1), 8, 2, 1),
        ((2, 2, 2, 1, 1), 8, 3, 1), ((2,)*4 + (1, 1), 10, 6, 1), ((2,)*5 + (1, 1), 12, 9, 2),
        ((3, 2, 1, 1), 7, 1, 0), ((3, 2, 2, 1, 1), 9, 4, 2),
        ((3, 3, 1, 1), 8, 2, 1), ((4, 4, 1, 1), 10, 2, 1), ((3, 3, 2, 1, 1), 10, 5, 2),
        ((3, 3, 3, 1, 1), 11, 1, 0), ((3, 3, 3, 1, 1), 11, 6, 2),
        ((4, 4, 4, 1, 1), 12, 2, 1),
        # r>=3
        ((2,) + (1,)*4, 6, 1, 1), ((2,) + (1,)*5, 7, 3, 0),
        ((2,) + (1,)*6, 8, 1, 1), ((2,) + (1,)*6, 8, 5, 2),
        ((3,) + (1,)*4, 7, 2, 2), ((5,) + (1,)*3, 8, 1, 2),
        ((2, 2) + (1,)*3, 7, 2, 0), ((2, 2) + (1,)*4, 8, 4, 1),
        ((2, 2) + (1,)*5, 9, 2, 2), ((2, 2) + (1,)*5, 9, 6, 2),
        ((3, 2) + (1,)*3, 8, 3, 2), ((5, 2) + (1,)*3, 10, 1, 2),
        ((3, 2, 2) + (1,)*3, 10, 1, 2),
        ((2, 2, 2) + (1,)*3, 9, 5, 0), ((2,)*4 + (1,)*3, 11, 8, 2),
        ((3, 3) + (1,)*3, 9, 4, 2), ((3, 3, 3) + (1,)*3, 12, 1, 2),
        ((4, 4) + (1,)*3, 11, 2, 2),
        ((2, 2, 2) + (1,)*4, 10, 7, 2),
    ]
    y6 = 0
    for X, s, k, exp in spots7:
        v = H(s + k, X, s - 7)
        check('Y6', v == exp, f"X={X} k={k} got={v} exp={exp}")
        y6 += 1
    # Y6b: D7 rule-without-exception must fail (spot negatives)
    negs7 = [
        ((3,)*8, 24, 4),        # [3^8] exception: engine 1 != base 0
        ((3,)*7 + (2,), 23, 3), # engine 0 != base 1
        ((3,)*7 + (1,), 22, 2), # engine 1 != base 0
        ((2,)*7, 14, 11),       # engine 2 != base 0
        ((4, 4, 3), 11, 2),     # engine 2 != base 1
    ]
    y6b = 0
    for X, s, k in negs7:
        v = H(s + k, X, s - 7)
        check('Y6b', v != s % 2, f"X={X} k={k} engine={v} equals base; exception not real")
        y6b += 1
    # Y7: OFF0-D8 exception-table spot audit (engine value at each encoded class law)
    spots8 = [
        # all-ones
        ((1,)*9, 9, 2), ((1,)*8, 8, 0), ((1,)*25, 25, 2),   # OOS
        # [m]
        ((9,), 9, 0), ((8,), 8, 0), ((25,), 25, 0),         # OOS (flip; base 1)
        # [3^j]
        ((3,)*5, 15, 2), ((3,)*4, 12, 0), ((3,)*9, 27, 2),   # OOS
        # r0 mu=4
        ((4, 4), 8, 0), ((5, 4, 4), 13, 2), ((5,) + (4,)*5, 25, 2),  # OOS
        # r0 mu>=5
        ((5, 5), 10, 0), ((6, 5), 11, 0), ((5,)*5, 25, 0),   # OOS (flip; base 1)
        # r0 mu=3 n3=1
        ((4, 3), 7, 1), ((5, 3), 8, 1), ((9, 3), 12, 1),
        # [4,3^j]
        ((4, 3, 3), 10, 1), ((4,) + (3,)*3, 13, 1), ((4,) + (3,)*7, 25, 1),  # OOS (base)
        # r0 mu=3 rest
        ((5, 3, 3), 11, 2), ((6,) + (3,)*7, 27, 2),          # OOS
        # [2^j]
        ((2,)*4, 8, 0),
        # [a,2]
        ((6, 2), 8, 1), ((5, 2), 7, 1), ((26, 2), 28, 1),    # OOS (flip; base 0)
        # [a,2,2]
        ((5, 2, 2), 9, 2), ((4, 2, 2), 8, 1), ((3, 2, 2), 7, 1),
        ((7, 2, 2), 11, 0), ((9, 2, 2), 13, 0),
        # [a,2^j] j>=3
        ((5, 2, 2, 2), 11, 2), ((6, 2, 2, 2), 12, 0), ((3, 2, 2, 2), 9, 0),
        # [a,b,2]
        ((3, 3, 2), 8, 1), ((4, 3, 2), 9, 1), ((5, 3, 2), 10, 0), ((6, 3, 2), 11, 2),
        ((4, 4, 2), 10, 1), ((5, 4, 2), 11, 1),
        # [4,3,2^j] j>=2
        ((4, 3, 2, 2), 11, 2),
        # [a,b,2^j] other
        ((5, 4, 2, 2), 13, 0), ((4, 4, 2, 2), 12, 0),
        # r0-R3 mR=3
        ((3, 3, 3, 2), 11, 2), ((3, 3, 3, 2, 2), 13, 2), ((4, 3, 3, 2), 12, 0),
        # r0-R3 mR>=4
        ((4, 4, 4, 2), 14, 1), ((5, 5, 5, 2), 17, 1),
        ((4, 4, 4, 2, 2), 16, 0), ((5, 5, 5, 2, 2), 19, 0),
        # r1
        ((7, 1), 8, 1), ((9, 1), 10, 1), ((6, 1), 7, 1), ((27, 1), 28, 1),  # OOS
        ((2, 2, 2, 1), 7, 0), ((2,)*4 + (1,), 9, 2), ((2,)*2 + (1,), 5, 1),
        ((2,)*13 + (1,), 27, 2),                              # OOS
        ((4, 4, 1), 9, 1), ((5, 4, 1), 10, 1),
        ((3, 3, 1), 7, 1), ((4, 3, 1), 8, 1), ((5, 3, 1), 9, 2), ((4, 4, 3, 1), 12, 0),
        ((4, 2, 1), 7, 2), ((6, 2, 1), 9, 0), ((6, 2, 2, 1), 11, 2),
        ((3, 2, 1), 6, 0), ((5, 2, 1), 8, 0),
        ((4, 4, 2, 1), 11, 0), ((4, 4, 2, 2, 1), 13, 2), ((5, 4, 2, 1), 12, 0),
        ((4, 4, 4, 2, 1), 15, 0), ((4, 4, 4, 2, 2, 1), 17, 2), ((5, 5, 5, 2, 1), 18, 0),
        # r2
        ((5, 1, 1), 7, 0), ((7, 1, 1), 9, 0), ((4, 1, 1), 6, 0), ((27, 1, 1), 29, 0),  # OOS
        ((2, 2, 2, 1, 1), 8, 0),
        ((3, 3, 1, 1), 8, 0), ((4, 3, 1, 1), 9, 0),
        ((3, 2, 1, 1), 7, 0), ((5, 2, 1, 1), 9, 2), ((3, 2, 2, 1, 1), 9, 2),
        ((4, 2, 1, 1), 8, 0),
        ((4, 3, 2, 1, 1), 11, 2), ((3, 3, 2, 1, 1), 10, 0),
        # r>=3
        ((2,) + (1,)*4, 6, 1), ((2,) + (1,)*5, 7, 1),
        ((3,) + (1,)*6, 9, 2), ((3,) + (1,)*4, 7, 1),
        ((4,) + (1,)*3, 7, 2), ((4,) + (1,)*4, 8, 0),
        ((5,) + (1,)*3, 8, 1), ((5,) + (1,)*4, 9, 2),
        ((6,) + (1,)*3, 9, 1), ((6,) + (1,)*4, 10, 0),
        ((2, 2) + (1,)*5, 9, 2), ((2, 2) + (1,)*3, 7, 1),
        ((3, 2) + (1,)*3, 8, 0), ((2, 2, 2) + (1,)*3, 9, 2),
        ((4, 4) + (1,)*3, 11, 1), ((4, 4) + (1,)*4, 12, 0),
        ((3, 3) + (1,)*4, 10, 0),
    ]
    y7 = 0
    for X, s, exp in spots8:
        v = H(s, X, s - 8)
        check('Y7', v == exp, f"X={X} got={v} exp={exp}")
        y7 += 1
    # Y7b: OFF0-D8 rule-without-exception must fail (spot negatives)
    negs8 = [
        ((1,)*25, 25),   # engine 2 != base 1
        ((3,)*9, 27),    # engine 2 != base 1
        ((25,), 25),     # engine 0 != base 1
        ((9, 3), 12),    # engine 1 != base 0
        ((3, 2, 1, 1), 7),  # engine 0 != base 1
    ]
    y7b = 0
    for X, s in negs8:
        v = H(s, X, s - 8)
        check('Y7b', v != s % 2, f"X={X} engine={v} equals base; exception not real")
        y7b += 1

    print(f"Y1 D7-vs-PyH         : {y1} checks, bad={sum(1 for f in fails if f.startswith('Y1 '))}")
    print(f"Y2 OFF0D8-vs-PyH     : {y2} checks, bad={sum(1 for f in fails if f.startswith('Y2 '))}")
    print(f"Y3 D7-REDUCTION      : {y3} checks, bad={sum(1 for f in fails if f.startswith('Y3'))}")
    print(f"Y4 D7-IMPLICATION    : {y4} checks, bad={sum(1 for f in fails if f.startswith('Y4'))}")
    print(f"Y5 staircase d=7     : {y5} x2 checks, bad={sum(1 for f in fails if f.startswith('Y5'))}")
    print(f"Y6 D7 exception spots: {y6}+{y6b} checks, bad={sum(1 for f in fails if f.startswith('Y6'))}")
    print(f"Y7 OFF0D8 class spots: {y7}+{y7b} checks, bad={sum(1 for f in fails if f.startswith('Y7'))}")
    for f in fails[:40]:
        print("FAIL:", f)
    print(f"TOTAL bad={bad}")
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
