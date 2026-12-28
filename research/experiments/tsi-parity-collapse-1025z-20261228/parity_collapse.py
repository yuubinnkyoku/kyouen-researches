#!/usr/bin/env python3
"""parity_collapse.py — diagonal parity-collapse test across D.
For each D, s, X: the values v_k = H(s-k, X, s-k-D) over valid k (z>=0)
should take at most 2 values, one per k-parity (R = s-k parity).
This is the weak form of shape universality, testable WITHOUT extracting
the value law. Usage: parity_collapse.py <dmin> <dmax> <smax>"""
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
    dmin, dmax, smax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for D in range(dmin, dmax + 1):
        tot = bad = 0
        ex = ''
        for s in range(D + 1, smax + 1):
            for X in partitions(s):
                vo, ve = None, None
                kmax = min(22, s - D)
                if kmax < 1:
                    continue
                tot += 1
                for k in range(1, kmax + 1):
                    v = H(s - k, X, s - k - D)
                    if k % 2 == 1:
                        if vo is None: vo = v
                        elif v != vo:
                            bad += 1; ex = ex or f'D={D} s={s} X={list(X)} k={k} odd-vals differ'
                            vo = v if vo is None else vo
                    else:
                        if ve is None: ve = v
                        elif v != ve:
                            bad += 1; ex = ex or f'D={D} s={s} X={list(X)} k={k} even-vals differ'
                if bad > 3:
                    break
        status = 'PASS' if bad == 0 else f'FAIL ({bad})'
        print(f'D={D}: s={D+1}..{smax} fams={tot} parity-collapse {status} {ex[:80]}')
        if bad > 3:
            break

if __name__ == '__main__':
    main()
