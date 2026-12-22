---
id: K2941
title: "q=5 class-level 第2標本 (N=462 滑らか) と統合 — (1,1) N=156 exact p .925 (前 .067)、 (0,2) N=185 p .109 (prop .0018 棄却)、 (-1,1) N=46 p 1.0、 (2,4) N=55 p 1.0 (prop .0065)。q=5 の 4 bucket 統合が exact を支持"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "second q=5 class-level sample: combined (1,1) fits exact at p .925"
relations:
- type: extends
  target: K2934
  note: "q=5 第1標本 (4 bucket) に第2標本を追加 → 統合"
- type: related
  target: K2937
  note: "q=5 bucket (1,3) は別途 N=96 で exact p .276 (統合対象外)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q5_buckets2.py
  role: solver
  note: "600 標本 (seed 99999) → 462 滑らか → (1,1) 72, (0,2) 97, (-1,1) 20, (2,4) 31"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q5_buckets2.json
  role: data
  note: "t3 ヒストグラム (bad=0)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q5_buckets2_summary.py
  role: verifier
  note: "第2標本と 2 標本統合 → output/class_level_q5_buckets2_summary.json"
---

## 第2標本 (q=5, seed 99999)

600 標本 → **462 滑らか** → (1,1) 72、(0,2) 97、(-1,1) 20、(2,4) 31。

第2標本単独ではやや際どい: (1,1) [1,36,35] exact p .0517、(0,2) [37,60] p .0428、
(-1,1) p 1.0、(2,4) p .4364。 (N が小さいので揺れ。)

## 2 標本統合 (第1標本 K2934 と合わせる)

| bucket | N | obs | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|
| (1,1) | **156** | [4, 57, 95] | **0.21 / .925** | 3.23 / .2019 |
| (0,2) | 185 | [79, 106] | 2.74 / **.1093** | 10.47 / .0018 |
| (-1,1) | 46 | [28, 18] | 0.00 / **1.0** | 2.17 / .1887 |
| (2,4) | 55 | [17, 38] | 0.01 / **1.0** | 8.02 / .0065 |

- **(1,1) は N=156 で exact p .925 と大きく改善** (第1標本 N=84 では p .067)。
- (0,2), (2,4) は exact と整合し size 比例を棄却。 (-1,1) は N=46 で両方と整合。
- q=5 の 5 多類 bucket のうち 4 つが統合で exact を支持 (残り (1,3) は `K2937` N=96 で
  exact p .276・prop p .332 の両方と整合)。
- これで q=5 の class-level は「検出力が低くて曖昧」から「exact を支持」へと改善した。

## 検証

- ゲート `QC5S2/*`、テスト `Q5SecondSampleTests`。
