#!/usr/bin/env python3
"""verify_grundy_array.py — メモリ効率版の独立Grundy検証（V1-V6）。

verify_grundy.py は safe_set=set(masks) と g=dict で6M級の箱でOOMする
（2026-12-09の(2,2,8)/(2,4,4)でkill確認）。本版は array('I') + bisect
（C実装・追加メモリほぼゼロ）で同じ検証をする:
  V1: bin節点数==期待値  V2: サンプル直接安全（Fraction厳密述語）
  V3: 下方閉性（全1点除去が族内）  V4: 極大ヒストグラム==公表値
  V5: 独立mex DP（降順・bisect探索）→ g(∅)・g_hist・max_gをNode出力と比較
  V6: 独立win/loss帰納 → win(∅)⟺g(∅)≠0・全局面でNP整合
述語はcheck_quads_exact.forbidden_exact（Fraction厳密）。

用法: python3 -u verify_grundy_array.py <a> <b> <c> <safe.bin> <node_g.json> <pub_dfs.json> <dfs_nodes> [sample_n]
"""
import array, bisect, itertools, json, struct, sys, random
sys.path.insert(0, '/home/user/knowledge/kyouen-research/_s11c-20261209/scripts')
from check_quads_exact import forbidden_exact

a, b, c = map(int, sys.argv[1:4])
safe_bin, node_json, pub_json = sys.argv[4:7]
dfs_nodes = int(sys.argv[7])
sample_n = int(sys.argv[8]) if len(sys.argv) > 8 else 50000

pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
n = len(pts)
idx = {p: i for i, p in enumerate(pts)}
quads = []
for qq in itertools.combinations(pts, 4):
    if forbidden_exact(*qq):
        m = 0
        for p in qq: m |= 1 << idx[p]
        quads.append(m)
print(f'V0 predicate: n={n} quads={len(quads)}')

with open(safe_bin, 'rb') as f:
    raw = f.read()
M = array.array('I')
M.frombytes(raw)
print(f'V1 safe count: {len(M)} expected={dfs_nodes} ->', 'PASS' if len(M) == dfs_nodes else 'FAIL')
assert list(M) == sorted(M), 'bin not sorted'
full = (1 << n) - 1

# V2 sample direct safety
random.seed(20261209)
sample = random.sample(range(len(M)), min(sample_n, len(M)))
bad = 0
for i in sample:
    m = M[i]
    for qm in quads:
        if (qm & m) == qm: bad += 1; break
print(f'V2 direct safety (sample {len(sample)}): bad={bad} ->', 'PASS' if bad == 0 else 'FAIL')

# V3 downward closure (full)
bad3 = 0
for i in range(len(M)):
    m = M[i]
    mm = m
    while mm:
        b1 = mm & (-mm)
        child = m ^ b1
        j = bisect.bisect_left(M, child)
        if not (j < len(M) and M[j] == child):
            bad3 += 1; break
        mm ^= b1
print(f'V3 downward closure: bad={bad3} ->', 'PASS' if bad3 == 0 else 'FAIL')

# V4 maximal histogram
maximal_sizes = {}
ext_cache = {}
for i in range(len(M)):
    m = M[i]
    mm = full & ~m
    ext = False
    while mm:
        b1 = mm & (-mm)
        child = m | b1
        j = bisect.bisect_left(M, child)
        if j < len(M) and M[j] == child:
            ext = True; break
        mm ^= b1
    if not ext:
        s = bin(m).count('1')
        maximal_sizes[s] = maximal_sizes.get(s, 0) + 1
pub = json.load(open(pub_json))
pub_sizes = {int(k): v for k, v in pub['maximal_sizes'].items()}
print(f'V4 maximal hist: computed={maximal_sizes} published={pub_sizes} ->', 'PASS' if maximal_sizes == pub_sizes else 'FAIL')

# V5 independent mex DP (descending, bisect)
G = array.array('B', bytes(len(M)))
ghist = {}
for i in range(len(M) - 1, -1, -1):
    m = M[i]
    mm = full & ~m
    seen = 0
    while mm:
        b1 = mm & (-mm)
        child = m | b1
        j = bisect.bisect_left(M, child)
        if j < len(M) and M[j] == child:
            seen |= 1 << G[j]
        mm ^= b1
    v = 0
    while (seen >> v) & 1: v += 1
    G[i] = v
    ghist[v] = ghist.get(v, 0) + 1
node = json.load(open(node_json))
node_gh = {int(k): v for k, v in node['g_hist'].items()}
print(f'V5 grundy: g_empty={G[bisect.bisect_left(M, 0)]} node={node["g_empty"]} ->', 'PASS' if G[bisect.bisect_left(M, 0)] == node['g_empty'] else 'FAIL')
print(f'V5 g_hist match:', 'PASS' if ghist == node_gh else f'FAIL py={ghist} node={node_gh}')
print(f'V5 max_g: py={max(ghist)} node={node["max_g"]}')

# V6 win/loss backward induction
W = array.array('B', bytes(len(M)))
for i in range(len(M) - 1, -1, -1):
    m = M[i]
    mm = full & ~m
    w = 0
    while mm:
        b1 = mm & (-mm)
        child = m | b1
        j = bisect.bisect_left(M, child)
        if j < len(M) and M[j] == child and not W[j]:
            w = 1; break
        mm ^= b1
    W[i] = w
np_ok = sum(1 for i in range(len(M)) if W[i] != (G[i] != 0))
win_empty = W[bisect.bisect_left(M, 0)]
g_empty = G[bisect.bisect_left(M, 0)]
print(f'V6 win/loss: win_empty={bool(win_empty)} (g_empty={g_empty}) NP-consistency bad={np_ok} ->',
      'PASS' if np_ok == 0 and (win_empty == (g_empty != 0)) else 'FAIL')
print('DONE')
