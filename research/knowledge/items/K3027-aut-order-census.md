---
id: K3027
title: "**Aut_F2 位数分布 (36 F2 同型類)**: 位数 → 軌道数: {1:9, 2:10, 4:4, 5:1, 6:2, 12:2, 16:1, 18:2, 24:2, 48:2, 720:1}; F2 形数 (=orbit size 和) で見ると {1:181440, 2:100800, 4:20160, 5:4032, 6:6720, 12:3360, 16:1260, 18:2240, 24:1680, 48:840, 720:28}。**rigid (|Aut|=1) な F2 形は 181440/322560 (56.25%)**; 最大は 66880 の 720 (28 形)。Σ1/|Aut|=16 (=q⁴, K3021)。"
kind: computation
status: computed
topics: [geometry]
aliases:
- "Aut_F2 order distribution of the 36 F2-isomorphism classes: {1:9,2:10,4:4,5:1,6:2,12:2,16:1,18:2,24:2,48:2,720:1}"
- "rigid F2 forms: 9 orbits, 181440 forms (56.25% of 322560)"
- "F2 forms by Aut order: 181440,100800,20160,4032,6720,3360,1260,2240,1680,840,28"
relations:
- type: related
  target: K3021
  note: "Σ1/|Aut_F2| = 16 (=q^4) は本分布からも確認; total forms 322560"
- type: related
  target: K3006
  note: "Aut 66880 の全 d 分類 (K3000/K3006) の F2 側データ: |Aut_F2(66880)|=720 が最大"
- type: related
  target: K3020
  note: "twist 数 (Frobenius 類ごとの forms) の aut 版の内訳"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/aut_order_census.py
  role: solver
  note: "f2_isomorphism_classes の aut_order と size から軌道数・形数分布・mass を集計"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/aut_order_census.json
  role: data
  note: "aut_order_distribution_orbits, forms_by_aut_order, total_forms 322560, total_mass 16, rigid_forms 181440, checks 6 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/aut_order_census.log
  role: log
  note: "実行ログ: distributions, total, mass, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "AUTDIST/* 2 ゲート"
---

## 結果 (aut_order_census.py)

36 の F2-同型類 (aut_order, size) の集計。size はそのクラスの F2 形の数
(|PGL4(2)|/|Aut_F2|)。

| |Aut_F2| | 軌道数 | F2 形数 |
|---|---|---|
| 1 | 9 | 181440 |
| 2 | 10 | 100800 |
| 4 | 4 | 20160 |
| 5 | 1 | 4032 |
| 6 | 2 | 6720 |
| 12 | 2 | 3360 |
| 16 | 1 | 1260 |
| 18 | 2 | 2240 |
| 24 | 2 | 1680 |
| 48 | 2 | 840 |
| 720 | 1 | 28 |

- 合計 36 軌道, 322560 形, Σ1/|Aut| = **16** (= q⁴, K3021 と整合)。
- **rigid 形 (|Aut_F2|=1): 9 軌道・181440 形 (56.25%)**。
- 最大 Aut は 66880 の **720** (28 形 = 20160/720)。
- checks 6 個 all True。

## 検証

- ゲート `AUTDIST/*` 2 個、テスト AutOrderCensusTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 既存データの集計 (新規計算はなし); F2 のみ (F4 以上の Aut は一部のみ既知)。
