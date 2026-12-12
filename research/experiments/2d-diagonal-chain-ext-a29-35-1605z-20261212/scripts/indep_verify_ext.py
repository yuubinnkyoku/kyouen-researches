#!/usr/bin/env python3
# indep_verify_ext.py — 2d-diagonal-chain-ext-a29-35-1605z キットの独立検証スクリプト。
# 第3系統の述語（Fraction 外接円・出版 ablib.js の Ptolemy/有理外接円とも
# verify_witness.py の 4x4 行列式ともコード共有ゼロ）で連鎖証人 a=29..35 を検証し、
# 連鎖連続性（各証人−1点が直前証人の dihedral 8×平行移動像）とタイトボックス表
# を再計算する。
import json
from fractions import Fraction
from itertools import combinations

def collinear3(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) == 0

def on_circle(p, q, r, s):
    ax, ay = p; bx, by = q; cx, cy = r
    d = 2 * (ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
    if d == 0: return None
    ux = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by))
    uy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax))
    ccx, ccy = Fraction(ux, d), Fraction(uy, d)
    return (ccx-s[0])**2 + (ccy-s[1])**2 == (ccx-ax)**2 + (ccy-ay)**2

def forbidden4(p, q, r, s):
    pts = [p, q, r, s]
    for tri in combinations(range(4), 3):
        a, b, c = (pts[i] for i in tri)
        if not collinear3(a, b, c):
            fourth = [pts[i] for i in range(4) if i not in tri][0]
            return on_circle(a, b, c, fourth)
    return True

def dihedral_all(pts, n):
    out = []
    for d in range(8):
        t = []
        for (x, y) in pts:
            u, v = x, y
            if d & 1: u, v = v, u
            if d & 2: u = (n-1) - u
            if d & 4: v = (n-1) - v
            t.append((u, v))
        out.append(t)
    return out

def is_translated_image(small, big):
    big_set = set(big)
    first = small[0]
    for b in big:
        dx, dy = b[0] - first[0], b[1] - first[1]
        if all((p[0]+dx, p[1]+dy) in big_set for p in small):
            return True
    return False

def tight_bbox(pts, A):
    best = None
    for tp in dihedral_all(pts, A):
        xs = [p[0] for p in tp]; ys = [p[1] for p in tp]
        w, h = max(xs)-min(xs)+1, max(ys)-min(ys)+1
        if best is None or w*h < best[0]*best[1] or (w*h == best[0]*best[1] and (w, h) < best):
            best = (w, h)
    return best

def main():
    prev = None
    total_bad = 0
    for A in range(29, 36):
        doc = json.load(open(f'output/extdiag_{A}x{A}_{A+7}.json'))
        w = doc['witness']; T = doc['T']
        assert len(w) == T == A + 7, f'a={A}: T mismatch'
        assert len(set(w)) == T, f'a={A}: duplicates'
        pts = []
        for idx in w:
            x, y = divmod(int(idx), A)
            assert 0 <= x < A and 0 <= y < A, f'a={A}: idx {idx} off board'
            pts.append((x, y))
        bad = sum(1 for quad in combinations(range(T), 4) if forbidden4(*(pts[i] for i in quad)))
        total_bad += bad
        cont = None
        if prev is not None:
            cont = False
            for drop in range(len(pts)):
                rest = pts[:drop] + pts[drop+1:]
                for dform in dihedral_all(prev, A-1):
                    if is_translated_image(dform, rest):
                        cont = True; break
                if cont: break
        print(f'a={A}: T={T} forbiddenQuads={bad} verdict={"WITNESS-OK" if bad==0 else "INVALID"}'
              + (f' chainContinuity={cont}' if cont is not None else '')
              + f' tightBbox={tight_bbox(pts, A)}')
        prev = pts
    print(f'INDEP_EXT Verify: witnesses=7 forbiddenTotal={total_bad}')

if __name__ == '__main__':
    main()
