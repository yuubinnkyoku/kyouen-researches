#!/usr/bin/env python3
"""Impl A (Python): coplanar-4 game on a x b x c integer lattice.
Coplanarity: 4x4 determinant [x,y,z,1] (Leibniz, exact int).
Full safe-position enumeration + Grundy g / misere-aux h via memoized recursion.
Calibrated: 2x2x2, 2x3x3, 2x3x4, 3x3x3, 3x3x4 all match published values."""
import sys, json, time
from itertools import combinations, permutations

def det4(rows):
    total = 0
    for perm in permutations(range(4)):
        sgn = 1
        for i in range(4):
            for j in range(i+1, 4):
                if perm[i] > perm[j]: sgn = -sgn
        prod = 1
        for i in range(4):
            prod *= rows[i][perm[i]]
        total += sgn * prod
    return total

def build(a, b, c):
    pts = [(x, y, z) for z in range(c) for y in range(b) for x in range(a)]
    n = len(pts)
    forb = []
    for combo in combinations(range(n), 4):
        i, j, k, l = combo
        if det4([(*pts[i],1), (*pts[j],1), (*pts[k],1), (*pts[l],1)]) == 0:
            forb.append(combo)
    fs_containing = [[] for _ in range(n)]
    for fid, combo in enumerate(forb):
        for p in combo:
            fs_containing[p].append(fid)
    return pts, n, forb, fs_containing

def solve(a, b, c, want_grundy=True):
    pts, n, forb, fsc = build(a, b, c)
    counts, maximal = {}, {}
    cnt = [0] * len(forb)
    blocked = [0] * n
    S = [0] * n
    memo = {}

    def add_stone(i):
        S[i] = 1
        for fid in fsc[i]:
            c = cnt[fid] + 1
            cnt[fid] = c
            if c == 3:
                for p in forb[fid]:
                    if not S[p]:
                        blocked[p] += 1
                        break
    def remove_stone(i):
        for fid in fsc[i]:
            if cnt[fid] == 3:
                for p in forb[fid]:
                    if not S[p]:
                        blocked[p] -= 1
                        break
            cnt[fid] -= 1
        S[i] = 0

    def gh(mask, size):
        if mask in memo: return memo[mask]
        ext = [j for j in range(n) if not S[j] and blocked[j] == 0]
        counts[size] = counts.get(size, 0) + 1
        if not ext:
            maximal[size] = maximal.get(size, 0) + 1
            res = (0, 1)
            memo[mask] = res
            return res
        gs, hs = [], []
        for j in ext:
            add_stone(j)
            gm, hm = gh(mask | (1 << j), size + 1)
            remove_stone(j)
            gs.append(gm); hs.append(hm)
        def mex(v):
            s = set(v); i = 0
            while i in s: i += 1
            return i
        res = (mex(gs), mex(hs))
        memo[mask] = res
        return res

    sys.setrecursionlimit(20000)
    if want_grundy:
        g0, h0 = gh(0, 0)
        first = {}
        for j in range(n):
            add_stone(j)
            gm, hm = gh(1 << j, 1)
            remove_stone(j)
            first[str(pts[j])] = [gm, hm]
        return dict(a=a, b=b, c=c, n=n, forb=len(forb), counts=counts,
                    maximal=maximal, g_empty=g0, h_empty=h0, first=first)
    else:
        def dfs(last, size):
            counts[size] = counts.get(size, 0) + 1
            ext = [j for j in range(n) if not S[j] and blocked[j] == 0]
            if not ext:
                maximal[size] = maximal.get(size, 0) + 1
            for j in ext:
                if j > last:
                    add_stone(j)
                    dfs(j, size + 1)
                    remove_stone(j)
        dfs(-1, 0)
        return dict(a=a, b=b, c=c, n=n, forb=len(forb), counts=counts, maximal=maximal)

if __name__ == '__main__':
    a, b, c = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    want_g = len(sys.argv) > 4 and sys.argv[4] == 'grundy'
    t0 = time.time()
    r = solve(a, b, c, want_grundy=want_g)
    r['wall_s'] = round(time.time() - t0, 1)
    if want_g:
        agg = {}
        for k, v in r['first'].items():
            key = (v[0], v[1])
            agg[key] = agg.get(key, 0) + 1
        r['first_moves_gh'] = {f"{k[0]},{k[1]}": v for k, v in sorted(agg.items())}
        del r['first']
    print(json.dumps(r, sort_keys=True))

