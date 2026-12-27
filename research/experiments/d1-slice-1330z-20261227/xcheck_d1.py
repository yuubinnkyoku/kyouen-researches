#!/usr/bin/env python3
# Independent Python cross-check of the D1-SLICE law (raw recursion, own memo).
# Y1: D1 law s=1..11 k=1..14 | Y2: column-(e) exact law s=1..11 k=2..14
# Y3: reduction col=mex{p,1^d1} | Y4: B5 defect counts 41/30
import sys
sys.setrecursionlimit(100000)
memo = {}
def H(R, X, z):
    if R == 0 or len(X) == 0: return 0
    key = (R, X, z)
    if key in memo: return memo[key]
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
            opts.add(H(R-1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R-1, Y, z+1))
    if z >= 1:
        opts.add(1 ^ H(R-1, X, z-1))
    g = 0
    while g in opts: g += 1
    memo[key] = g
    return g
def mex(s):
    g = 0
    while g in s: g += 1
    return g
def parts(n, mx=None):
    if n == 0: yield ()
    else:
        mx = mx or n
        for x in range(min(n, mx), 0, -1):
            for p in parts(n - x, x):
                yield (x,) + p
def d1claim(s, X, k):
    mu = min(X)
    all_ones = all(x == 1 for x in X)
    if s % 2 == 1:
        if all_ones: return 2 if (s >= 3 and k == 2) else 1
        if mu == 1: return 1
        return 0 if (k % 2 == 1 and k <= mu - 1) else 1
    else:
        if mu <= 2: return 0
        return 1 if (k % 2 == 0 and k <= mu - 1) else 0
bad = 0; total = 0; fails = []
def chk(tag, cond, info):
    global bad, total
    total += 1
    if not cond:
        bad += 1
        if len(fails) < 20: fails.append(tag + ' ' + info)
counts = {'y1':0,'y2':0,'y3':0}
defO = 0; defE = 0
for s in range(1, 12):
    for X in parts(s):
        for k in range(1, 15):
            v = H(s + k, X, s - 1)
            chk('Y1', v == d1claim(s, X, k), 's=%d X=%s k=%d got=%d exp=%d' % (s, X, k, v, d1claim(s, X, k)))
            counts['y1'] += 1
            if k >= 2:
                col = H(s + k, X, s)
                mu = min(X)
                sodd = s % 2 == 1
                isdef = (mu >= 2 and k % 2 == 0 and k <= mu) if sodd else (mu >= 3 and k % 2 == 1 and k <= mu)
                exp = (2 if isdef else 1) if sodd else (2 if isdef else 0)
                chk('Y2', col == exp, 's=%d X=%s k=%d col=%d exp=%d' % (s, X, k, col, exp))
                counts['y2'] += 1
                p = (s + 1) % 2
                d1 = H(s + k - 1, X, s - 1)
                chk('Y3', col == mex({p, 1 ^ d1}), 's=%d X=%s k=%d col=%d red=%d' % (s, X, k, col, mex({p, 1 ^ d1})))
                counts['y3'] += 1
                if s <= 12 and k <= 8 and isdef:
                    if sodd: defO += 1
                    else: defE += 1
# Y4: engine-side defect count over s=1..12, k=2..8 (independent B5 reproduction)
eo = 0; ee = 0
for s in range(1, 13):
    for X in parts(s):
        for k in range(2, 9):
            if H(s + k, X, s) == 2:
                if s % 2 == 1: eo += 1
                else: ee += 1
chk('Y4', eo == 41 and ee == 30, 'engine defects odd=%d even=%d' % (eo, ee))
print('Y4 engine-side: odd=%d even=%d (expect 41/30)' % (eo, ee))
print('bad=%d total=%d counts=%s defO=%d defE=%d' % (bad, total, counts, defO, defE))
for f in fails: print('FAIL', f)
sys.exit(0 if bad == 0 else 1)
