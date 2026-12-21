#!/usr/bin/env python3
"""Independent Python port of the pair-based 6xm exactly-7 circle census.

Enumerates (y1,y2,t1,t2) -> (R,b) exactly as the Node census does, but in a
separate language/implementation, then evaluates circles for N=7 and the
tangent/non-tangent split.  Usage: pair_census.py m1 m2 ...
"""
import sys
from math import isqrt

def eval_circle(R, b, m, min_n=7):
    t = [None]*6
    for y in range(6):
        d = 2*y - b
        q = R - d*d
        if q >= 0:
            r = isqrt(q)
            if r*r == q:
                t[y] = r
    occ = [y for y in range(6) if t[y] is not None]
    if len(occ) < 4:
        return []
    par = (R - b) % 2
    S = 2*(m-1)
    out = []
    for s in range(par, S+1, 2):
        N = 0
        tangent = False
        for y in range(6):
            if t[y] is None:
                continue
            if t[y] == 0:
                N += 1
                tangent = True
                continue
            xa = (s - t[y]) / 2
            xb = (s + t[y]) / 2
            pts = (1 if 0 <= xa <= m-1 else 0) + (1 if 0 <= xb <= m-1 else 0)
            N += pts
        if N >= min_n:
            out.append((s, N, tangent))
    return out

def census(m):
    T = 2*(m-1)
    seen = set()
    tang = nontang = 0
    for y1 in range(6):
        for y2 in range(y1+1, 6):
            D = y2 - y1
            DD = 4*D*D
            for t1 in range(T+1):
                t1sq = t1*t1
                for t2 in range(T+1):
                    num = t1sq - t2*t2 - DD
                    if num % (4*D) != 0:
                        continue
                    d1 = num // (4*D)
                    b = 2*y1 - d1
                    R = t1sq + d1*d1
                    key = (R, b)
                    if key in seen:
                        continue
                    seen.add(key)
                    for (s, N, tangent) in eval_circle(R, b, m):
                        if N == 7:
                            if tangent: tang += 1
                            else: nontang += 1
    return tang, nontang

if __name__ == '__main__':
    for m in [int(a) for a in sys.argv[1:]]:
        t, n = census(m)
        print(f'm={m} tangent={t} nontangent={n}', flush=True)
