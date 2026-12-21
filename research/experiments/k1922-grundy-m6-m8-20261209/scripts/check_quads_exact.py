#!/usr/bin/env python3
"""check_quads_exact.py — gen_quads.py（dim_maximal_dfs.py の浮動小数点含み述語・
昇順ソート引数慣例）が出力した禁止4点組リストを、Fraction厳密な共円述語と
全点組で比較する。

背景: dim_maximal_dfs.py の concyclic4 は円心計算に浮動小数点除算を含み、
引数順によって境界ケースの判定が変わる（順序依存）。列挙は combinations(pts,4)
（昇順）で呼ぶため慣例は固定だが、慣例判定が数学的に正しいことは別途検証が要る。
本スクリプトは各箱の全 C(n,4) 組を両述語で判定し、マスク集合が完全一致する
ことを確認する。

用法: python3 check_quads_exact.py <box a b c> [<box> ...]
"""
import itertools, sys
from fractions import Fraction

def cross3(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def sub(a, b): return [a[i]-b[i] for i in range(3)]
def det3(a, b, c): return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))
def collinear3(p1, p2, p3): return all(x == 0 for x in cross3(sub(p2, p1), sub(p3, p1)))
def collinear4(p1, p2, p3, p4):
    u = sub(p2, p1)
    return all(x == 0 for x in cross3(u, sub(p3, p1))) and all(x == 0 for x in cross3(u, sub(p4, p1)))
def concyclic4_exact(p1, p2, p3, p4):
    if det3(sub(p2, p1), sub(p3, p1), sub(p4, p1)) != 0: return False
    pts = [p1, p2, p3, p4]
    for i in range(4):
        if collinear3(pts[i], pts[(i+1) % 4], pts[(i+2) % 4]): return False
    u = sub(p2, p1); v = sub(p3, p1)
    uu = sum(x*x for x in u); vv = sum(x*x for x in v); uv = sum(u[i]*v[i] for i in range(3))
    det = uu*vv - uv*uv
    a = Fraction(uu*vv - uv*vv, 2*det); b = Fraction(uu*vv - uv*uu, 2*det)
    o = [Fraction(p1[i]) + a*u[i] + b*v[i] for i in range(3)]
    def d2(q): return sum((Fraction(q[i]) - o[i])**2 for i in range(3))
    return d2(p4) == d2(p1)
def forbidden_exact(p1, p2, p3, p4): return collinear4(p1, p2, p3, p4) or concyclic4_exact(p1, p2, p3, p4)

sys.path.insert(0, '/home/user/knowledge/kyouen-research/_s11c-20261209/scripts')
from dim_maximal_dfs import forbidden_quad

def main():
    args = sys.argv[1:]
    anybad = False
    if len(args) % 3 != 0: sys.exit('expected boxes as flat triples: a b c ...')
    for i in range(0, len(args), 3):
        a, b, c = map(int, args[i:i+3])
        pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
        idx = {p: i for i, p in enumerate(pts)}
        floatm = set(); exactm = set()
        for qq in itertools.combinations(pts, 4):
            m = 0
            for p in qq: m |= 1 << idx[p]
            if forbidden_quad(*qq):
                floatm.add(m)
            if forbidden_exact(*qq):
                exactm.add(m)
        same = floatm == exactm
        print(f'({a},{b},{c}): float-convention={len(floatm)} Fraction-exact={len(exactm)} identical={same}')
        if not same:
            anybad = True
            print('  float-only:', sorted(floatm - exactm)[:5])
            print('  exact-only:', sorted(exactm - floatm)[:5])
    print('ALL IDENTICAL' if not anybad else 'DIFFERENCES FOUND')
    sys.exit(1 if anybad else 0)

if __name__ == '__main__':
    main()
