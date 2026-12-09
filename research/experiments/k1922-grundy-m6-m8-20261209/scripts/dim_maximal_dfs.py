#!/usr/bin/env python3
"""dim_maximal_dfs.py — 3D曲線q=4ゲームの極大安全集合センサス（DFS版・Grundyなし）。

2^n全mask列挙が困難な大きい箱（24〜28点）向け。全安全集合をcanonical DFS
（点を添字昇順に追加）で列挙し、極大安全集合のサイズ別個数・s・容量・
各サイズの証人をJSON出力する。Grundy値は計算しない。

検証: (2,2,4)・(2,2,5)で全mask列挙（dim_grundy_census2.py）の
極大ヒストグラム {6:224,7:896,8:32}・{7:1352,8:3704,9:160} と完全一致。

使い方: python3 dim_maximal_dfs.py a b c   （箱 (a,b,c)、出力 /tmp/maximal_a_b_c.json）
"""
import itertools, json, sys, time
from fractions import Fraction

def cross3(a,b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def sub(a,b): return [a[i]-b[i] for i in range(3)]
def det3(a,b,c): return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))
def coplanar4(p1,p2,p3,p4): return det3(sub(p2,p1),sub(p3,p1),sub(p4,p1))==0
def collinear3(p1,p2,p3): return all(x==0 for x in cross3(sub(p2,p1),sub(p3,p1)))
def collinear4(p1,p2,p3,p4):
    u=sub(p2,p1)
    return all(x==0 for x in cross3(u,sub(p3,p1))) and all(x==0 for x in cross3(u,sub(p4,p1)))
def concyclic4(p1,p2,p3,p4):
    if not coplanar4(p1,p2,p3,p4): return False
    pts=[p1,p2,p3,p4]
    for i in range(4):
        if collinear3(pts[i],pts[(i+1)%4],pts[(i+2)%4]): return False
    u=sub(p2,p1); v=sub(p3,p1)
    uu=sum(x*x for x in u); vv=sum(x*x for x in v); uv=sum(u[i]*v[i] for i in range(3))
    det=uu*vv-uv*uv
    a=(uu*vv/2-uv*vv/2)/det; b=(uu*vv/2-uv*uu/2)/det
    o=[p1[i]+a*u[i]+b*v[i] for i in range(3)]
    def d2(q): return sum((q[i]-o[i])**2 for i in range(3))
    return d2(p4)==d2(p1)
def forbidden_quad(p1,p2,p3,p4): return collinear4(p1,p2,p3,p4) or concyclic4(p1,p2,p3,p4)

def maximal_census(a, b, c):
    pts = [(x,y,z) for x in range(a) for y in range(b) for z in range(c)]
    n = len(pts)
    idx = {p:i for i,p in enumerate(pts)}
    quads_at = [[] for _ in range(n)]
    nforb = 0
    for q in itertools.combinations(pts,4):
        if forbidden_quad(*q):
            nforb += 1
            m = 0
            for p in q: m |= 1 << idx[p]
            for p in q: quads_at[idx[p]].append(m)
    def safe_add(Sm, i):
        for fm in quads_at[i]:
            if (Sm | (1 << i)) & fm == fm: return False
        return True
    maximal_sizes = {}
    wit = {}
    nodes = [0]
    def dfs(Sm, last, size):
        nodes[0] += 1
        has = False; exts = []
        for i in range(n):
            if (Sm >> i) & 1: continue
            if safe_add(Sm, i):
                has = True
                if i > last: exts.append(i)
        if not has:
            maximal_sizes[size] = maximal_sizes.get(size,0)+1
            if size not in wit:
                wit[size] = [list(p) for p in sorted(pts[i] for i in range(n) if (Sm>>i)&1)]
            return
        for i in exts:
            dfs(Sm | (1 << i), i, size + 1)
    t0 = time.time()
    dfs(0, -1, 0)
    return {'box': [a,b,c], 'points': n, 'forbidden_quads': nforb,
            'dfs_nodes': nodes[0], 'seconds': round(time.time()-t0,1),
            'maximal_sizes': {str(k):v for k,v in sorted(maximal_sizes.items())},
            's': min(maximal_sizes), 'capacity': max(maximal_sizes),
            'witnesses': {str(k):v for k,v in sorted(wit.items())}}

if __name__ == '__main__':
    a, b, c = map(int, sys.argv[1:4])
    res = maximal_census(a, b, c)
    out = f'/tmp/maximal_{a}_{b}_{c}.json'
    with open(out, 'w') as f:
        json.dump(res, f, indent=1)
    print(out, json.dumps({k:res[k] for k in ['points','forbidden_quads','dfs_nodes','maximal_sizes','s','capacity']}))
