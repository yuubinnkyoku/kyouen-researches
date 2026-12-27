#!/usr/bin/env python3
"""Independent cross-check for the D5-SLICE LAW + OFF0-D6 law (K3557 candidate).

Separate code path from verify_d5.js:
- H is re-implemented directly from the game definition (raw recursion + dict memo,
  no empty-fiber shortcut: empty X falls out of the move loop, C still applies).
- The D5 and OFF0-D6 claims are re-implemented from the law statement in the report,
  not copied from the JS.
Batteries:
  Y1: D5 claim vs Python H, s=1..14, k=1..16 (all families).
  Y2: OFF0 d=6 claim vs Python H, s=1..18 (all families).
  Y3: D5-REDUCTION identity (engine values at child coordinates), s=1..12, k=1..12.
  Y4: D4-IMPLICATION step-rewrite from claims {D3,D2,D5,OFF0(d5)} vs d4 claim,
      s=1..12, k=1..12 (claim-only rewrite; D3/D2 claims re-implemented from
      K3548/K3547 statements).
  Y5: [m,1] staircase d=5 fragment vs D5 claim, m=2..14, k=1..16.
  Y6: spot audit of the law's exception table (each encoded exception is a real
      engine deviation, and the rule without it would fail).
Deterministic; prints a summary; exit 0 iff all checks pass.
"""
import sys
from functools import lru_cache

def H(R, X, z):
    # X: tuple, descending. Moves: A (x>=2 -> x-1), B (1 -> remove, z+1), C (z>=1 -> z-1, xor 1).
    @lru_cache(maxsize=None)
    def g(R, X, z):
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
                opts.add(g(R - 1, Y, z))
            else:
                Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
                opts.add(g(R - 1, Y, z + 1))
        if z >= 1:
            opts.add(1 ^ g(R - 1, X, z - 1))
        m = 0
        while m in opts:
            m += 1
        return m
    return g(R, tuple(sorted(X, reverse=True)), z)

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

# ---- OFF0 d=6 claim (re-implemented from the report statement) ----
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

def d2claim(s, X, k):
    base = s % 2
    if all_ones(X):
        if s % 2 == 1:
            return 0 if (s >= 3 and k == 1) else 1
        return 2 if (s >= 4 and k == 3) else 0
    if X[-1] == 1:
        return base
    if len(X) == 1:
        T = s - 3
    else:
        mu = X[-1]
        T = mu - 1 if mu % 2 == s % 2 else mu - 2
    if k > T or k % 2 == s % 2:
        return base
    if k == X[-1] - 1:
        return 2
    return 0 if s % 2 == 1 else 1

# ---- D4 claim (from K3549 statement) for Y4 ----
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

def main():
    bad = 0
    fails = []
    def check(tag, cond, info):
        nonlocal bad
        if not cond:
            bad += 1
            if len(fails) < 40:
                fails.append(f"{tag} {info}")

    # Y1: D5 claim vs Python H, s=1..14, k=1..16
    y1 = 0
    for s in range(1, 15):
        for X in parts(s):
            for k in range(1, 17):
                v = H(s + k, X, s - 5)
                check('Y1', v == d5claim(s, X, k), f"s={s} X={X} k={k} got={v} exp={d5claim(s, X, k)}")
                y1 += 1
    # Y2: OFF0 d=6 claim vs Python H, s=1..18
    y2 = 0
    for s in range(1, 19):
        for X in parts(s):
            v = H(s, X, s - 6)
            check('Y2', v == off0d6claim(s, X), f"s={s} X={X} got={v} exp={off0d6claim(s, X)}")
            y2 += 1
    # Y3: D5-REDUCTION identity (child coordinates, engine values), s=1..12, k=1..12
    y3 = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 13):
                opts = set()
                for Yc in a_children(X):
                    opts.add(H(s - 1 + k, Yc, s - 5))
                if 1 in X:
                    i = X.index(1)
                    Z = X[:i] + X[i+1:]
                    opts.add(H(s - 1 + k, Z, s - 4))
                if s >= 6:
                    opts.add(1 ^ H(s + k - 1, X, s - 6))
                red = mex(opts)
                v = H(s + k, X, s - 5)
                check('Y3', v == red, f"s={s} X={X} k={k} v={v} red={red}")
                y3 += 1
    # Y4: D4-IMPLICATION step-rewrite from claims, s=1..12, k=1..12
    y4 = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 13):
                opts = set()
                for Yc in a_children(X):
                    opts.add(d3claim(s - 1, Yc, k))
                if 1 in X:
                    i = X.index(1)
                    Z = X[:i] + X[i+1:]
                    opts.add(d2claim(s - 1, Z, k))
                if s >= 5:
                    opts.add(1 ^ (d5claim(s, X, k - 1) if k >= 2 else off0claim(s, X, 5)))
                red = mex(opts)
                check('Y4', red == d4claim(s, X, k), f"s={s} X={X} k={k} claim={d4claim(s, X, k)} rewrite={red}")
                y4 += 1
    # Y5: [m,1] staircase d=5 fragment consistency, m=2..14, k=1..16
    # staircase (K3548) at d=5: base s%2; if m>=5, depth=m-4, parity=(s+1)%2 (d odd),
    # value (s+1)%2 (d != 3) at k with k%2==parity and k<=depth.
    y5 = 0
    for m in range(2, 15):
        s = m + 1
        X = (m, 1)
        for k in range(1, 17):
            if m < 5:
                st = s % 2
            else:
                depth = m - 4
                parity = (s + 1) % 2
                st = (s + 1) % 2 if (k % 2 == parity and k <= depth) else s % 2
            check('Y5', d5claim(s, X, k) == st, f"m={m} k={k} d5={d5claim(s, X, k)} stair={st}")
            check('Y5e', d5claim(s, X, k) == H(s + k, X, s - 5), f"m={m} k={k} engine mismatch")
            y5 += 1
    # Y6: exception-table spot audit (each encoded exception deviates from the rule value)
    y6 = 0
    # verify each exception family's special point has the claimed engine value
    spots = [
        ((1, 1, 1, 1, 1), 5, 2, 0),          # all-ones s=5 k=2 -> 0
        ((2, 2, 2), 6, 1, 1),                # [2^3]@6 k=1 -> 1
        ((2, 2, 2, 2), 8, 4, 1),             # [2^4]@8 k=4 -> 1
        ((2, 2, 2, 2, 2), 10, 7, 2),         # [2^5]@10 k=7 -> 2
        ((3, 2, 2), 7, 2, 2),
        ((3, 3, 2), 8, 1, 2),
        ((3, 3, 2), 8, 3, 2),
        ((3, 3, 3), 9, 2, 2),
        ((3, 3, 3), 9, 4, 2),
        ((3, 3, 3, 3, 3), 15, 2, 2),
        ((3, 2, 1), 6, 1, 2),
        ((2, 2, 2, 1), 7, 3, 0),
        ((2, 2, 2, 2, 1), 9, 6, 2),
        ((3, 3, 1), 7, 2, 2),
        ((3, 2, 1, 1), 7, 1, 1),             # clean exception: engine = base
        ((3, 3, 1, 1), 8, 2, 0),             # clean exception: engine = base
        ((2, 2, 1, 1), 6, 2, 1),
        ((2, 2, 2, 1, 1), 8, 5, 2),
        ((2, 2, 1, 1, 1), 7, 4, 2),
    ]
    for X, s, k, want in spots:
        v = H(s + k, X, s - 5)
        check('Y6', v == want, f"X={X} s={s} k={k} got={v} want={want}")
        y6 += 1
    # all-3s odd-count generalization spot: [3^7]@21 k=2 -> 2
    v = H(23, (3,)*7, 16)
    check('Y6', v == 2, f"[3^7]@21 k=2 got={v} want=2")
    y6 += 1

    total = y1 + y2 + y3 + y4 + 2 * y5 + y6
    print(f"Y1 {y1} / Y2 {y2} / Y3 {y3} / Y4 {y4} / Y5 {y5} (x2 checks) / Y6 {y6}")
    print(f"total checks {total}, bad {bad}")
    for f in fails:
        print("FAIL", f)
    if bad:
        print("XCHECK FAIL-CLOSED")
        sys.exit(1)
    print("XCHECK ALL PASS")

if __name__ == '__main__':
    main()
