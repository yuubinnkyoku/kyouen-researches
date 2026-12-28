#!/usr/bin/env python3
# Independent cross-check of DEF3-D8 claim: raw recursion (no empty-fiber
# shortcut), pure Python, ported claim. Compares Py H vs claim AND vs the
# JS engine census values (triple check) for s=11..24.
import sys, json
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
    def d():
        return (r % 2) if r < 4 else par(s)
    if not Y:
        return d()
    if len(Y) == 1:
        return 1 if Y[0] == 2 else d()
    if all(y == 2 for y in Y):
        j = len(Y)
        if j <= 3:
            return par(s)
        if r in (1, 2):
            return par(s)
        return d()
    if all(y == 3 for y in Y):
        if r in (2, 3):
            return d()
        return par(s)
    mu = Y[-1]
    if mu >= 5:
        return d()
    if mu == 4:
        return par(s) if r == 0 else d()
    n3 = sum(1 for y in Y if y == 3)
    if mu == 3:
        R = [y for y in Y if y != 3]
        if n3 == 1:
            if r == 0: return 1
            if r == 1: return par(s)
            return d()
        if r == 0:
            return 1 if R == [4] else par(s)
        if r == 1:
            return par(s)
        return d()
    # mu2
    R = [y for y in Y if y != 2]
    j = len(Y) - len(R)
    mn = R[-1]
    if r == 0:
        if j == 1:
            return par(s) if mn == 3 else 1
        return 0
    if r == 1:
        if j == 1: return 0
        return 0 if R == [3] else par(s)
    if r == 2:
        return par(s)
    return d()

def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    n = badc = bade = 0
    ex = []
    with open('/tmp/cens_d3d8_11_24.jsonl') as f:
        for line in f:
            o = json.loads(line)
            if not (lo <= o['s'] <= hi):
                continue
            X = tuple(sorted(map(int, o['X'].split(',')), reverse=True))
            pv = H(o['s'] - 3, X, o['s'] - 11)
            cv = claim(o['s'], X)
            n += 1
            if pv != cv:
                badc += 1
                if len(ex) < 10: ex.append(f"{o['s']}:{o['X']} py={pv} claim={cv}")
            if pv != o['v']:
                bade += 1
                if len(ex) < 10: ex.append(f"{o['s']}:{o['X']} py={pv} engine={o['v']}")
    print(f"PY_XCHECK s={lo}..{hi} n={n} badClaim={badc} badEngine={bade}")
    for e in ex: print(e)

main()
