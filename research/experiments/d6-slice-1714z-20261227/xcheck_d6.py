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


# ---- D6 claim (re-implemented from the report statement, this work) ----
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

# ---- OFF0-D7 claim (re-implemented from the report statement, this work) ----
def off0d7claim(s, X):
    base = s % 2
    if all_ones(X):
        return base if s <= 3 else 0
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if r == 0:
        if len(Y) == 1:
            return 1 if (s % 2 == 0 and s >= 8) else base
        mu = Y[-1]
        if mu >= 3:
            if s % 2 == 0:
                return 1 if mu >= 4 else 0
            if mu == 3:
                if all(x == 3 for x in Y) and len(Y) % 2 == 1:
                    return 0
                return 2
            return 1
        n2 = sum(1 for x in Y if x == 2)
        if n2 == len(Y):
            return 1 if s >= 8 else base
        R = tuple(x for x in Y if x != 2)
        if s % 2 == 0:
            if n2 == 1:
                return 0
            sumR = sum(R)
            return 1 if (sumR >= 8 or (len(R) == 1 and R[0] == 6)) else 0
        if n2 == 1:
            if s <= 5: return base
            return 2 if R[-1] == 3 else 0
        if n2 == 2 and len(R) == 1 and R[0] == 3:
            return 0
        return base
    if r == 1:
        if len(Y) == 1:
            m = Y[0]
            return 0 if (m % 2 == 0 and m >= 6) else base
        if Y[-1] == 2:
            if X == (4, 2, 1) and s == 7: return 2
            if X == (3, 2, 1) and s == 6: return 0
            return 1 if s % 2 == 0 else base
        if s % 2 == 0: return 0
        if X == (3, 3, 1) and s == 7: return 0
        return 2 if Y[-1] == 3 else 0
    if r == 2:
        if len(Y) == 1:
            m = Y[0]
            return 1 if (m % 2 == 0 and m >= 4) else base
        return 1 if s % 2 == 0 else base
    if len(Y) == 1:
        m = Y[0]
        if r % 2 == 1:
            if m == 2: return 2 if r >= 5 else base
            if m == 3: return 1
            if m % 2 == 0 and m >= 4: return 2
            return base
        return 2 if (m % 2 == 1 and m >= 5) else base
    if len(Y) == 2 and Y[0] == 2 and Y[1] == 2:
        return 1 if r % 2 == 0 else base
    return 2 if s % 2 == 1 else base

def main():
    bad = 0
    fails = []
    def check(tag, cond, info):
        nonlocal bad
        if not cond:
            bad += 1
            if len(fails) < 40:
                fails.append(f"{tag} {info}")

    # Y1: D6 claim vs Python H, s=1..12, k=1..12
    y1 = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 13):
                v = H(s + k, X, s - 6)
                check('Y1', v == d6claim(s, X, k), f"s={s} X={X} k={k} got={v} exp={d6claim(s, X, k)}")
                y1 += 1
    # Y2: OFF0-D7 claim vs Python H, s=1..18
    y2 = 0
    for s in range(1, 19):
        for X in parts(s):
            v = H(s, X, s - 7)
            check('Y2', v == off0d7claim(s, X), f"s={s} X={X} got={v} exp={off0d7claim(s, X)}")
            y2 += 1
    # Y3: D6-REDUCTION identity (child coordinates, Python H), s=1..10, k=1..10
    y3 = 0
    for s in range(1, 11):
        for X in parts(s):
            for k in range(1, 11):
                opts = set()
                for Yc in a_children(X):
                    opts.add(H(s - 1 + k, Yc, s - 6))
                if 1 in X:
                    i = X.index(1)
                    Z = X[:i] + X[i+1:]
                    opts.add(H(s - 1 + k, Z, s - 5))
                if s >= 7:
                    opts.add(1 ^ H(s + k - 1, X, s - 7))
                red = mex(opts)
                v = H(s + k, X, s - 6)
                check('Y3', v == red, f"s={s} X={X} k={k} v={v} red={red}")
                y3 += 1
    # Y4: D5-IMPLICATION step-rewrite from claims, s=1..10, k=1..10
    # d5claim(s,X,k) = mex{ d4claim(A-child @k), d3claim(Z @k), 1^d6claim(k-1)|off0d6 }
    y4 = 0
    for s in range(1, 11):
        for X in parts(s):
            for k in range(1, 11):
                opts = set()
                for Yc in a_children(X):
                    opts.add(d4claim(s - 1, Yc, k))
                if 1 in X:
                    i = X.index(1)
                    Z = X[:i] + X[i+1:]
                    opts.add(d3claim(s - 1, Z, k))
                if s >= 6:
                    opts.add(1 ^ (d6claim(s, X, k - 1) if k >= 2 else off0d6claim(s, X)))
                red = mex(opts)
                check('Y4', red == d5claim(s, X, k), f"s={s} X={X} k={k} claim={d5claim(s, X, k)} rewrite={red}")
                y4 += 1
    # Y5: [m,1] staircase d=6 fragment, m=2..14, k=1..16
    # staircase (K3548) at d=6: base s%2; m>=6: flip at k ~ sigma (mod 2), k <= m-5.
    y5 = 0
    for m in range(2, 15):
        s = m + 1
        X = (m, 1)
        for k in range(1, 17):
            if m <= 5:
                st = s % 2
            else:
                st = flipv = (s + 1) % 2 if (k % 2 == s % 2 and k <= m - 5) else s % 2
            check('Y5', d6claim(s, X, k) == st, f"m={m} k={k} d6={d6claim(s, X, k)} stair={st}")
            check('Y5e', d6claim(s, X, k) == H(s + k, X, s - 6), f"m={m} k={k} engine mismatch")
            y5 += 1
    # Y6: exception-table spot audit (engine value at each encoded exception)
    spots = [
        # all-ones
        ((1, 1, 1, 1, 1), 5, 1, 0), ((1, 1, 1, 1, 1, 1), 6, 3, 1),
        ((1,)*7, 7, 1, 0), ((1,)*7, 7, 5, 0), ((1,)*8, 8, 3, 1), ((1,)*8, 8, 7, 2),
        # [2^j]
        ((2, 2, 2, 2), 8, 3, 1), ((2,)*5, 10, 6, 1), ((2,)*6, 12, 9, 2),
        # [3^j] r0
        ((3, 3, 3), 9, 1, 0), ((3, 3, 3), 9, 3, 0),
        ((3,)*4, 12, 5, 2), ((3,)*4, 12, 7, 2),
        ((3,)*5, 15, 1, 0),
        ((3,)*7, 21, 1, 0),          # OOS 2026-12-27
        ((3,)*8, 24, 5, 2),          # OOS 2026-12-27
        # [a,2^j] / [a,b,2^j]
        ((3, 2, 2), 7, 1, 0),
        ((3, 3, 2, 2), 10, 3, 2), ((3, 3, 2, 2), 10, 5, 2),
        ((3, 3, 3, 2), 11, 4, 2), ((3, 3, 3, 2), 11, 6, 2),
        ((3, 3, 3, 3, 2), 14, 1, 0),  # [3^4,2] j even: clean, engine=base=0
        # [3^j,2] odd j>=7 (OOS)
        ((3,)*7 + (2,), 23, 4, 2),   # OOS 2026-12-27
        # r1
        ((2, 2, 2, 1), 7, 2, 0), ((2, 2, 2, 2, 1), 9, 5, 0), ((2,)*5 + (1,), 11, 8, 2),
        ((3, 3, 2, 1), 9, 2, 2), ((3, 3, 2, 1), 9, 4, 2),
        ((3, 3, 1), 7, 1, 0),
        ((3, 3, 3, 1), 10, 3, 2), ((3, 3, 3, 1), 10, 5, 2),
        ((3,)*5 + (1,), 16, 3, 2),
        ((3,)*7 + (1,), 22, 3, 2),    # OOS 2026-12-27
        # r2
        ((2, 2, 1, 1), 6, 1, 1), ((3, 2, 1, 1), 7, 2, 2), ((3, 3, 1, 1), 8, 1, 2), ((3, 3, 1, 1), 8, 3, 2),
        ((2, 2, 2, 1, 1), 8, 1, 2), ((2, 2, 2, 1, 1), 8, 4, 1),
        ((2, 2, 2, 2, 1, 1), 10, 1, 2), ((2, 2, 2, 2, 1, 1), 10, 7, 2),
        ((2, 2, 2, 1, 1, 1), 9, 6, 2),
        # r>=3
        ((2,) + (1,)*4, 6, 2, 1),    # [2,1^4] r even k2->flip (s=6 base 0, flip 1)
        ((2,) + (1,)*5, 7, 4, 2),    # [2,1^5] r odd k4->2
        ((3,) + (1,)*3, 6, 1, 2),    # [3,1^3] k1->2
        ((2, 2) + (1,)*3, 7, 3, 0),  # [2,2,1^3] k3->flip (s=7 base 1, flip 0)
        ((2, 2) + (1,)*4, 8, 1, 2), ((2, 2) + (1,)*4, 8, 5, 2),
    ]
    y6 = 0
    for X, s, k, exp in spots:
        v = H(s + k, X, s - 6)
        check('Y6', v == exp, f"X={X} k={k} got={v} exp={exp}")
        y6 += 1
    # Y6b: rule-without-exception must fail (spot negatives)
    negs = [
        ((3,)*7, 21, 1),    # if [3^7] exception removed, claim would give base 1, engine 0
        ((3,)*8, 24, 5),
        ((3,)*7 + (1,), 22, 3),
        ((3,)*7 + (2,), 23, 4),
    ]
    y6b = 0
    for X, s, k in negs:
        v = H(s + k, X, s - 6)
        check('Y6b', v != s % 2, f"X={X} k={k} engine={v} equals base; exception not real")
        y6b += 1

    print(f"Y1 D6-vs-PyH        : {y1} checks, bad={sum(1 for f in fails if f.startswith('Y1'))}")
    print(f"Y2 OFF0D7-vs-PyH    : {y2} checks")
    print(f"Y3 D6-REDUCTION     : {y3} checks")
    print(f"Y4 D5-IMPLICATION   : {y4} checks")
    print(f"Y5 staircase d=6    : {y5} x2 checks")
    print(f"Y6 exception spots  : {y6}+{y6b} checks")
    for f in fails[:40]:
        print("FAIL:", f)
    print(f"TOTAL bad={bad}")
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
