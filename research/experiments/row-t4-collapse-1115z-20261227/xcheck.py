#!/usr/bin/env python3
# Independent Python cross-implementation for the ROW-T4 COLLAPSE kit
# (row-t4-collapse-1115z-20261227). Raw recursion, separate code path from engine.js.
# Fail-closed: any mismatch -> exit 1.
#
# P1: ROW-T4 census t=6..14 complete (65 fams): row_{t-4}(X) vs row_{t-4}((t-2,2)),
#     exceptions exactly {(2,2,2)@t6 R8 (1 vs 0), (2,2,2,2)@t8 R13 (2 vs 0)}.
# P2: B2-prime s=6..12: mex{true (i) A-children, K3537-form (ii), engine (iii)} = v(R).
# P3: exception point values + alleq (2^5)@t10 clean + z0 clean.
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

@lru_cache(maxsize=None)
def H(R, X, z):
    # X: tuple sorted descending
    if R == 0:
        return 0
    if len(X) == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = list(X[:i]) + [x - 1] + list(X[i + 1:])
            Y.sort(reverse=True)
            opts.add(H(R - 1, tuple(Y), z))
        else:
            Y = list(X[:i]) + list(X[i + 1:])
            Y.sort(reverse=True)
            opts.add(H(R - 1, tuple(Y), z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def norm(xs):
    return tuple(sorted(xs, reverse=True))

def fams_min2(t):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            if len(cur) >= 3 and min(cur) == 2:
                out.append(tuple(sorted(cur, reverse=True)))
            return
        for p_ in range(min(mx, rem), 1, -1):
            rec(rem - p_, p_, cur + [p_])
    rec(t, t, [])
    return out

def fams_all(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0 and len(cur) >= 2:
            out.append(tuple(sorted(cur, reverse=True)))
            return
        if len(cur) >= 12:
            return
        for p_ in range(min(mx, rem), 1, -1):
            rec(rem - p_, p_, cur + [p_])
    rec(s, s, [])
    return out

def classify(X):
    n = len(X)
    if n == 2:
        return 'two'
    if all(t == X[0] for t in X):
        return 'alleq'
    if n == 3:
        a, b, c = X
        if (a == b + 1 and b == c) or (a == b and b == c + 1):
            return 'z0'
    return 'mixed'

def q(k):
    return k if k % 2 == 1 else k - 1

def p_(k):
    return k if k % 2 == 0 else k - 1

def mex(S):
    g = 0
    while g in S:
        g += 1
    return g

def main():
    failures = []

    # P1: census t=6..14
    fams = 0
    pts = 0
    bad = []
    for t in range(6, 15):
        z = t - 4
        body = norm([t - 2, 2])
        for X in fams_min2(t):
            fams += 1
            Rm = t + z + len(X) - 2
            for R in range(Rm + 1):
                pts += 1
                a, b = H(R, X, z), H(R, body, z)
                if a != b:
                    bad.append((t, ','.join(map(str, X)), R, a, b))
    exp = [(6, '2,2,2', 8, 1, 0), (8, '2,2,2,2', 13, 2, 0)]
    if fams != 65:
        failures.append('P1 fams %d != 65' % fams)
    if bad != exp:
        failures.append('P1 exceptions %r != %r' % (bad, exp))
    print('P1 census t=6..14: fams %d pts %d exceptions %r' % (fams, pts, bad))

    # P2: B2-prime s=6..12
    famN = 0
    badp = 0
    diffs = []
    for s in range(6, 13):
        for X in fams_all(s):
            if min(X) != 2:
                continue
            kind = classify(X)
            if kind == 'alleq':
                continue
            famN += 1
            z = s - 5
            Y = norm([s - 2, 2])
            nn = len(X)
            Rm = s + z + nn - 2
            srt = sorted(X, reverse=True)
            m2 = srt[nn - 2]
            EX = q(s - 2 + m2) if kind == 'mixed' else -1
            for R in range(1, Rm + 1):
                opts = set()
                for t in sorted(set(X)):
                    if t == 2:
                        child = list(X)
                        child[child.index(2)] = 1
                        child = norm(child)
                        tp = s - 1
                        zz = tp - 4
                        srtZ = sorted(child, reverse=True)
                        m2p = srtZ[len(srtZ) - 2]
                        S2 = p_(tp + m2p)
                        E2 = tp + zz
                        inBlk = (R - 1) % 2 == 0 and S2 <= R - 1 <= E2
                        opts.add(tp % 2 if inBlk else H(R - 1, norm([tp - 1, 1]), zz))
                    else:
                        i = X.index(t)
                        child = list(X)
                        child[i] = t - 1
                        child = norm(child)
                        trueVal = H(R - 1, child, z)
                        bodyVal = H(R - 1, norm([s - 3, 2]), s - 5)
                        if trueVal != bodyVal:
                            diffs.append((s, ','.join(map(str, X)), R, trueVal, bodyVal))
                        opts.add(trueVal)
                if z - 1 >= 0:
                    opts.add(1 ^ H(R - 1, X, z - 1))
                bv = H(R, Y, z)
                v = (s % 2 if (kind == 'mixed' and R % 2 == 1 and R > EX and R <= 2 * s - 5) else bv)
                if mex(opts) != v:
                    badp += 1
    expd = [(7, '3,2,2', 9, 1, 0), (9, '3,2,2,2', 14, 2, 0)]
    if diffs != expd:
        failures.append('P2 diffs %r != %r' % (diffs, expd))
    if badp != 0:
        failures.append('P2 violations %d' % badp)
    print('P2 B2-prime s=6..12: fams %d violations %d true-i-diffs %r' % (famN, badp, diffs))

    # P3: spots
    a = H(8, norm([2, 2, 2]), 2)
    b = H(8, norm([4, 2]), 2)
    if (a, b) != (1, 0):
        failures.append('P3 (2,2,2)@R8 (%d,%d) != (1,0)' % (a, b))
    a = H(13, norm([2, 2, 2, 2]), 4)
    b = H(13, norm([6, 2]), 4)
    if (a, b) != (2, 0):
        failures.append('P3 (2,2,2,2)@R13 (%d,%d) != (2,0)' % (a, b))
    # alleq (2^5)@t10 clean
    t = 10
    z = t - 4
    X = norm([2] * 5)
    body = norm([t - 2, 2])
    Rm = t + z + 5 - 2
    cl = sum(1 for R in range(Rm + 1) if H(R, X, z) != H(R, body, z))
    if cl != 0:
        failures.append('P3 (2^5)@t10 diffs %d' % cl)
    # z0 clean
    for Xs in [(3, 2, 2), (3, 3, 2)]:
        t = sum(Xs)
        z = t - 4
        X = norm(Xs)
        body = norm([t - 2, 2])
        Rm = t + z + 3 - 2
        cl = sum(1 for R in range(Rm + 1) if H(R, X, z) != H(R, body, z))
        if cl != 0:
            failures.append('P3 z0 %s diffs %d' % (Xs, cl))
    print('P3 spots: (2,2,2)@R8=(1,0) (2,2,2,2)@R13=(2,0) (2^5)@t10 clean z0 clean')

    if failures:
        print('XCHECK FAIL:')
        for f in failures:
            print('  ' + f)
        sys.exit(1)
    print('XCHECK PASS')

if __name__ == '__main__':
    main()
