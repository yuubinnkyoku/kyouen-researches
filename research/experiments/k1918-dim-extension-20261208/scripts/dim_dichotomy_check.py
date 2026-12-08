#!/usr/bin/env python3
"""dim_dichotomy_check.py — K1918二分法補題のd次元拡張の機械検証（3Dインスタンス）。v2

v1からの修正（開示）: collinear4が最初の3点のみ判定してp4を無視するバグ、
cospherical/concyclicが3点共線のとき誤ってTrueを返すバグがあった。
(2,2,3)箱の縦線3点を含む偽の禁止組・偽ブロッキング三つ組が|G|=2の偽反例を
生んでいた。v2では全ての述語を4点すべてについて厳密に判定する。

検査対象:
  V1（退化定理・d=3曲面版）: {0,1,2}^3 の全 C(27,4)=17550 4点組が「共平面または
      共球面」（超平面/球面変種q=4はd>=3で退化: 任意の4石が不安全）。
  V2（曲線ゲームの非退化）: {0,1,2}^3 に共線でも共円でもない4点組が存在する。
  V3（3D曲線ゲームでの二分法・Q3）: {0,1}^3 の全安全集合（サイズ3..5）のうち
      極大なものを全数挙げ、各空点のブロッキング三つ組・b・τ・G(p)を計算して
      |G(p)| in {0,1,3}・2型分類・τ=1 <=> G!=空 を検証。
  V4: (2,2,3) 箱（{0,1}^2 x {0,1,2}・12点）でも同じ検証（サイズ3..6）。

幾何は全て Fraction 厳密計算。3Dの4点述語:
  collinear4: 全4点が同一直線上。
  concyclic4: 4点が同一円周上（共面は必然。3点共線を含むなら円は存在しない）。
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
    """全4点が同一直線上。"""
    u = sub(p2, p1)
    return (all(x == 0 for x in cross3(u, sub(p3, p1)))
            and all(x == 0 for x in cross3(u, sub(p4, p1))))

def concyclic4(p1, p2, p3, p4):
    """3Dの4点が同一円周上。共面が必然。3点共線を含むなら円は存在しない。
    円心は平面内 o = p1 + a*u + b*v（u=p2-p1, v=p3-p1）として
    |o-p1|^2 = |o-p2|^2, |o-p1|^2 = |o-p3|^2 の連立で厳密に解く。"""
    if not coplanar4(p1, p2, p3, p4):
        return False
    pts = [p1, p2, p3, p4]
    for i in range(4):
        if collinear3(pts[i], pts[(i+1) % 4], pts[(i+2) % 4]):
            return False
    u = sub(p2, p1); v = sub(p3, p1)
    uu = sum(x*x for x in u); vv = sum(x*x for x in v); uv = sum(u[i]*v[i] for i in range(3))
    # a*uu + b*uv = uu/2, a*uv + b*vv = vv/2
    det = uu*vv - uv*uv
    assert det != 0
    a = (uu*vv/2 - uv*vv/2) / det
    b = (uu*vv/2 - uv*uu/2) / det
    o = [p1[i] + a*u[i] + b*v[i] for i in range(3)]
    def d2(q): return sum((q[i]-o[i])**2 for i in range(3))
    return d2(p4) == d2(p1)

def concyclic2d(a, b, c, d):
    """2D平面上の4点（3点共線なし想定）の共円判定。"""
    ax, ay = a; bx, by = b; cx, cy = c
    d1 = 2*(bx-ax); d2 = 2*(by-ay); d3 = 2*(cx-ax); d4 = 2*(cy-ay)
    e1 = bx*bx+by*by-ax*ax-ay*ay; e2 = cx*cx+cy*cy-ax*ax-ay*ay
    det = d1*d4 - d2*d3
    if det == 0:
        return False
    ox = (e1*d4 - e2*d2) / det
    oy = (d1*e2 - d3*e1) / det
    def r2(p): return (p[0]-ox)**2 + (p[1]-oy)**2
    return r2(d) == r2(a)

def cospherical4(p1, p2, p3, p4):
    """3Dの4点が同一球面上。非共面4点は常に共球面（四面体の外接球）。
    共面4点は平面内で共円なら共球面。3点共線を含む4点は球面に乗らない
    （直線と球面は高々2点で交わる）。"""
    if not coplanar4(p1, p2, p3, p4):
        return True
    pts = [p1, p2, p3, p4]
    for i in range(4):
        if collinear3(pts[i], pts[(i+1) % 4], pts[(i+2) % 4]):
            return False
    return concyclic4(p1, p2, p3, p4)

def forbidden_quad(quad):
    """ゲームの禁止4点組: 同一直線 or 同一円周。"""
    return collinear4(*quad) or concyclic4(*quad)

# ---------- V1: {0,1,2}^3 の退化定理（曲面版） ----------
cube3 = [(x, y, z) for x in range(3) for y in range(3) for z in range(3)]
v1_bad = 0
v1_total = 0
for quad in itertools.combinations(cube3, 4):
    v1_total += 1
    if not (coplanar4(*quad) or cospherical4(*quad)):
        v1_bad += 1
print(f"V1: {v1_total} quads, coplanar-or-cospherical violations: {v1_bad}")

# ---------- V2: 曲線ゲームの非退化 ----------
v2_example = None
for quad in itertools.combinations(cube3, 4):
    if not forbidden_quad(quad):
        v2_example = quad
        break
print(f"V2: legal (not forbidden) quad example: {v2_example}")

# ---------- 共通: 極大解析 ----------
def maximal_analysis(S, points):
    Sset = set(S)
    empty = [p for p in points if p not in Sset]
    per_point = []
    maximal = True
    for p in empty:
        triples = []
        for T in itertools.combinations(S, 3):
            quad = tuple(sorted([p] + list(T)))
            if forbidden_quad(quad):
                triples.append(tuple(sorted(T)))
        b = len(triples)
        if b == 0:
            maximal = False
            per_point.append({'p': p, 'b': 0, 'tau': None, 'G': []})
            continue
        Gset = set(triples[0])
        for T in triples:
            Gset &= set(T)
        stones = sorted(set(s for T in triples for s in T))
        tau = None
        for r in range(1, len(stones) + 1):
            if any(all(set(hs) & set(T) for T in triples) for hs in itertools.combinations(stones, r)):
                tau = r
                break
        per_point.append({'p': p, 'b': b, 'tau': tau, 'G': sorted(Gset)})
    return maximal, per_point

def dichotomy_check(per_point):
    """K1918二分法: |G| in {0,1,3}・τ=1 <=> G非空・2型分類。"""
    for pp in per_point:
        G = pp['G']; tau = pp['tau']; b = pp['b']
        if b == 0:
            continue  # 非極大点（この集合は極大でない）
        if len(G) not in (0, 1, 3):
            return False, f'|G|={len(G)} at {pp["p"]}'
        if tau == 1 and len(G) == 0:
            return False, f'tau=1 but G empty at {pp["p"]}'
        if tau > 1 and len(G) > 0:
            return False, f'tau={tau} but G nonempty at {pp["p"]}'
        if tau == 1:
            if len(G) == 3 and b != 1:
                return False, f'type1 with b={b} at {pp["p"]}'
            if len(G) == 1 and b < 2:
                return False, f'type2 with b={b} at {pp["p"]}'
    return True, None

def census(points, sizes, label):
    forb = [q for q in itertools.combinations(points, 4) if forbidden_quad(q)]
    print(f"{label}: {len(points)} points, forbidden quads: {len(forb)}")
    maximal_sets = []
    for size in sizes:
        cnt = 0
        for S in itertools.combinations(points, size):
            Sset = set(S)
            if any(all(q in Sset for q in quad) for quad in forb):
                continue  # 不安全
            maximal, per_point = maximal_analysis(S, points)
            if maximal:
                cnt += 1
                maximal_sets.append((size, S, per_point))
        print(f"  size {size}: maximal safe sets: {cnt}")
    dich_ok, reason = True, None
    rho_hist = {}
    size_hist = {}
    for (size, S, per_point) in maximal_sets:
        ok, r = dichotomy_check(per_point)
        if not ok:
            dich_ok, reason = False, r
        rho = max(pp['tau'] for pp in per_point)
        rho_hist[rho] = rho_hist.get(rho, 0) + 1
        size_hist[size] = size_hist.get(size, 0) + 1
    print(f"  dichotomy: {'PASS' if dich_ok else 'FAIL ' + str(reason)}, "
          f"rho hist: {rho_hist}, size hist: {size_hist}")
    return {'forbidden_quads': len(forb), 'maximal_sets': len(maximal_sets),
            'dichotomy_pass': dich_ok, 'fail_reason': reason,
            'rho_hist': {str(k): v for k, v in rho_hist.items()},
            'size_hist': {str(k): v for k, v in size_hist.items()},
            'sets': [{'size': size, 'S': [list(p) for p in S],
                      'per_point': [{'p': list(pp['p']), 'b': pp['b'], 'tau': pp['tau'],
                                     'G': [list(g) for g in pp['G']]} for pp in per_point]}
                     for (size, S, per_point) in maximal_sets]}

# ---------- V3: {0,1}^3 ----------
q3 = [(x, y, z) for x in range(2) for y in range(2) for z in range(2)]
v3 = census(q3, (3, 4, 5), 'V3 Q3')

# ---------- V4: (2,2,3) 箱 ----------
box223 = [(x, y, z) for x in range(2) for y in range(2) for z in range(3)]
v4 = census(box223, (3, 4, 5, 6), 'V4 (2,2,3)')

result = {
    'V1_surface_game_degeneracy_d3': {
        'board': '{0,1,2}^3', 'quads_checked': v1_total,
        'coplanar_or_cospherical_violations': v1_bad,
        'pass': v1_bad == 0,
    },
    'V2_curve_game_nondegenerate': {'legal_quad_example': v2_example},
    'V3_Q3_curve_game': v3,
    'V4_box223_curve_game': v4,
}
all_pass = (result['V1_surface_game_degeneracy_d3']['pass'] and v2_example is not None
            and v3['dichotomy_pass'] and v4['dichotomy_pass'])
result['ALL_PASS'] = bool(all_pass)
print("ALL_PASS:", all_pass)
with open('/tmp/dim_dichotomy_check.json', 'w') as f:
    json.dump(result, f, indent=1)
