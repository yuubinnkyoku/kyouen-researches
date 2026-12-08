#!/usr/bin/env python3
"""dim_grundy_census2.py — 3D曲線q=4ゲームの全局面センサス v2（DP版）。

対象: Q3={0,1}^3・(2,2,3)箱・(2,2,4)箱（16点・2^16=65536 mask全列挙）。
v1（dim_grundy_census.py）のDFS到達可能性によるmaxext計算を
「安全集合は下に閉じている」性質を使ったDPに置き換え:
  maxext(S) = |S| (S極大) / max_{安全な子S+p} maxext(S+p)
（サイズ降順に処理）。Q3・(2,2,3)でv1の出版値と一致することを検証（第三実装）。

さらに各極大安全集合についてK1918二分法の全点解析（b・τ・G・ρ）を行う:
  b(p) = S内のブロッキング三つ組数（p+T が禁止4点組）
  G(p) = 全ブロッキング三つ組の共通石
  τ(p) = ブロッキング三つ組族の最小 hitting set サイズ
  ρ(S) = max_{空点p} τ(p)
  二分法検証: |G|∈{0,1,3}・τ=1⟺G≠∅・2型分類
"""
import json
import itertools
from fractions import Fraction

def cross3(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def sub(a, b):
    return [a[i]-b[i] for i in range(3)]
def det3(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))
def coplanar4(p1, p2, p3, p4):
    return det3(sub(p2, p1), sub(p3, p1), sub(p4, p1)) == 0
def collinear3(p1, p2, p3):
    return all(x == 0 for x in cross3(sub(p2, p1), sub(p3, p1)))
def collinear4(p1, p2, p3, p4):
    u = sub(p2, p1)
    return (all(x == 0 for x in cross3(u, sub(p3, p1)))
            and all(x == 0 for x in cross3(u, sub(p4, p1))))
def concyclic4(p1, p2, p3, p4):
    if not coplanar4(p1, p2, p3, p4):
        return False
    pts = [p1, p2, p3, p4]
    for i in range(4):
        if collinear3(pts[i], pts[(i+1) % 4], pts[(i+2) % 4]):
            return False
    u = sub(p2, p1); v = sub(p3, p1)
    uu = sum(x*x for x in u); vv = sum(x*x for x in v); uv = sum(u[i]*v[i] for i in range(3))
    det = uu*vv - uv*uv
    a = (uu*vv/2 - uv*vv/2) / det
    b = (uu*vv/2 - uv*uu/2) / det
    o = [p1[i] + a*u[i] + b*v[i] for i in range(3)]
    def d2(q): return sum((q[i]-o[i])**2 for i in range(3))
    return d2(p4) == d2(p1)
def forbidden_quad(p1, p2, p3, p4):
    return collinear4(p1, p2, p3, p4) or concyclic4(p1, p2, p3, p4)

def census(points, label):
    n = len(points)
    idx = {p: i for i, p in enumerate(points)}
    forb_sets = set()
    forb_masks = []
    for q in itertools.combinations(points, 4):
        if forbidden_quad(*q):
            forb_sets.add(frozenset(q))
            m = 0
            for p in q: m |= 1 << idx[p]
            forb_masks.append(m)
    N = 1 << n
    safe = [False]*N
    for mask in range(N):
        ok = True
        for fm in forb_masks:
            if (mask & fm) == fm:
                ok = False; break
        safe[mask] = ok
    safe_pos = [m for m in range(N) if safe[m]]
    # 子（安全な1点追加）: サイズ降順DPのために先に全childリスト
    children = {}
    maximal = []
    for mask in safe_pos:
        moves = []
        for i in range(n):
            if not (mask >> i) & 1 and safe[mask | (1 << i)]:
                moves.append(mask | (1 << i))
        children[mask] = moves
        if not moves:
            maximal.append(mask)
    # Grundy + maxext/minext: サイズ降順
    g = {}
    maxext = {}
    minext = {}
    for mask in sorted(safe_pos, key=lambda m: bin(m).count('1'), reverse=True):
        moves = children[mask]
        s = bin(mask).count('1')
        if not moves:
            g[mask] = 0
            maxext[mask] = s
            minext[mask] = s
        else:
            gvals = {g[nm] for nm in moves}
            mex = 0
            while mex in gvals: mex += 1
            g[mask] = mex
            maxext[mask] = max(maxext[nm] for nm in moves)
            minext[mask] = min(minext[nm] for nm in moves)
    # 集計
    g_hist = {}
    for m in safe_pos:
        g_hist[g[m]] = g_hist.get(g[m], 0) + 1
    parity_ok = parity_bad = same = mixed = 0
    for m in safe_pos:
        s = bin(m).count('1')
        if g[m] == (maxext[m] - s) % 2: parity_ok += 1
        else: parity_bad += 1
        if maxext[m] == minext[m]: same += 1
        else: mixed += 1
    # 極大集合の二分法解析
    def guard_analysis(mask):
        S = frozenset(points[i] for i in range(n) if (mask >> i) & 1)
        empty = [p for p in points if p not in S]
        per = []
        for p in empty:
            triples = []
            for T in itertools.combinations(sorted(S), 3):
                if frozenset((p,)+T) in forb_sets:
                    triples.append(T)
            b = len(triples)
            if b == 0:
                per.append({'p': list(p), 'b': 0, 'tau': None, 'G': []})
                continue
            Gset = set(triples[0])
            for T in triples: Gset &= set(T)
            stones = sorted(set(s for T in triples for s in T))
            tau = None
            for r in range(1, len(stones)+1):
                if any(all(set(hs) & set(T) for T in triples)
                       for hs in itertools.combinations(stones, r)):
                    tau = r; break
            per.append({'p': list(p), 'b': b, 'tau': tau, 'G': sorted(Gset)})
        return per
    dich_ok = True
    dich_fail = None
    rho_hist = {}
    size_hist = {}
    gsize_hist = {}
    for mask in maximal:
        per = guard_analysis(mask)
        for pp in per:
            if pp['b'] == 0: continue
            G = pp['G']; tau = pp['tau']; b = pp['b']
            if len(G) not in (0, 1, 3):
                dich_ok = False; dich_fail = f"|G|={len(G)}"
            if tau == 1 and len(G) == 0:
                dich_ok = False; dich_fail = "tau=1,G=empty"
            if tau is not None and tau > 1 and len(G) > 0:
                dich_ok = False; dich_fail = f"tau={tau},G nonempty"
        rho = max(pp['tau'] for pp in per if pp['tau'] is not None)
        rho_hist[rho] = rho_hist.get(rho, 0) + 1
        s = bin(mask).count('1')
        size_hist[s] = size_hist.get(s, 0) + 1
        gsize_hist.setdefault(s, {})[g[mask]] = gsize_hist.setdefault(s, {}).get(g[mask], 0) + 1
    return {
        'points': n, 'forbidden_quads': len(forb_masks),
        'safe_positions': len(safe_pos),
        'maximal_positions': len(maximal),
        'maximal_sizes': {str(k): v for k, v in sorted(size_hist.items())},
        'capacity': max(bin(m).count('1') for m in safe_pos),
        'g_empty': g[0],
        'g_hist': {str(k): v for k, v in sorted(g_hist.items())},
        'parity_formula': {'ok': parity_ok, 'bad': parity_bad},
        'extension_uniqueness': {'all_ext_same_size': same, 'mixed_ext_sizes': mixed},
        'dichotomy_pass': dich_ok, 'dichotomy_fail': dich_fail,
        'rho_hist': {str(k): v for k, v in sorted(rho_hist.items())},
        'maximal_g_hist': {str(k): {str(gg): c for gg, c in sorted(d.items())}
                           for k, d in sorted(gsize_hist.items())},
    }

boards = {
    'Q3': [(x, y, z) for x in range(2) for y in range(2) for z in range(2)],
    'box_2_2_3': [(x, y, z) for x in range(2) for y in range(2) for z in range(3)],
    'box_2_2_4': [(x, y, z) for x in range(2) for y in range(2) for z in range(4)],
}
out = {}
for name, pts in boards.items():
    r = census(pts, name)
    out[name] = r
    print(name, json.dumps(r))
with open('/tmp/dim_grundy_census2.json', 'w') as f:
    json.dump(out, f, indent=1)
print('DONE')
