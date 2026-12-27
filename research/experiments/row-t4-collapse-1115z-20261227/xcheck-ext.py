#!/usr/bin/env python3
# Independent Python cross-implementation for the ROW-T4 EXTENSION addendum
# (row-t4-collapse-1115z-20261227, ext.js batteries E1-E4). Raw recursion,
# separate code path from engine.js / ext.js. Fail-closed: any mismatch -> exit 1.
#
# X1: ROW-T4 census t=21..22 complete (240 fams): exceptions exactly 0.
# X2: alleq (2^11)@t22 and (2^12)@t24 clean (band-edge rows 18, 20).
# X3: B2-prime s=19..20 complete min=2 domain (true mode): bad 0, true-i diffs 0.
# X4: GAP-2 profile spots: the 2 unsupplied recorded points keep their required
#     values ((3,2,2)@s7 R9 w=0 known={0} v=2; (3,3,2)@s8 R11 w=1 known={1} v=2);
#     nearest Theorem-U-supplied neighbors behave as published.
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

@lru_cache(maxsize=None)
def H(R, X, z):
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
                out.append(tuple(cur))
            return
        for pt in range(min(mx, rem), 1, -1):
            rec(rem - pt, pt, cur + [pt])
    rec(t, t, [])
    return out

def fams_all(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0 and len(cur) >= 2:
            out.append(tuple(cur))
            return
        if len(cur) >= 12:
            return
        for pt in range(min(mx, rem), 1, -1):
            rec(rem - pt, pt, cur + [pt])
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

def p(k):
    return k if k % 2 == 0 else k - 1

def mex(s):
    g = 0
    while g in s:
        g += 1
    return g

def main():
    fails = []

    # X1: census t=21..22 complete
    fams = 0
    pts = 0
    exc = []
    for t in (21, 22):
        z = t - 4
        body = norm([t - 2, 2])
        for X in fams_min2(t):
            fams += 1
            Rm = t + z + len(X) - 2
            for R in range(Rm + 1):
                pts += 1
                a = H(R, X, z)
                b = H(R, body, z)
                if a != b:
                    exc.append((t, X, R, a, b))
    if fams != 240 or exc:
        fails.append('X1 fams=%d exc=%r' % (fams, exc[:3]))
    print('X1 census t=21..22: fams %d pts %d exceptions %d' % (fams, pts, len(exc)))

    # X2: alleq (2^11)@t22, (2^12)@t24
    for k, t in ((11, 22), (12, 24)):
        X = tuple([2] * k)
        z = t - 4
        body = norm([t - 2, 2])
        Rm = t + z + k - 2
        bad = sum(1 for R in range(Rm + 1) if H(R, X, z) != H(R, body, z))
        if bad:
            fails.append('X2 (2^%d) bad=%d' % (k, bad))
        print('X2 alleq (2^%d)@t%d: bad %d' % (k, t, bad))

    # X3: B2-prime s=19..20 (true mode) over min=2 non-alleq domain
    fams3 = 0
    bad3 = 0
    diffs3 = 0
    for s in (19, 20):
        for X in fams_all(s):
            if min(X) != 2:
                continue
            kind = classify(X)
            if kind == 'alleq':
                continue
            fams3 += 1
            z = s - 5
            Y = norm([s - 2, 2])
            nn = len(X)
            Rm = s + z + nn - 2
            srt = sorted(X, reverse=True)
            m2 = srt[nn - 2]
            EX = q(s - 2 + m2) if kind == 'mixed' else -1
            end = 2 * s - 5
            for R in range(1, Rm + 1):
                b = H(R, Y, z)
                v = (s % 2 if (kind == 'mixed' and R % 2 == 1 and R > EX and R <= end) else b)
                opts = set()
                for t in sorted(set(X)):
                    if t == 2:
                        i = X.index(2)
                        child = norm(list(X[:i]) + [1] + list(X[i + 1:]))
                        tp = s - 1
                        zz = tp - 4
                        srtZ = sorted(child, reverse=True)
                        m2p = srtZ[-2]
                        S2 = p(tp + m2p)
                        E2 = tp + zz
                        inBlk = ((R - 1) % 2 == 0 and S2 <= R - 1 <= E2)
                        opts.add(tp % 2 if inBlk else H(R - 1, norm([tp - 1, 1]), zz))
                    else:
                        i = X.index(t)
                        child = norm(list(X[:i]) + [t - 1] + list(X[i + 1:]))
                        trueVal = H(R - 1, child, z)
                        bodyVal = H(R - 1, norm([s - 3, 2]), s - 5)
                        if trueVal != bodyVal:
                            diffs3 += 1
                        opts.add(trueVal)
                if z - 1 >= 0:
                    opts.add(1 ^ H(R - 1, X, z - 1))
                if mex(opts) != v:
                    bad3 += 1
    if fams3 != 153 or bad3 or diffs3:
        fails.append('X3 fams=%d bad=%d diffs=%d' % (fams3, bad3, diffs3))
    print('X3 B2-prime s=19..20: fams %d bad %d true-i-diffs %d' % (fams3, bad3, diffs3))

    # X4: GAP-2 profile spots
    # (3,2,2)@s7: at R=9, known (without C-child) must be {0}, v=2, required w=0
    X = (3, 2, 2)
    s = 7
    z = s - 5
    R = 9
    known = set()
    for t in sorted(set(X)):
        if t == 2:
            child = norm([3, 1, 2])
            tp = s - 1
            zz = tp - 4
            srtZ = sorted(child, reverse=True)
            m2p = srtZ[-2]
            S2 = p(tp + m2p)
            E2 = tp + zz
            inBlk = ((R - 1) % 2 == 0 and S2 <= R - 1 <= E2)
            known.add(tp % 2 if inBlk else H(R - 1, norm([tp - 1, 1]), zz))
        else:
            child = norm([2, 2, 2])
            known.add(H(R - 1, norm([s - 3, 2]), s - 5))  # body form (published B2)
    v9 = H(R, norm([s - 2, 2]), z)
    wok = [w for w in range(5) if mex(known | {1 ^ w}) == v9]
    if wok != [0] or known != {0} or v9 != 2:
        fails.append('X4a known=%r v=%r wok=%r' % (sorted(known), v9, wok))
    print('X4a (3,2,2)@s7 R9: known %r v %d required w %r' % (sorted(known), v9, wok))

    X = (3, 3, 2)
    s = 8
    z = s - 5
    R = 11
    known = set()
    for t in sorted(set(X)):
        if t == 2:
            child = norm([3, 3, 1])
            tp = s - 1
            zz = tp - 4
            srtZ = sorted(child, reverse=True)
            m2p = srtZ[-2]
            S2 = p(tp + m2p)
            E2 = tp + zz
            inBlk = ((R - 1) % 2 == 0 and S2 <= R - 1 <= E2)
            known.add(tp % 2 if inBlk else H(R - 1, norm([tp - 1, 1]), zz))
        else:
            child = norm([2, 3, 2])
            known.add(H(R - 1, norm([s - 3, 2]), s - 5))
    v11 = H(R, norm([s - 2, 2]), z)
    wok = [w for w in range(5) if mex(known | {1 ^ w}) == v11]
    if wok != [1] or known != {1} or v11 != 2:
        fails.append('X4b known=%r v=%r wok=%r' % (sorted(known), v11, wok))
    print('X4b (3,3,2)@s8 R11: known %r v %d required w %r' % (sorted(known), v11, wok))

    if fails:
        print('XCHECK FAIL: ' + '; '.join(fails))
        sys.exit(1)
    print('XCHECK PASS')

main()
