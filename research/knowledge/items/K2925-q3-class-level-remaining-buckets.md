---
id: K2925
title: "q=3 の残り 3 つの多類 bucket ((-1,1), (2,4), (0,2)) も class 解像度で検定 — (2,4) (N=37) と (0,2) (N=158) は exact と整合し size 比例を棄却 (χ² 0.61 p .53; χ² 2.48 p .13)。(-1,1) (N=34) は両方と整合 (exact p .13)。これで q=3 全 19 bucket (多類 5 + 単一類 14) が class 解像度でカバー"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- class-level q=3 tests for the remaining multi-class buckets (-1,1), (2,4), (0,2)
- all 19 q=3 buckets now resolved at class level
relations:
- type: extends
  target: K2923
  note: "bucket (1,1) に続き、残り 3 つの多類 bucket を class 解像度で検定"
- type: extends
  target: K2924
  note: "bucket (1,3) に続く"
- type: depends_on
  target: K2910
  note: "exact conditional shares from |C|P_C(3)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q3_remaining.py
  role: solver
  note: "1200 標本 (seed 11111) → 682 滑らか → (-1,1) 34, (0,2) 158, (2,4) 37 候補"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q3_remaining.json
  role: data
  note: "t3 / #F9-lines のヒストグラム"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q3_remaining_summary.py
  role: verifier
  note: "exact/比例 share の chi² と MC p → output/class_level_q3_remaining_summary.json"
---

## 対象と弁別

q=3 の 19 bucket のうち、多類なのは 5 つ: (1,1)（`K2923`）、(1,3)（`K2924`）、
そして残り 3 つ。単一類の 14 bucket は class 解像度が自明。

| bucket | 類 (index 0, index 1) | 弁別 | 値 |
|---|---|---|---|
| (-1,1) | `6,6,3,3,3,3,3` (1440) / `6,6,6,6,3` (1440) | t3 (F27) | 5 / −1 |
| (2,4) | `6,3,3,3,3,2,2,2,1,1,1` (1440) / `6,6,6,2,2,2,1,1,1` (1440) | t3 (F27) | 5 / −1 |
| (0,2) | `10,5,5,5,2` (5184) / `12,12,3` (4320) | #F9 直線 | 2 / 0 |

サンプル: 1200 標本 (seed 11111) → 682 滑らか → 候補数 (-1,1) 34、(0,2) 158、(2,4) 37。
exact 条件付き share は |C|P_C(3) から。size 比例は |C|/bucket size。

## 結果

| bucket | N | obs [ind0, ind1] | exact share | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|---|
| (-1,1) | 34 | [20, 14] | (.7083, .2917) | 2.37 / .1305 | 1.06 / .3901 |
| (2,4) | 37 | [5, 32] | (.1852, .8148) | **0.61 / .5299** | 19.7 / 0.0 |
| (0,2) | 158 | [59, 99] | (.4355, .5645) | **2.48 / .1295** | 18.86 / 0.0 |

- **(2,4), (0,2): exact と整合し、size 比例は強く棄却**。
- (-1,1): N=34 と小さく、exact (p .13)・size 比例 (p .39) の両方と整合。exact がやや悪いが有意でない。

## まとめ: q=3 全 19 bucket を class 解像度でカバー

多類 5 bucket: (1,1) `K2923` (exact と整合、prop 棄却)、 (1,3) `K2924` (exact と整合、prop 棄却)、
(2,4) と (0,2) 本項 (exact と整合、prop 棄却)、 (-1,1) 本項 (両方と整合・低検出力)。
単一類 14 bucket は自明。**q=3 の全 bucket が class 解像度で exact formula を支持**。

## 検証

- ゲート `Q3CLS3/*`、テスト `Q3RemainingTests`。

## 限界

- (-1,1) は N=34 で検出力が低い。
