#!/usr/bin/env python3
"""dim_grundy_census.py — 3D曲線q=4ゲームの全安全局面Grundyセンサス（Q3・(2,2,3)）。

ゲーム規約（K0024/K0303と同一）: 交互に空点へ石を置き、配置が安全
（禁止4点組なし）である限り着手可能。置けなくなった方の負け（normal play）。
g(S) = mex{ g(S+p) : p空点かつS+p安全 }。極大安全集合は g=0。

Q3 = {0,1}^3（8点・禁止組12・容量5）、(2,2,3)箱（12点・禁止組33・容量6）。
K1921の極大センサス（サイズ別個数・ρ）と突き合わせて:
  - g(∅)（空盤のGrundy値・先手勝敗）
  - パリティパターン g(S) = (maxext(S) − |S|) mod 2 の成立/不成立
    （maxext(S) = Sを含む極大安全集合の最大サイズ。
     2D固定幅の安定化定理（K0024）は全極大が同一サイズになる十分長い盤で
     パリティパターンを保証する。Q3は極大サイズ4/5の混在で不成立予想）
  - 各Sについて「Sを含む全極大拡大のサイズが同一パリティ」かどうかの集計
"""
import json
import itertools
from fractions import Fraction

def cross3(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def sub(a, b):
    return [a[i]-b[i] for i in range(3)]
def det3(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))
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

def grundy_census(points):
    n = len(points)
    forb = [q for q in itertools.combinations(range(n), 4) if forbidden_quad(*(points[i] for i in q))]
    forb_masks = []
    for q in forb:
        m = 0
        for i in q: m |= 1 << i
        forb_masks.append(m)
    # 安全判定
    def safe(mask):
        return all((mask & fm) != fm for fm in forb_masks)
    # 全安全局面
    safe_pos = [mask for mask in range(1 << n) if safe(mask)]
    # g値: サイズ降順に計算
    g = {}
    children = {}
    for mask in sorted(safe_pos, key=lambda m: bin(m).count('1'), reverse=True):
        moves = []
        for i in range(n):
            if not (mask >> i) & 1:
                nm = mask | (1 << i)
                if safe(nm):
                    moves.append(nm)
        if not moves:
            g[mask] = 0
        else:
            gvals = {g[nm] for nm in moves}
            mex = 0
            while mex in gvals: mex += 1
            g[mask] = mex
        children[mask] = moves
    # 極大判定と maxext
    maximal = {mask for mask in safe_pos if not children[mask]}
    maxext = {}
    minext = {}
    for mask in safe_pos:
        # Sを含む極大への拡大: DFS
        exts = []
        def dfs(m):
            if not children[m]:
                exts.append(bin(m).count('1'))
                return
            for nm in children[m]:
                dfs(nm)
        # 小さい盤なので全列挙可能だが重複が多い — memo化された到達可能極大集合で処理
        reach = set()
        stack = [mask]
        while stack:
            m = stack.pop()
            if not children[m]:
                reach.add(m)
            else:
                stack.extend(children[m])
        sizes = [bin(m).count('1') for m in reach]
        maxext[mask] = max(sizes)
        minext[mask] = min(sizes)
    # パリティパターン検査: g(S) = (maxext(S) − |S|) mod 2 ?
    parity_ok = 0
    parity_bad = 0
    # 全極大拡大が同一サイズ（=同一パリティ）か
    same_size_ext = 0
    mixed_parity_ext = 0
    for mask in safe_pos:
        s = bin(mask).count('1')
        if g[mask] == (maxext[mask] - s) % 2:
            parity_ok += 1
        else:
            parity_bad += 1
        if maxext[mask] == minext[mask]:
            same_size_ext += 1
        else:
            mixed_parity_ext += 1
    return {
        'points': n,
        'forbidden_quads': len(forb),
        'safe_positions': len(safe_pos),
        'maximal_positions': len(maximal),
        'maximal_sizes': {str(k): sum(1 for m in maximal if bin(m).count('1') == k)
                          for k in sorted({bin(m).count('1') for m in maximal})},
        'g_empty': g[0],
        'g_hist': {str(v): sum(1 for m in safe_pos if g[m] == v)
                   for v in sorted(set(g.values()))},
        'parity_formula_g_equals_maxext_parity': {'ok': parity_ok, 'bad': parity_bad},
        'extension_uniqueness': {'all_ext_same_size': same_size_ext,
                                 'mixed_ext_sizes': mixed_parity_ext},
        'capacity': max(bin(m).count('1') for m in safe_pos),
    }

q3 = [(x, y, z) for x in range(2) for y in range(2) for z in range(2)]
box223 = [(x, y, z) for x in range(2) for y in range(2) for z in range(3)]

r_q3 = grundy_census(q3)
print('Q3:', json.dumps(r_q3, indent=1))
r_223 = grundy_census(box223)
print('(2,2,3):', json.dumps(r_223, indent=1))

result = {'Q3': r_q3, 'box_2_2_3': r_223,
          'convention': 'normal play: alternate placing stones keeping safety; player unable to move loses; g=mex over safe extensions; maximal safe positions have g=0'}
with open('/tmp/dim_grundy_census.json', 'w') as f:
    json.dump(result, f, indent=1)
print('DONE')
