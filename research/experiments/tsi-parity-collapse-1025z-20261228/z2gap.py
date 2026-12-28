#!/usr/bin/env python3
"""z2gap.py — reduction of the TSI z=2 case to Lemma Z.
Joint distribution (h1, g) = (H(R,X,1), H(R-1,X,0)) for 1 <= R <= s(X):
observed ONLY the pairs (0,0), (0,2), (1,1), (2,0) — equivalently
Lemma Z: H(R,X,1) XOR H(R-1,X,0) in {0, 2}.
Given JD/Lemma Z, the z=2 case of TSI closes automatically:
  h1=2 -> g=0: c=3 > mex=0;  h1=1 -> g=1: c=0 in S (mex=1 forces 0 in S);
  h1=0 -> g in {0,2}: c=1 > mex=0, or c=1 in S (mex=2 forces 1 in S).
Usage: z2gap.py <smax>"""
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

@lru_cache(maxsize=None)
def H(R, X, z):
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
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    from collections import Counter
    cnt = Counter()
    bad = 0
    badex = []
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                h1 = H(R, X, 1)
                g = H(R - 1, X, 0)
                cnt[(h1, g)] += 1
                if (h1 ^ g) not in (0, 2):
                    bad += 1
                    if len(badex) < 5:
                        badex.append(f's={s} X={list(X)} R={R}: h1={h1} g={g} xor={h1^g}')
    tot = sum(cnt.values())
    print(f'Lemma Z joint distribution, s<={smax}, 1<=R<=s(X): states={tot} bad={bad}')
    for k in sorted(cnt):
        print(f'  (h1,g)={k}: {cnt[k]}')
    for e in badex:
        print('  VIOLATION', e)
    print('LEMMA Z ' + ('HOLDS (h1 XOR g in {0,2} everywhere)' if bad == 0 else 'BROKEN'))

if __name__ == '__main__':
    main()
