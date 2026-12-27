#!/usr/bin/env python3
"""Independent cross-check for the DIAGONAL-LAW kit (xcheck4).
Reimplements the residual engine H(R;X;z) from scratch in Python (independent of
engine.js) and re-runs reduced-but-complete batteries:
  X1: DIAGONAL LAW + W1, complete s=3..10, all multisets |X|>=2, z<=s-3.
  X2: single-token lemma, a<=8, z'<=7.
  X3: GAP-2 closure lite: m=2 profile s=6..12, unique constraint points must be
      653-like subset -> every point closed by diagonal/W1 except the 2 isolated.
  X4: two isolated far points' actual values: H(8;[3,2,2];1)=0, H(10;[3,3,2];2)=1.
Deterministic; exit 0 iff all batteries pass.
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

memo = {}

def norm(X):
    return tuple(sorted(X, reverse=True))

def mex(s):
    g = 0
    while g in s:
        g += 1
    return g

def H(R, X, z):
    if R == 0:
        return 0
    if len(X) == 0:
        return 0
    X = norm(X)
    key = (R, X, z)
    v = memo.get(key)
    if v is not None:
        return v
    opts = set()
    # A: token x>=2 -> x-1 ; B: token 1 -> remove, z+1 ; C: z>=1 -> z-1 xor 1
    for i, x in enumerate(X):
        if x >= 2:
            opts.add(H(R - 1, X[:i] + (x - 1,) + X[i + 1:], z))
        else:
            opts.add(H(R - 1, X[:i] + X[i + 1:], z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    v = mex(opts)
    memo[key] = v
    return v

def all_parts(s, max_len):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        if len(cur) >= max_len:
            return
        for x in range(min(mx, rem), 0, -1):
            rec(rem - x, x, cur + [x])
    rec(s, s, [])
    return out

def main():
    ok = True

    # X1: complete s=3..10
    pairs = pts = badD = badW = 0
    for s in range(3, 11):
        for X in all_parts(s, 8):
            if len(X) < 2:
                continue
            for z in range(0, s - 2):
                pairs += 1
                for rr in range(0, z + 1):
                    pts += 1
                    if H(rr, X, z) != 2 * (rr % 2):
                        badD += 1
                if H(z + 1, X, z) != 1:
                    badW += 1
    print(f"X1 pairs={pairs} pts={pts} diagonal_bad={badD} w1_bad={badW}")
    if badD or badW:
        ok = False

    # X2: single-token lemma
    bad = 0
    for a in range(1, 9):
        for z in range(0, 8):
            for rr in range(0, min(z, a) + 1):
                if H(rr, (a,), z) != 2 * (rr % 2):
                    bad += 1
            if z >= a + 1 and H(a + 1, (a,), z) == 2 * ((a + 1) % 2):
                bad += 1
    print(f"X2 single-token bad={bad}")
    if bad:
        ok = False

    # X3: GAP-2 closure lite (m=2, s=6..12)
    def q(k):
        return k if k % 2 == 1 else k - 1

    def p(k):
        return k if k % 2 == 0 else k - 1

    def fams(s):
        out = []
        def rec(rem, mx, cur):
            if rem == 0 and len(cur) >= 2:
                out.append(tuple(cur))
                return
            if len(cur) >= 10:
                return
            for t in range(min(mx, rem), 1, -1):
                rec(rem - t, t, cur + [t])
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

    uniques = closed = 0
    iso = []
    for s in range(6, 13):
        for X in fams(s):
            if min(X) != 2:
                continue
            kind = classify(X)
            if kind == 'alleq':
                continue
            m = 2
            z = s - 5
            if z < 1:
                continue
            Y = norm((s - m, m))
            nn = len(X)
            Rm = s + z + nn - 2
            srt = sorted(X, reverse=True)
            m2 = srt[nn - 2]
            EX = q(s - m + m2) if kind == 'mixed' else -1
            end = 2 * s - 2 * m - 1

            def v(R):
                b = H(R, Y, z)
                if kind == 'mixed' and R % 2 == 1 and EX < R <= end:
                    return s % 2
                return b

            for R in range(1, Rm + 1):
                known = set()
                for t in set(X):
                    if t == 2:
                        tp = s - 1
                        zz = tp - 4
                        idx = X.index(2)
                        child = norm(X[:idx] + (1,) + X[idx + 1:])
                        srtZ = sorted(child, reverse=True)
                        m2p = srtZ[len(child) - 2]
                        S2 = p(tp + m2p)
                        E2 = tp + zz
                        if (R - 1) % 2 == 0 and S2 <= R - 1 <= E2:
                            known.add(tp % 2)
                        else:
                            known.add(H(R - 1, norm((tp - 1, 1)), zz))
                    else:
                        known.add(H(R - 1, norm((s - 3, 2)), s - 5))
                wok = []
                for w in range(0, 5):
                    S = set(known)
                    S.add(1 ^ w)
                    if mex(S) == v(R):
                        wok.append(w)
                if len(wok) != 1:
                    continue
                uniques += 1
                rr = R - 1
                z2 = z - 1
                w = wok[0]
                wact = H(rr, X, z2)
                if (rr % 2 == 0 and rr <= z2 and w == 0) or (rr == z2 + 1 and w == 1):
                    closed += 1
                else:
                    iso.append((X, s, rr, w, wact))
    print(f"X3 uniques={uniques} closed={closed} isolated={iso}")
    if len(iso) != 2:
        ok = False
    else:
        (Xa, sa, rra, wa, aa), (Xb, sb, rrb, wb, ab_) = iso
        if not (tuple(Xa) == (3, 2, 2) and sa == 7 and rra == 8 and wa == 0 and aa == 0):
            ok = False
        if not (tuple(Xb) == (3, 3, 2) and sb == 8 and rrb == 10 and wb == 1 and ab_ == 1):
            ok = False
    if uniques < 100 or closed != uniques - 2:
        ok = False  # sanity: lite profile (s<=12) substantially reproduced, only 2 isolated

    # X4: isolated point values
    v8 = H(8, (3, 2, 2), 1)
    v10 = H(10, (3, 3, 2), 2)
    print(f"X4 H(8;(3,2,2);1)={v8} H(10;(3,3,2);2)={v10}")
    if v8 != 0 or v10 != 1:
        ok = False

    print("XCHECK " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
