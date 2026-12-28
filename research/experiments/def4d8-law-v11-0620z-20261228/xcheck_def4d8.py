#!/usr/bin/env python3
# Independent cross-check of the DEF4-D8 claim (self-contained):
# raw recursion (no empty-fiber shortcut), pure Python, independently
# ported claim, partitions enumerated in Python. s=12..24.
# Also compares Py H against the JS engine census dump (census_12_24.jsonl)
# when present: badEngine must be 0.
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

def parp(s):
    return 2 * (s % 2)

def claim(s, X):
    X = sorted(X, reverse=True)
    r = sum(1 for x in X if x == 1)
    Y = [x for x in X if x != 1]
    if not Y:
        return parp(s)
    if len(Y) == 1:
        m = Y[0]
        if r in (0, 2): return 0
        if r in (1, 3): return 1
        if m == 2: return 1
        return parp(s)
    if all(y == 2 for y in Y):
        return 1 if r == 3 else parp(s)
    if all(y == 3 for y in Y):
        if r == 2: return 0
        if r == 3: return 1
        return parp(s)
    mu = Y[-1]
    R = [y for y in Y if y != 2]
    j = len(Y) - len(R)
    if mu >= 5:
        if r in (0, 2): return 0
        if r in (1, 3): return 1
        return parp(s)
    if mu == 4:
        if r in (1, 3): return 1
        if r == 2: return 0
        return parp(s)
    n3 = sum(1 for y in Y if y == 3)
    if mu == 3:
        Rn3 = [y for y in Y if y != 3]
        if n3 == 1:
            if r == 0: return 1
            if r == 2: return 0
            if r == 3: return 1
            return parp(s)
        if r == 0:
            return 1 if (len(Rn3) == 1 and Rn3[0] == 4) else parp(s)
        if r == 2: return 0
        if r == 3: return 1
        return parp(s)
    # mu2
    sig = sum(R) % 2
    mn = R[-1]
    if r == 0:
        if j == 1:
            return parp(s) if mn == 3 else 1
        return 2 if sum(R) == 2 * len(R) + 3 else 0
    if r == 1:
        return 0 if j == 1 else parp(s)
    if r == 3:
        return 1
    return parp(s)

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
    js = {}
    try:
        with open('census_12_24.jsonl') as f:
            for ln in f:
                ln = ln.strip()
                if not ln: continue
                o = eval(ln)  # JSON with plain keys
                js[(o['s'], o['X'])] = o['v']
    except FileNotFoundError:
        pass
    n = badClaim = badEngine = 0
    ex = []
    for s in range(12, 25):
        for X in partitions(s):
            pv = H(s - 4, X, s - 12)
            cv = claim(s, list(X))
            n += 1
            if pv != cv:
                badClaim += 1
                if len(ex) < 10: ex.append(f"{s}:{','.join(map(str, X))} py={pv} claim={cv}")
            xk = (s, ','.join(map(str, X)))
            if xk in js and js[xk] != pv:
                badEngine += 1
        print(f"s={s} cum={n} badClaim={badClaim} badEngine={badEngine}", file=sys.stderr)
    print(f"PY_XCHECK s=12..24 n={n} badClaim={badClaim} badEngineVsJS={badEngine}")
    for e in ex: print(e)

main()
