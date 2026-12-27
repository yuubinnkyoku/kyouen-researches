# Independent Python cross-check for the DIAGONAL COROLLARY kit (1115z-20261227).
# Separate engine implementation (dict memo, tuple keys); verifies the corollary
# content on a smaller complete scope: U-pattern (DIAGONAL z<=s-1 + W1), PM row
# z=s, the z=s boundary, and the GAP-2 discharge profile (lite s=6..12).
import sys
from functools import lru_cache

memo = {}
def H(R, X, z):
    if R == 0: return 0
    if not X: return 0
    key = (R, X, z)
    hit = memo.get(key)
    if hit is not None: return hit
    opts = set()
    for i, x in enumerate(X):
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts: g += 1
    memo[key] = g
    return g

def q(k): return k if k % 2 == 1 else k - 1
def PM(s, R):
    M = q(s + 1)
    return 2 * (R % 2) if R <= M else s % 2

def fams_all(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            if len(cur) >= 2: out.append(tuple(sorted(cur, reverse=True)))
            return
        for t in range(min(mx, rem), 0, -1):
            rec(rem - t, t, cur + [t])
    rec(s, s, [])
    return out

def fams_1free(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            if len(cur) >= 2: out.append(tuple(sorted(cur, reverse=True)))
            return
        if len(cur) >= 10: return
        for t in range(min(mx, rem), 1, -1):
            rec(rem - t, t, cur + [t])
    rec(s, s, [])
    return out

def classify(X):
    n = len(X)
    if n == 2: return 'two'
    if all(t == X[0] for t in X): return 'alleq'
    if n == 3:
        a, b, c = X
        if (a == b + 1 and b == c) or (a == b and b == c + 1): return 'z0'
    return 'mixed'

def mex(S):
    g = 0
    while g in S: g += 1
    return g

def main():
    lines = []
    def bad_check(name, bad, total):
        lines.append(f"{name}: pts={total} bad={bad}")
        return bad

    # X1: U-pattern complete s=3..10
    bad = 0; n = 0
    for s in range(3, 11):
        for X in fams_all(s):
            for z in range(0, s):
                for t in range(0, z + 1):
                    n += 1
                    if H(t, X, z) != 2 * (t % 2): bad += 1
                n += 1
                if H(z + 1, X, z) != 1: bad += 1
    assert bad_check('X1_upattern_s3_10', bad, n) == 0

    # X2: PM row z=s complete s=3..10
    bad = 0; n = 0
    for s in range(3, 11):
        M = q(s + 1)
        for X in fams_all(s):
            for t in range(0, M + 1):
                n += 1
                if H(t, X, s) != PM(s, t): bad += 1
    assert bad_check('X2_pmrow_s3_10', bad, n) == 0

    # X4: boundary H(s+1;X;s)
    bad = 0; n = 0
    for s in range(3, 11):
        exp = 2 if s % 2 == 0 else 1
        for X in fams_all(s):
            n += 1
            if H(s + 1, X, s) != exp: bad += 1
    assert bad_check('X4_boundary_s3_10', bad, n) == 0

    # X5: GAP-2 profile lite s=6..12
    uniques = []; frees = 0; famN = 0
    for s in range(6, 13):
        for X in fams_1free(s):
            if min(X) != 2: continue
            kind = classify(X)
            if kind == 'alleq': continue
            famN += 1
            z = s - 5; z2 = z - 1
            Rm = s + z + len(X) - 2
            srt = sorted(X, reverse=True)
            m2 = srt[-2]
            EX = q(s - 2 + m2) if kind == 'mixed' else -1
            end = 2 * s - 5
            Y = tuple(sorted((s - 2, 2), reverse=True))
            def v(R):
                b = H(R, Y, z)
                if kind == 'mixed' and R % 2 == 1 and EX < R <= end: return s % 2
                return b
            for R in range(1, Rm + 1):
                known = set()
                for t in set(X):
                    if t == 2:
                        child = tuple(sorted(tuple(1 if i == X.index(2) else u for i, u in enumerate(X)), reverse=True))
                        tp = s - 1; zz = tp - 4
                        srtZ = sorted(child, reverse=True)
                        m2p = srtZ[-2]
                        S2 = tp + m2p if (tp + m2p) % 2 == 0 else tp + m2p - 1
                        E2 = tp + zz
                        inBlk = (R - 1) % 2 == 0 and S2 <= R - 1 <= E2
                        val = (tp % 2) if inBlk else H(R - 1, tuple(sorted((tp - 1, 1), reverse=True)), zz)
                    else:
                        i = X.index(t)
                        child = tuple(sorted(tuple(u - 1 if j == i else u for j, u in enumerate(X)), reverse=True))
                        val = H(R - 1, tuple(sorted((s - 3, 2), reverse=True)), s - 5)
                    known.add(val)
                if z2 >= 0:
                    wok = [w for w in range(5) if mex(known | {1 ^ w}) == v(R)]
                    if len(wok) == 1: uniques.append((s, X, R - 1, wok[0], z2))
                    else: frees += 1
    closed = 0; isolated = []
    for (s, X, rr, w, z2) in uniques:
        if rr % 2 == 0 and rr <= z2 and w == 0: closed += 1
        elif rr == z2 + 1 and rr % 2 == 1 and w == 1: closed += 1
        else: isolated.append((s, X, rr, w))
    lines.append(f"X5_gap2_lite_s6_12: fams={famN} unique={len(uniques)} free={frees} closedByUW1={closed} isolated={sorted(isolated)}")
    assert famN == 35, famN
    assert len(uniques) == 126, len(uniques)
    assert frees == 463, frees
    assert closed == 124, closed
    assert sorted(isolated) == [(7, (3, 2, 2), 8, 0), (8, (3, 3, 2), 10, 1)], isolated
    # engine-verify isolated actuals
    for (s, X, rr, w) in isolated:
        act = H(rr, X, s - 6)
        assert act == w, (X, rr, act, w)
    lines.append('X5 isolated actuals: OK (both match required)')

    print('\n'.join(lines))
    print('XCHECK PASS')

try:
    main()
except AssertionError as e:
    print('XCHECK FAILED: ' + str(e)); sys.exit(1)
