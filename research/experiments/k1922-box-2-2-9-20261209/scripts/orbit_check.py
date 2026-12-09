#!/usr/bin/env python3
# orbit_check.py — g1（単独局面Grundy）がbox等長変換群の軌道上で定数かを全箱で検査。
# 使用法: python3 orbit_check.py  (grundy_*.json を読む)
import itertools, json, glob, os

def box_isometries(dims):
    # dims = (a,b,c)。座標置換π（dimsを保つもの）× 各座標反転。
    a, b, c = dims
    out = []
    for pi in itertools.permutations(range(3)):
        if dims[pi[0]] != a or dims[pi[1]] != b or dims[pi[2]] != c:
            # πがboxを保つ条件: 系の長さが一致（軸の入れ替えは同長軸間のみ）
            d = [dims[pi[0]], dims[pi[1]], dims[pi[2]]]
            if d != [a, b, c]:
                continue
        for fl in range(8):
            def sig(p, pi=pi, fl=fl):
                q = [p[pi[0]], p[pi[1]], p[pi[2]]]
                return tuple((1 - q[i]) if (fl >> i) & 1 and dims[pi[i]] == 2 else
                             (dims[pi[i]] - 1 - q[i]) if (fl >> i) & 1 else q[i]
                             for i in range(3))
            out.append(sig)
    return out

def main():
    files = sorted(glob.glob('../output/grundy_*.json'))
    for f in files:
        d = json.load(open(f))
        a, b, c = d['box']
        n = d['n']
        pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
        assert len(pts) == n
        g1 = d['g_single']
        sigs = box_isometries((a, b, c))
        ok = True
        bad = []
        for sig in sigs:
            for i, p in enumerate(pts):
                q = sig(p)
                j = pts.index(q)
                if g1[i] != g1[j]:
                    ok = False
                    bad.append((p, q, g1[i], g1[j]))
        name = os.path.basename(f)
        print(f"{name}: n={n} uniform={d['g_single_uniform']} orbit_constant={ok}",
              ('' if ok else f' VIOLATIONS {bad[:3]}'))
    print('DONE')

main()
