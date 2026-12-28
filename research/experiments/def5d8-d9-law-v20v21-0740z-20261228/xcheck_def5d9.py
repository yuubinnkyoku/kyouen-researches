#!/usr/bin/env python3
# Independent cross-check of the DEF5-D9 claim (self-contained):
# raw recursion (no empty-fiber shortcut), pure Python, independently
# ported claim, partitions enumerated in Python. s=14..24.
# Also compares Py H against the JS engine census dump (census_d5d9_14_24.jsonl)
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
        if r in (1, 3): return 0
        return 1
    if all(y == 2 for y in Y):
        j = len(Y)
        if j == 2: return 0
        if r in (1, 2, 3): return 0
        return 1
    if all(y == 3 for y in Y):
        if r == 3: return 0
        return 1
    mu = Y[-1]
    R = [y for y in Y if y != 2]
    j = len(Y) - len(R)
    mn = R[-1]
    if mu >= 4:
        if r == 0:
            if mn == 4:
                return 0 if all(y == 4 for y in R) else par(s)
            return 1
        if r == 1: return par(s) if mn == 4 else 0
        if r == 2: return 1
        if r == 3: return 0
        return 1
    if mu == 3:
        if r == 0:
            n3 = sum(1 for y in R if y == 3)
            Q = [y for y in R if y != 3]
            if n3 == 1: return par(s) if Q[-1] == 4 else 0
            if len(Q) == 2 and Q[0] == 4 and Q[1] == 4: return par(s)
            if len(Q) == 1 and Q[0] == 5: return par(s)
            return 1
        if r == 3: return 0
        return 1
    # mu2
    if r == 0:
        if j == 1:
            if mn == 3: return 1
            if mn == 4: return par(s)
            return 0
        return 1
    if r == 1:
        if j == 1: return 1
        if len(R) == 1 and R[0] == 4: return 1
        if len(R) == 2 and R[0] == 3 and R[1] == 3: return 1
        return par(s)
    if r == 2: return par(s)
    if r == 3: return par(s)
    return 1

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
        with open('census_d5d9_14_24.jsonl') as f:
            for ln in f:
                ln = ln.strip()
                if not ln: continue
                o = eval(ln)
                js[(o['s'], o['X'])] = o['v']
    except FileNotFoundError:
        pass
    n = badClaim = badEngine = 0
    ex = []
    for s in range(14, 25):
        for X in partitions(s):
            pv = H(s - 5, X, s - 14)
            cv = claim(s, list(X))
            n += 1
            if pv != cv:
                badClaim += 1
                if len(ex) < 10: ex.append(f"{s}:{','.join(map(str, X))} py={pv} claim={cv}")
            xk = (s, ','.join(map(str, X)))
            if xk in js and js[xk] != pv:
                badEngine += 1
        print(f"s={s} cum={n} badClaim={badClaim} badEngine={badEngine}", file=sys.stderr)
    print(f"PY_XCHECK s=14..24 n={n} badClaim={badClaim} badEngineVsJS={badEngine}")
    for e in ex: print(e)

main()
