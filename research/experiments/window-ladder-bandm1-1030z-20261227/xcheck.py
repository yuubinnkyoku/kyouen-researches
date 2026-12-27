#!/usr/bin/env python3
# Independent Python cross-check for the window-ladder-bandm1 kit.
# Raw recursion (no empty-fiber shortcut, separate code path from engine.js).
# Mirrors: W2 / W3 / W4 / S / explicit rows (B) / T edge points / AO contrasts,
# on complete s<=9 (all families) + s=10..12 spots. Fail-closed.
import sys
from functools import lru_cache

@lru_cache(maxsize=None)
def Hp(R, X, z):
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
            opts.add(Hp(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(Hp(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ Hp(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def fams(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            if len(cur) >= 2:
                out.append(tuple(sorted(cur, reverse=True)))
            return
        for p in range(min(mx, rem), 0, -1):
            rec(rem - p, p, cur + (p,))
    rec(s, s, ())
    return out

def is_ao(X): return all(x == 1 for x in X)
def ones(X): return sum(1 for x in X if x == 1)
def is_21k(X): return len(X) == sum(X) - 1 and X[0] == 2
def expl_rho(s, R):
    if R <= s - 1: return 2 * (R % 2)
    if R == s: return 1
    return 0 if s % 2 == 0 else 1
def expl_sig(s, R):
    if R <= s - 2: return 2 * (R % 2)
    if R == s - 1: return 1
    if s % 2 == 0: return 0
    if R == s: return 2
    return 1

pts = 0
bad = []
def chk(cond, info):
    global pts
    pts += 1
    if not cond:
        bad.append(info)

# X1: W2 complete s=3..9
for s in range(3, 10):
    for X in fams(s):
        h1 = 1 in X
        for z in range(0, s - 2):
            e = 2 * (z % 2) if h1 else 0
            chk(Hp(z + 2, X, z) == e, ('W2', X, s, z))
# X2: W3 complete s=4..9 (non-AO: 2((z+3)%2) on [0,s-3]; AO: 0)
for s in range(4, 10):
    for X in fams(s):
        if 1 not in X:
            continue
        for z in range(0, s - 2):
            e = 0 if is_ao(X) else 2 * ((z + 3) % 2)
            chk(Hp(z + 3, X, z) == e, ('W3', X, s, z))
# X3: W4 complete s=5..9 (non-AO)
for s in range(5, 10):
    for X in fams(s):
        if 1 not in X or is_ao(X):
            continue
        g = ones(X) >= 2 and not is_21k(X)
        for z in range(0, s - 4):
            e = 2 * ((z + 4) % 2) if g else 1
            chk(Hp(z + 4, X, z) == e, ('W4', X, s, z))
# X4: S complete s odd 3..9 (all has-1): sigma(s)=2
for s in range(3, 10, 2):
    for X in fams(s):
        if 1 not in X:
            continue
        chk(Hp(s, X, s - 2) == 2, ('S', X, s))
# X5: explicit rows complete s=3..9, R in [0, 2s+n+2]
for s in range(3, 10):
    for X in fams(s):
        if 1 not in X or is_ao(X):
            continue
        cap = 2 * s + len(X) + 2
        for R in range(0, cap + 1):
            chk(Hp(R, X, s - 1) == expl_rho(s, R), ('rho', X, s, R))
            chk(Hp(R, X, s - 2) == expl_sig(s, R), ('sig', X, s, R))
# X6: T edge points complete s=4..9
for s in range(4, 10):
    for X in fams(s):
        if 1 not in X:
            continue
        if is_ao(X):
            chk(Hp(s, X, s - 3) == 0, ('TaoS', X, s))
        else:
            chk(Hp(s, X, s - 3) == 2 * (s % 2), ('T', X, s))
        chk(Hp(s - 1, X, s - 3) == 2 * ((s - 3) % 2), ('Tm1', X, s))
# X7: collapse vs (s-1,1) s=3..9
for s in range(3, 10):
    Y = (s - 1, 1)
    for X in fams(s):
        if 1 not in X or is_ao(X):
            continue
        cap = 2 * s + len(X) + 2
        for R in range(0, cap + 1):
            chk(Hp(R, X, s - 1) == Hp(R, Y, s - 1), ('collapse-rho', X, s, R))
            chk(Hp(R, X, s - 2) == Hp(R, Y, s - 2), ('collapse-sig', X, s, R))
# X8: spots s=10..12 (has-1 non-AO)
spots = [(10, [(9, 1), (5, 4, 1), (4, 3, 2, 1)]), (11, [(10, 1), (6, 4, 1), (3, 3, 3, 1, 1)]),
         (12, [(11, 1), (7, 4, 1), (5, 3, 2, 1, 1)])]
for s, fs in spots:
    for X in fs:
        for z in range(0, s - 2):
            chk(Hp(z + 2, X, z) == 2 * (z % 2), ('W2s', X, s, z))
        for z in range(0, s - 2):
            chk(Hp(z + 3, X, z) == 2 * ((z + 3) % 2), ('W3s', X, s, z))
        for R in range(0, s + 20):
            chk(Hp(R, X, s - 1) == expl_rho(s, R), ('rhos', X, s, R))
            chk(Hp(R, X, s - 2) == expl_sig(s, R), ('sigs', X, s, R))
        chk(Hp(s, X, s - 3) == 2 * (s % 2), ('Ts', X, s))

print('xcheck pts=%d bad=%d' % (pts, len(bad)))
for b in bad[:10]:
    print('BAD', b)
sys.exit(0 if not bad else 1)
