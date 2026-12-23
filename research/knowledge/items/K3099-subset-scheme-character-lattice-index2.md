---
id: K3099
title: "**120 個の k-subset scheme characters が生成する格子**: 10 自然集合×k=1..12 の F_{S,k} を 25 既約に分解すると **rank 25** (全 25 既約が support に現れる) で **SNF [1²⁴, 2]** → character lattice Z²⁵ の **index 2** 部分格子 (coker torsion Z/2)。rank mod2=24 (nullity1), mod3,5,7=25。唯一の mod2 relation は **R={2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24}** (17 irreps; degrees 6,6,10,15⁴,20²,24²,30²,60²,80,90) で Σ_{i∈R} m_i(F)≡0 mod2 が全 F で成立。**basic 7-dim span に入る F は 120 中 11 個のみ**: k=1 の 10 basic + **lines27 k=2 (= pairs351 = int135+skew216)**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "all 120 k-subset scheme characters span rank 25 with SNF [1^24,2], an index-2 sublattice of the W(E6) character lattice"
- "unique mod-2 relation among the 120 k-subset characters involves 17 irreducibles R={2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24}"
- "only 11 of 120 k-subset characters lie in the basic 7-dim span: the 10 basic pi_S plus lines27 k=2 = pairs351"
relations:
- type: extends
  target: K3094
  note: "k-subset scheme characters F_{S,k} (k=1..12) を 25 既約に分解し格子を計算"
- type: related
  target: K3096
  note: "basic 10 π_S の格子は rank7/discriminant37; subset family は rank25/index2 まで拡大"
- type: related
  target: K3089
  note: "multiplicity matrix (rank7) と full character lattice Z^25 の関係"
- type: related
  target: K3097
  note: "tensor/irreducible 分解のデータ; character lattice の標準内積"
- type: related
  target: K3095
  note: "Z^25 character lattice / 整数線形代数 (SNF) の文脈"
- type: related
  target: K3096
  note: "basic span 11 個の F のうち lines27 k=2 = pairs351 は K3089 の関係 pairs=int+skew"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/subset_scheme_lattice.py
  role: solver
  note: "120 F_{S,k} を 25 既約に分解; 25×120 行列の rank/SNF、rank mod p、support union、mod2 relation、basic span 内の F を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subset_scheme_lattice.json
  role: data
  note: "rank25, snf [1^24,2], index2, ranks_mod_p, support_union all25, mod2_relation_indices 17, in_basic_span 11, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subset_scheme_lattice.log
  role: log
  note: "実行ログ: rank/SNF/modp/relation/in-span/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "SSUBLAT/* ゲート (追加予定)"
---

## 設定

K3094 の 120 個の k-subset scheme characters F_{S,k} (S=10 schemes, k=1..12)
を 25 個の既約指標に分解し、multiplicity vector (25 次元, character inner product
= 標準内積) の格子 L_subset ⊂ Z^25 を計算。basic 10 π_S の張る 7 次元格子
(K3096: discriminant37) との比較も行う。

## 結果 (subset_scheme_lattice.py)

- **rank = 25**; support union = 全 25 既約 (全既約が現れる)。
- **SNF = [1²⁴, 2]** → **index 2** の部分格子; coker torsion Z/2。
  - rank mod2 = **24** (nullity 1); rank mod3,5,7 = **25**。
- **唯一の mod2 relation**: R = {2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24}
  (17 irreps; degrees 6,6,10,15,15,15,15,20,20,24,24,30,30,60,60,80,90):
  `Σ_{i∈R} m_i(F) ≡ 0 (mod 2)` が全 120 F_{S,k} で成立。
  (R の外は {0,1,9,18,19,20,22,23}; 1,1,20,60,64,64,81,81)
- **basic 7-dim span に入る F は 120 中 11 個のみ**:
  k=1 の 10 個 (π_S) + **lines27 の k=2**。
  lines27 k=2 は 2-subset scheme of lines = 135 intersecting pairs + 216 skew pairs
  = **pairs351** (= int135 + skew216; K3089) なので basic span 内。
  他の 109 個の F は basic span の外 (rank を 25 まで拡大)。
- 検証: rank25, SNF [1²⁴,2], ranks mod p, support all25, mod2 relation,
  in-basic-span 11 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3094/K3096 データと整合)。

## 検証

- ゲート `SSUBLAT/*` (run.py)、テスト `SubsetSchemeLatticeTests`。
- F_{S,k} の分解は K3094 と同じ exact integer; SNF は K3087 の pure Python 実装。

## 限界

- k=1..12 (max cycle length=12) の subset schemes のみ; ordered tuples / multisets
  などは未計算。
- 唯一の mod2 relation R の表現論的意味、index2 の 2-torsion の生成元は未特定。
- 他の W(E6)-集合族 (e.g. full power set) の格子は未計算。
