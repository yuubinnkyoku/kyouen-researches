---
id: K3005
title: "Frobenius 分割の細分順序 = 360 の約数束: 24 個の gcd(d,360) 型分割 P_e (36 F2 軌道の分割) について、**P_d が P_e を細分する ⇔ d | e** が全 24×24 ペアで成立。24 型は 360=2³·3²·5 の約数束に同型な poset をなす: 階数 = Ω(d) (素因子の総指数)、階層サイズ **1,3,5,6,5,3,1**、**被覆関係 46 本** (すべて比 2,3,5 の素数倍)、最細 d=1 (18 ブロック)・最粗 d=360 (1 ブロック)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Frobenius partition refinement poset is isomorphic to the divisor lattice of 360"
- "P_d refines P_e iff d divides e (24 gcd types, 576 pairs)"
- "24 partition types: rank Omega(d), level sizes 1,3,5,6,5,3,1, 46 covers"
relations:
- type: extends
  target: K3003
  note: "gcd(d,360) で決まる 24 個の分割型の間の細分順序が 360 の約数束であることを示す"
- type: related
  target: K3004
  note: "d=72,90,120,180,360 の 5 型 (K3004) も含めた 24 型全体の poset"
- type: related
  target: K2977
  note: "64 体タワーの same-partition groups (19 型) はこの 24 型 poset の d=1..64 部分"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tower_refinement_poset.py
  role: solver
  note: "24 約数ごとに P_d (36 軌道の行き先クラスによる分割) を作り、細分関係 576 ペア・被覆 46・階数 Ω・階層サイズを計算: output/tower_refinement_poset.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tower_refinement_poset.json
  role: data
  note: "n_types 24, block_count_by_d, rank_by_d, level_sizes, n_covers 46, covers, refinement_matrix (24 行), checks 11 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tower_refinement_poset.log
  role: log
  note: "実行ログ: blocks, level sizes, covers 46, mismatches 0, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "REFINEMENT/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_tower_refinement_poset.json
  role: verifier
  note: "subagent verifyrefinement の独立検証: 49 チェック全通過, 576 ペア・46 被覆・階数・block 数すべて一致"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_tower_refinement_poset.py
  role: verifier
  note: "subagent の独立検証スクリプト (W(E6) 51840 を再列挙し 24 約数の literal g^d から再計算)"
---

## 設定

K3003: 36 の F2 軌道に対する Frobenius 分割 (行き先 W(E6) クラスで分類) は gcd(d,360) のみで
決まり、360 の 24 約数が 24 個の相異なる分割 P_e を与える。
K3004 で 24 型がすべて実現 (d=1..64 の 19 + d=72,90,120,180,360 の 5)。

**細分順序**: P_d が P_e を細分する (P_d refines P_e) ⇔ P_d の各ブロックが P_e の 1 ブロックに含まれる。

## 結果 (tower_refinement_poset.py)

- **P_d refines P_e ⇔ d | e** が全 24×24 = 576 ペアで成立 (不一致 0)。
  - d | e ⇒ 写像 M[e] は M[d] を経由 (P_d のブロック内で行き先が一意) → P_d は P_e より細かい。
- 24 型は **360 = 2³·3²·5 の約数束** に同型:
  - 階数 = **Ω(d)** (素因子の総指数、0..6)。
  - 階層サイズ **1, 3, 5, 6, 5, 3, 1** (対称)。
  - **被覆関係 46 本** (すべて e/d ∈ {2,3,5})。360 の約数束の辺数 18+16+12 = 46 と一致。
- 端: **d=1 が最細 (18 ブロック)**、**d=360 が最粗 (1 ブロック)**、一意。
- 分割のブロック数 (24 型):
  1:18, 2:10, 3:12, 4:7, 5:17, 6:6, 8:6, 9:11, 10:9, 12:4, 15:10, 18:5,
  20:6, 24:3, 30:5, 36:3, 40:5, 45:9, 60:3, 72:2, 90:4, 120:2, 180:2, 360:1。
- 下位の分割は上位より真に粗い (d | e, d<e ⇒ ブロック数が strictly 減少)。
- 64 体タワーの same-partition groups (19 型) は、この 24 型 poset の d=1..64 部分集合
  (K3003 の gcd クラス) に対応する。

## 検証

- ゲート `REFINEMENT/*` 2 個、テスト RefinementPosetTests 2 個; checks 11 個 all True。
- 独立検証 (subagent verifyrefinement; verify_tower_refinement_poset.json): **49 チェック全通過, agree**。
  W(E6) 51840 を再列挙し literal g^d で 24 分割を再計算 (class_power_map 不使用)。
  576 ペア (真 180 = 反射 24 + 比較可能 156)・46 被覆・階数 (最長鎖)・block 数・端を
  すべて独立一致; 24 分割は外に相異、写像 d↦P_d は単射で順序反射 → 約数束同型が正当化される。
  ※ 検証側の指摘: 旧版の `rank_is_omega_d` は `omega(d)==omega(d)` の恒真チェックだった
   → 最長鎖による順序階数に修正 (rank は Ω(d) と一致)。被覆の「比⇒被覆」だけでなく逆も確認。
  ※ block 数は単射でない (d=6,8 は共に 6 など) が、順序は実際の分割で決まる。

## 限界

- 分割は「36 の F2 軌道を行き先 W(E6) クラスで分類」したもの (タワーの Frobenius 分割)。
- 24 型は gcd 型に対応 (d そのものではなく gcd(d,360))。d=1..64 の 19 型は gcd クラスで代表。
- この poset の同型は有限計算 (24 型・576 ペアの全数確認) による。


## 追記 (round 57, K3006): 型ごとの不変量

- 24 型の n_blocks に加え、C1 ブロックサイズ n27 と |Aut| (偶数 gcd 18 型 → 25920,
  奇数 gcd 6 型 → 720) を表にした (K3006)。


## 追記 (round 58, K3007): 合成モノイド

- 同じ 24 元集合は合成 map_d∘map_e = map_{gcd(de,360)} で乗法モノイド (360 の約数) にもなる。
