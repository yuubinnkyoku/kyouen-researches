#!/usr/bin/env python3
"""gen_quads.py — dim_maximal_dfs.py と同一の禁止述語で (a,b,c) 箱の禁止4点組を
点インデックスのビットマスク列としてJSON出力する（Node側DPの入力用）。
点の順序は pts = [(x,y,z) for x in range(a) for y in range(b) for z in range(c)]。
"""
import itertools, json, sys
sys.path.insert(0, '/home/user/knowledge/kyouen-research/_s11c-20261209/scripts')
from dim_maximal_dfs import forbidden_quad

def gen(a, b, c):
    pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
    idx = {p: i for i, p in enumerate(pts)}
    quads = []
    for q in itertools.combinations(pts, 4):
        if forbidden_quad(*q):
            m = 0
            for p in q:
                m |= 1 << idx[p]
            quads.append(m)
    return {'box': [a, b, c], 'points': len(pts), 'forbidden_quads': len(quads),
            'quad_masks': quads}

if __name__ == '__main__':
    a, b, c = map(int, sys.argv[1:4])
    res = gen(a, b, c)
    out = f'/home/user/knowledge/kyouen-research/_s11c-20261209/output/quads_{a}_{b}_{c}.json'
    with open(out, 'w') as f:
        json.dump(res, f)
    print(out, 'quads=', res['forbidden_quads'])
