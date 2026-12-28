#!/usr/bin/env python3
# Independent cross-check of the DEF3-D9 claim (self-contained):
# raw recursion (no empty-fiber shortcut), pure Python, independently
# ported claim, partitions enumerated in Python. s=12..24.
# (In-session run also matched the JS engine census dump byte-for-value:
#  badEngine=0; this kit run checks Py H vs claim only.)
import sys
sys.setrecursionlimit(1000000)

memo = {}
def H(R, X, z):
    if R == 0:
        return 0
    key = (R, X, z)
    v = memo.get(key)
    if v is not None:
        return v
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
            Y = X[:i] + X[i+1:]
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    v = 0
    while v in opts:
        v += 1
    memo[key] = v
    return v

def par(s):
    return 2 * (1 - (s % 2))

def claim(s, X):
    X = sorted(X, reverse=True)
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y:
        return 1
    if len(Y) == 1:
        m = Y[0]
        if m == 2: return 1
        if m == 3: return 0
        if m <= 8: return 1
        return 0 if r in (1, 3) else 1
    if all(y == 2 for y in Y):
        j = len(Y)
        if j == 2: return 0
        if j >= 5 and r in (1, 2, 3): return 0
        return 1
    if all(y == 3 for y in Y):
        return 0 if r == 3 else 1
    if r >= 5:
        return 1
    mu = Y[-1]
    if mu >= 5:
        return 0 if r in (1, 3) else 1
    if mu == 4:
        if r in (0, 1):
            R = [y for y in Y if y > 4]
            return 0 if not R else par(s)
        return 0 if r == 3 else 1
    n3 = sum(1 for y in Y if y == 3)
    if mu == 3:
        R = [y for y in Y if y != 3]
        if n3 == 1:
            if r == 0:
                return 2 if (4 in R and s % 2 == 0) else 0
            return 0 if r == 3 else 1
        if r == 0:
            rk = ','.join(map(str, R))
            return par(s) if rk in ('5', '4,4') else 1
        return 0 if r == 3 else 1
    R = [y for y in Y if y != 2]
    j = len(Y) - len(R)
    sig = sum(R) % 2
    mn = R[-1]
    rk = ','.join(map(str, R))
    if r in (2, 3):
        return par(s)
    if r >= 4:
        return 1
    if r == 0:
        if j == 1:
            if mn == 3: return 1
            if sig == 0: return 2 if mn == 4 else 0
            return 0
        return 1
    if sig == 0:
        if j == 1: return 1
        return 1 if rk in ('3,3', '4') else 0
    return 1 if j == 1 else 2

def partitions(n):
    def rec(rem, mx, cur):
        if rem == 0:
            yield tuple(cur)
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            yield from rec(rem - x, x, cur)
            cur.pop()
    yield from rec(n, n, [])

def main():
    n = bad = 0
    ex = []
    for s in range(12, 25):
        for X in partitions(s):
            pv = H(s - 3, X, s - 12)
            cv = claim(s, list(X))
            n += 1
            if pv != cv:
                bad += 1
                if len(ex) < 10: ex.append(f"{s}:{','.join(map(str, X))} py={pv} claim={cv}")
        print(f"s={s} cum={n} bad={bad}", file=sys.stderr)
    print(f"PY_XCHECK s=12..24 n={n} badClaim={bad}")
    for e in ex: print(e)

main()
