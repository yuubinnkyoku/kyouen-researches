#!/usr/bin/env python3
# Independent Python cross-check of the D2-SLICE law + OFFSET-0 + step-rewrites.
# Raw recursion, own memo, independent claim re-implementations (from the item text,
# not from verify_d2.js). Y1: D2 law | Y2: OFF0 | Y3: D1<-D2+OFF0 rewrite
# Y4: D2<-D1+OFF0+engine-d3 rewrite | Y5: has-1 agreement | Y6: r(X)=1
import sys
sys.setrecursionlimit(100000)
memo = {}
def H(R, X, z):
    if R == 0 or len(X) == 0: return 0
    key = (R, X, z)
    if key in memo: return memo[key]
    opts = set(); seen = set()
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
# independent D2 claim (re-derived from the law statement)
def d2claim(s, X, k):
    ones = all(x == 1 for x in X)
    if ones:
        if s % 2 == 1:
            return 0 if (s >= 3 and k == 1) else 1
        return 2 if (s >= 4 and k == 3) else 0
    mu = min(X)
    if mu == 1:
        return 1 if s % 2 == 1 else 0
    if len(X) == 1:
        T = s - 3
    else:
        # largest k <= mu-1 with k mod 2 != s mod 2
        T = mu - 1
        if (T - s) % 2 == 0: T -= 1
    if k > T or (k - s) % 2 == 0:
        return 1 if s % 2 == 1 else 0
    if k == mu - 1: return 2
    return 0 if s % 2 == 1 else 1
# independent OFF0 claim
def off0claim(s, X, d):
    if d == 1: return 1
    ones = all(x == 1 for x in X)
    if ones:
        if s == 1: return 1
        if d == 2: return 2 if s % 2 == 1 else 0
        return 0
    mu = min(X)
    if mu >= 2:
        if d == 2: return 0
        return 0 if s == 2 else 1
    return 2 if s % 2 == 1 else 0
# independent D1 claim (K3546 statement)
def d1claim(s, X, k):
    ones = all(x == 1 for x in X)
    mu = min(X)
    if s % 2 == 1:
        if ones: return 2 if (s >= 3 and k == 2) else 1
        if mu == 1: return 1
        return 0 if (k % 2 == 1 and k <= mu - 1) else 1
    else:
        if mu <= 2: return 0
        return 1 if (k % 2 == 0 and k <= mu - 1) else 0
def col_head(sc): return 1 if sc % 2 == 1 else 2
def far_field(sc): return 1 if sc % 2 == 1 else 0
def col_claim(sc, Z, k):
    if len(Z) == 0: return 0
    if k == 1: return col_head(sc)
    return mex({(sc + 1) % 2, 1 ^ d1claim(sc, Z, k - 1)})
def a_children(X):
    out = []; seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            out.append(tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True)))
    return out
bad = 0; total = 0; fails = []
def chk(tag, cond, info):
    global bad, total
    total += 1
    if not cond:
        bad += 1
        if len(fails) < 20: fails.append(tag + ' ' + info)
c = {'y1':0,'y2':0,'y3':0,'y4':0,'y5':0,'y6':0}
# Y1: D2 law s=1..12 k=1..14
for s in range(1, 13):
    for X in parts(s):
        for k in range(1, 15):
            v = H(s + k, X, s - 2)
            chk('Y1', v == d2claim(s, X, k), 's=%d X=%s k=%d got=%d exp=%d' % (s, X, k, v, d2claim(s, X, k)))
            c['y1'] += 1
# Y2: OFF0 d=1,2,3 s=1..12
for s in range(1, 13):
    for X in parts(s):
        for d in (1, 2, 3):
            v = H(s, X, s - d)
            chk('Y2', v == off0claim(s, X, d), 'd=%d s=%d X=%s got=%d exp=%d' % (d, s, X, v, off0claim(s, X, d)))
            c['y2'] += 1
# Y3: D1 claim rewrite from D2+OFF0+proved regions+child D1 claims, s=1..11 k=1..12
for s in range(1, 12):
    for X in parts(s):
        for k in range(1, 13):
            opts = set()
            for Y in a_children(X):
                opts.add(col_claim(s - 1, Y, k))
            if 1 in X:
                i = X.index(1)
                Z = X[:i] + X[i+1:]
                opts.add(0 if len(Z) == 0 else far_field(s - 1))
            if s >= 2:
                cv = d2claim(s, X, k - 1) if k >= 2 else off0claim(s, X, 2)
                opts.add(1 ^ cv)
            red = mex(opts)
            cl = d1claim(s, X, k)
            chk('Y3', red == cl, 's=%d X=%s k=%d claim=%d rewrite=%d' % (s, X, k, cl, red))
            c['y3'] += 1
# Y4: D2 claim rewrite from D1 claims+OFF0+engine d3, s=1..11 k=1..12
for s in range(1, 12):
    for X in parts(s):
        for k in range(1, 13):
            opts = set()
            for Y in a_children(X):
                opts.add(d1claim(s - 1, Y, k))
            if 1 in X:
                i = X.index(1)
                Z = X[:i] + X[i+1:]
                opts.add(col_claim(s - 1, Z, k))
            if s >= 3:
                cv = H(s + k - 1, X, s - 3) if k >= 2 else off0claim(s, X, 3)
                opts.add(1 ^ cv)
            red = mex(opts)
            cl = d2claim(s, X, k)
            chk('Y4', red == cl, 's=%d X=%s k=%d claim=%d rewrite=%d' % (s, X, k, cl, red))
            c['y4'] += 1
# Y5: has-1 agreement (SZ+J corollaries) s<=12
for s in range(4, 13):
    for X in parts(s):
        if min(X) != 1 or all(x == 1 for x in X): continue
        for k in range(1, 15):
            exp = 0 if s % 2 == 0 else 1
            v = H(s + k, X, s - 2)
            chk('Y5', v == exp, 's=%d X=%s k=%d got=%d exp=%d' % (s, X, k, v, exp))
            c['y5'] += 1
# Y6: r(X)=1 (K3545 (b) instance) s=1..12
for s in range(1, 13):
    for X in parts(s):
        chk('Y6', H(s, X, s - 1) == 1, 's=%d X=%s' % (s, X))
        c['y6'] += 1
print('bad=%d total=%d counts=%s' % (bad, total, c))
for f in fails: print('FAIL', f)
sys.exit(0 if bad == 0 else 1)
