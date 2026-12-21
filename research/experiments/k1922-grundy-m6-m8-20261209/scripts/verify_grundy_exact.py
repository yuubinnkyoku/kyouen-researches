#!/usr/bin/env python3
"""verify_grundy_exact.py — Fraction厳密述語版。verify_grundy.py — Node(dimbox.js) が列挙した安全マスク族に対する独立検証。

V1: 安全マスク数が公表独立DFS節点数（dim_maximal_dfs.py は安全集合をちょうど
    1回ずつ訪問するので dfs_nodes == |安全族|）と一致。
V2: 直接安全検査（禁止組をすべて包含判定）— full または sample。
    (2,2,6) は全マスク、(2,2,7) はランダムサンプル+全ダウンワード検査。
V3: ダウンワード閉性（1点除去がすべてリスト内）。
V4: 極大ヒストグラムが公表値と一致。
V5: 独立Grundy mex DP（降順・ハッシュ集合）→ g(∅)・g_hist・max_g をNode出力と比較。
V6: 独立win/loss後向き帰納 → win(∅) ⟺ g(∅)≠0、全安全局面で win ⟺ g≠0。

述語呼び出しは列挙慣例（昇順ソート）に合わせる。concyclic4 は浮動小数点を
含み引数順依存のため、sorted 4点組で呼ぶのが公表値と同一の判定を与える
（quad全リストはFraction厳密述語と4箱すべて一致を別途確認済み）。

用法: python3 verify_grundy.py <box a b c> <safe.bin> <node_box.json> <published_maximal.json> <dfs_nodes> [--full]
"""
import json, random, struct, sys

a, b, c = map(int, sys.argv[1:4])
safe_bin, node_json, pub_json, dfs_nodes = sys.argv[4:8]
FULL = '--full' in sys.argv

import itertools
sys.path.insert(0, '/home/user/knowledge/kyouen-research/_s11c-20261209/scripts')
from check_quads_exact import forbidden_exact as forbidden_quad

pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
n = len(pts)
idx = {p: i for i, p in enumerate(pts)}
quads = []
for qq in itertools.combinations(pts, 4):
    if forbidden_quad(*qq):
        m = 0
        for p in qq: m |= 1 << idx[p]
        quads.append(m)
print(f'V0 predicate: n={n} quads={len(quads)}')

with open(safe_bin, 'rb') as f:
    raw = f.read()
masks = list(struct.unpack(f'<{len(raw)//4}I', raw))
print(f'V1 safe count: {len(masks)} expected(dfs_nodes)={dfs_nodes} ->', 'PASS' if len(masks) == int(dfs_nodes) else 'FAIL')

safe_set = set(masks)

# V2 direct safety
def is_safe(m):
    for qm in quads:
        if (qm & m) == qm: return False
    return True
if FULL:
    bad = sum(1 for m in masks if not is_safe(m))
    print(f'V2 direct safety (full {len(masks)}): bad={bad} ->', 'PASS' if bad == 0 else 'FAIL')
else:
    random.seed(20261209)
    sample = random.sample(masks, min(50000, len(masks)))
    bad = sum(1 for m in sample if not is_safe(m))
    print(f'V2 direct safety (sample {len(sample)}): bad={bad} ->', 'PASS' if bad == 0 else 'FAIL')

# V3 downward closure
bad3 = 0
for m in masks:
    mm = m
    while mm:
        b1 = mm & (-mm)
        if (m ^ b1) not in safe_set: bad3 += 1; break
        mm ^= b1
print(f'V3 downward closure: bad={bad3} ->', 'PASS' if bad3 == 0 else 'FAIL')

# V4 maximal histogram
pc = [bin(m).count('1') for m in masks]
hist = {}
maximal_sizes = {}
for m, s in zip(masks, pc):
    # maximal: no safe extension
    ext = False
    mm = (~m) & ((1 << n) - 1)
    while mm:
        b1 = mm & (-mm)
        if (m | b1) in safe_set: ext = True; break
        mm ^= b1
    if not ext:
        maximal_sizes[s] = maximal_sizes.get(s, 0) + 1
pub = json.load(open(pub_json))
pub_sizes = {int(k): v for k, v in pub['maximal_sizes'].items()}
print(f'V4 maximal hist: computed={maximal_sizes} published={pub_sizes} ->', 'PASS' if maximal_sizes == pub_sizes else 'FAIL')

# V5 independent Grundy mex DP (descending)
masks_desc = sorted(masks, reverse=True)
g = {}
ghist = {}
for m in masks_desc:
    seen = 0
    mm = (~m) & ((1 << n) - 1)
    while mm:
        b1 = mm & (-mm)
        cm = m | b1
        if cm in safe_set:
            seen |= 1 << g[cm]
        mm ^= b1
    v = 0
    while (seen >> v) & 1: v += 1
    g[m] = v
    ghist[v] = ghist.get(v, 0) + 1
node = json.load(open(node_json))
node_gh = {int(k): v for k, v in node['g_hist'].items()}
print(f'V5 grundy: g_empty={g[0]} node={node["g_empty"]} ->', 'PASS' if g[0] == node['g_empty'] else 'FAIL')
print(f'V5 g_hist match:', 'PASS' if ghist == node_gh else f'FAIL py={ghist} node={node_gh}')
print(f'V5 max_g: py={max(ghist)} node={node["max_g"]}')

# V6 win/loss backward induction
win = {}
for m in masks_desc:
    w = False
    mm = (~m) & ((1 << n) - 1)
    while mm:
        b1 = mm & (-mm)
        cm = m | b1
        if cm in safe_set and not win[cm]:
            w = True; break
        mm ^= b1
    win[m] = w
np_ok = sum(1 for m in masks if (win[m] != (g[m] != 0)))
print(f'V6 win/loss: win_empty={win[0]} (g_empty={g[0]}) NP-consistency bad={np_ok} ->',
      'PASS' if np_ok == 0 and (win[0] == (g[0] != 0)) else 'FAIL')
print('DONE')
