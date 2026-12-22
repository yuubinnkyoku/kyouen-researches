---
id: K2933
title: "q=4 class-level 第4標本 (N=992 滑らか) で (1,1) の緊張は解消 — 統合 N=509 で exact χ² 4.56 p .098 (size 比例 χ² 10.87 p .0045)。C9 は 12 対 7.02。他 3 bucket も exact 支持 (統合 (0,2) N=530 p .116; (-1,1) N=143 p .338; (2,4) N=135 p .498)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- fourth q=4 class-level sample resolves the (1,1) tension
- all four q=4 multi-class buckets now support the exact formula
relations:
- type: extends
  target: K2931
  note: "第4標本を追加し 4 標本統合 N=509。以前の p .020 は揺れと判明"
- type: supersedes
  target: K2932
  note: "C9 異常は第4標本で解消 (swap 仮説を考える必要はなかった)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_buckets4.py
  role: solver
  note: "1500 標本 (seed 55555) → 992 滑らか → (1,1) 189, (0,2) 193, (-1,1) 57, (2,4) 49"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q4_buckets4.json
  role: data
  note: "t3 ヒストグラム"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_buckets4_summary.py
  role: verifier
  note: "第4標本と 4 標本統合 → output/class_level_q4_buckets4_summary.json"
---

## 第4標本 (q=4, seed 55555, 1500 形式)

**992 滑らか** → (1,1) 189、(0,2) 193、(-1,1) 57、(2,4) 49。

| bucket | N | obs | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|
| (1,1) | 189 | [3, 62, 124] | **0.49 / .7895** | 10.91 / .0053 |
| (0,2) | 193 | [82, 111] | 1.57 / .2211 | 11.32 / .0008 |
| (-1,1) | 57 | [37, 20] | 0.02 / .8948 | 5.07 / .0311 |
| (2,4) | 49 | [14, 35] | 0.20 / .7476 | 9.00 / .0042 |

**第4標本では (1,1) が exact に非常によく合い (p .79)、size 比例を棄却**。C9 = 3 (期待 2.60)。

## 4 標本統合

| bucket | N | obs | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|
| (1,1) | **509** | [12, 188, 309] | **4.56 / .0978** | **10.87 / .0045** |
| (0,2) | 530 | [231, 299] | 2.46 / .1164 | 25.68 / 0.0 |
| (-1,1) | 143 | [97, 46] | 0.94 / .3379 | 18.19 / 0.0 |
| (2,4) | 135 | [31, 104] | 0.56 / .4979 | 39.47 / 0.0 |

- **q=4 (1,1): exact と整合 (p .098)、size 比例は棄却 (p .0045)**。C9 は **12 対 7.02**
  (3 標本時点の 9 対 4.42 → 第4標本 3 対 2.60 で緩和; z ≈ 1.9)。
- 以前の 3 標本 N=320 での p .020 は **揺れ**だった。
- q=4 の多類 4 bucket すべてが exact formula を支持 (size 比例はすべて棄却)。
- K2932 の C9 スワップ検討は「異常が消えたので不要」になる (検定自体は有効)。

## 検証

- ゲート `QC4B4/*`、テスト `Q4FourthSampleTests`。

## 限界

- q=4 の残り bucket (1,3) は #F16 直線 (70,170 本) が必要で未実施。q=5 も未実施。
