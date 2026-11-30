---
id: K1473
title: "W(3,5) に 2-ovoid（52 点、全 156 直線とちょうど 2 点で交わる）を構成 — CIS(W(3,5)) = {0,2,3,4,6}"
kind: computation
status: computed
topics: [geometry, certificates, statistics]
aliases:
- 2-ovoid of W(3,5)
- constant-intersection spectrum of W(3,5)
- m-ovoids of W(3,5) beyond the hemisystem
relations:
- type: depends_on
  target: K1472
  note: 定値交差スペクトル CIS の定義と 2-設計の障害定理
- type: related
  target: K1471
  note: W(3,3) の m=2（一意な m-ovoid）と、奇 q で偶数 m がすべて存在するという事実の関係
- type: related
  target: K1470
  note: GQ の天井補題（|S| <= s(q^2+1)、等号は全直線がちょうど s 点）
artifacts:
- path: research/experiments/w35-2ovoid-20261201/independent_lit/LIT.md
  role: source
  note: Bamberg–Law–Penttila 2009 定理 5.1・系 5.2（奇 q の 2-ovoid）と CCE-M 2008 の整理
- path: research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json
  role: certificate
  note: 構成した 52 点 2-ovoid（点インデックスと直線交差ヒストグラム {2:156}）
- path: research/experiments/w35-2ovoid-20261201/output/w35_2ovoid_characterisation.json
  role: data
  note: 平面交差の 2 値性（7 が 52 面、12 が 104 面）と内部共線次数 6・誘導グラフ 52 頂点 156 辺
- path: research/experiments/cis-constant-intersection-20261201/scripts/cis_ranks.py
  role: solver
  note: W(3,5) 盤の構成と厳密 t 点交差ソルバ（単位伝播つき DFS）
- path: research/experiments/cis-constant-intersection-20261201/independent_gq/result.json
  role: certificate
  note: W(3,5) の rank 91・余階数 65 = 固有値 −6 の重複度、t=1 が空、t=2,3,4 に解あり
- path: research/experiments/w33-hemisystem-20261201/independent_q5/result.json
  role: certificate
  note: 78 点の 3-ovoid（各直線ちょうど 3 点）を MILP で構成した独立実装
scope: W(3,5) = GQ(5,5)（156 点、156 直線、各直線 6 点）の定値交差スペクトル。とくに m=2（52 点）と m=4（104 点）の存在。
evidence: 各直線とちょうど t 点で交わる集合を単位伝播つき深さ優先探索で列挙した。t=1 は 1,253 ノードで 0 解（W(3,5) に ovoid は無い）。t=2 は 375,389 ノードで解を 1 個見つけ、全 156 直線との交点数がすべて 2 であることを直接確認した（サイズ 52 = 2(q²+1)）。補集合はサイズ 104 で各直線とちょうど 4 点で交わるので 4-ovoid でもある。t=3 はサイズ 78 の 3-ovoid が既に MILP で構成済み（independent_q5）。よって CIS(W(3,5)) ⊇ {0,2,3,4,6} で、t=1,5 は空なので CIS = {0,2,3,4,6}。
---

# W(3,5) の 2-ovoid

## 結果

`W(3,5)`（156 点、156 直線、各直線 6 点）において、**52 点からなり全 156 直線と
ちょうど 2 点で交わる集合**を構成した（`output/w35_ovoid.json`）。

- サイズ: `52 = 2·(5²+1)`（天井 `m(q²+1)` の `m=2`）
- 直線交差のヒストグラム: `{2: 156}`（全直線がちょうど 2 点）
- 補集合はサイズ 104 で各直線とちょうど 4 点 → **4-ovoid** でもある
- 探索: 単位伝播つき DFS、375,389 ノード、約 114 秒

`t = 1`（サイズ 26 の ovoid）は 1,253 ノードで **0 解**、`t = 3`（サイズ 78）は
既に MILP で構成済み（`independent_q5`、各直線ちょうど 3 点）。したがって

```
CIS(W(3,5)) = {0, 2, 3, 4, 6}
```

（`t=5` は `t=1` の補集合なので空、`t=0,6` は自明。）

## 構造（2-intersection set として）

- **平面との交差は 2 値**: PG(3,5) の 156 平面（= 極性で点と双対）のうち
  52 平面が 7 点、104 平面が 12 点を含む（output/w35_2ovoid_characterisation.json）。
  合計は `52·31 = 1,612 = 52·7 + 104·12` で整合。
- 7 点を与える 52 平面はちょうど `p^⊥`（`p ∈ S`）で、`p ∈ S` のとき
  `|S ∩ p^⊥| = 1 + (q+1)(m−1) = 1 + 6·1 = 7`、`p ∉ S` のとき `m(q+1) = 12`。
  `q=3` の hemisystem（`m=2`）では同じ式が `{5, 8}` を与え、実測と一致する。
  つまり **2-ovoid は hemisystem とまったく同じ 2-intersection 構造を持つ**。
- `S` の各点は `S` 内にちょうど 6 個の共線相手を持つ（`q+1 = 6` 本の直線が
  それぞれ 1 個ずつ与える）。誘導共線グラフは 52 頂点 156 辺・三角形なし
  （辺数は `52·6/2`、直線 1 本が辺 1 本に対応）。

## 位置づけ（重要: 新発見ではない）

`W(3,q)` の `m`-ovoid（全直線とちょうど `m` 点で交わる点集合）は、本リポジトリの
CIS（K1472）の言語では `m ∈ CIS` と同じ。**この 52 点集合は新発見ではない。**

- `q` 偶数: `1 <= m <= q` のすべてが存在（Cossidente–Culbert–Ebert–Marino 2008。`m = q+1` は全体集合で自明）。
- **`q` 奇数: `m = 2` が存在し、したがってすべての偶数 `m` が存在する**
  （Bamberg–Law–Penttila, Combinatorica 29 (2009) 定理 5.1・系 5.2。楕円二次曲面 `O` と
  その極性となull極性の積による像 `O^{ρσ}` の和が `W(3,q)` の 2-ovoid になる）。
  系 5.2 は「`q` 奇数では `W(3,q)` が 2-ovoid に分割され、したがってすべての偶数 `m` の
  `m`-ovoid が存在する」と述べている。`q = 5` では 156 点が 3 個の互いに素な 52 点
  2-ovoid に分割される。
- 奇数 `m` のうち `(q+1)/2` 以外は、`m = 1` と `m = q`（ともに存在しない。Thas の ovoid
  非存在とその補集合）を除いて未解決（Bamberg–Law–Penttila 2009 の問い 9.3(a)）。

したがって本項の寄与は新しい存在定理ではなく、**(a) 機械可読の明示的な 52 点証明書**、
**(b) 構造不変量の確定**（平面交差が 2 値で `{7,12}`、各点の内部共線次数 6、
誘導グラフ 52 頂点 156 辺・三角形なし）、**(c) 双対側 2-cover の明示的検証**である。
系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」は次段の確認課題とする。

## 分類の進展: 2-ovoid は少なくとも 2 軌道ある

独立な構造解析（`independent_struct`）で次が分かった。

- 保存した 52 点集合の `Sp(4,5)` における集合的固定群の位数は **8**（射影で 4）で、
  軌道サイズは `25,920/8` ではなく **1,170,000**（`|Sp(4,5)| = 5^4·(5^2−1)·(5^4−1) = 9,360,000`、
  射影で 4,680,000）。つまり固定群は小さい。
- 5 点を固定した完全 DFS で **2,420 通りの完成**があり、そのうち 5 個の新しい 2-ovoid を検証。
  シンプレクティック同値性を全数探索で判定すると、**1 個は保存した 2-ovoid の軌道に入り、
  4 個は入らない**。非等価な例の固定群の位数は 12（軌道サイズ 780,000）。
  したがって **2-ovoid は少なくとも 2 個の `Sp(4,5)` 軌道を持つ**。
- 安価な識別不変量: 誘導共線グラフの共通隣接数の分布が
  `{0:684, 1:504, 2:138}`（保存したもの）対 `{0:720, 1:432, 2:174}`（別軌道）。
  直線交差のヒストグラムはどちらも `{2:156}` で区別できない。

## 周辺で分かったこと（前提の訂正を含む）

- `W(3,5)` の **spread は存在する**: 26 本の互いに交わらない直線で全 156 点を覆うものが
  **ちょうど 300 個**（全数）。「奇 `q` の `W(3,q)` には spread が無い」は誤りで、
  存在しないのは **ovoid**（`m=1`）の方である。
- `W(3,5)` は **GQ(2,4) 部分四角形を持たない**（27 点・45 本の 3 点直線という必要条件を
  MILP で解くと infeasible。order (4,2) も infeasible、(5,5) は feasible なので模型は非空）。
- `F_5^4` の 2 次元部分空間は 806 個で、156 個が等方（直線）、650 個が非等方。
  **非等方 2-空間は 6 点**を持つ（`q+1`）。2-ovoid との交差は
  `{0:88, 1:168, 2:138, 3:168, 4:88}` で一定でない。
- `CIS(W(3,5)) = {0,2,3,4,6}` は独立実装（MILP と完全 DFS）でも再確認された（`m=1,5` のみ空）。

## 限界

- `t = 3` の全数（何個の 3-ovoid があるか）は未確定（探索は下限のみ）。
- `m = 2` の全数・軌道分解は未計算。
- BLP 2009 の系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」の明示的確認は未了。
