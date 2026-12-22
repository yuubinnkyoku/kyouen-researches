---
id: K2924
title: "q=3 のクラスレベル検定 (bucket (1,3)、#F_9 直線で 2 類を分離) — 無作為 147 標本で (4·2, order8)=(20,127)。exact 予測 (21.0,126.0) とほぼ完全一致 (χ² 0.06, p .908)、size 比例 (49,98) は棄却 (χ² 25.74, p≈0)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- class-level q=3 test in bucket (1,3) using the number of F9-rational lines
- the (4,2) vs order-8 split at q=3 agrees with the exact formula
relations:
- type: extends
  target: K2923
  note: "q=3 の別の bucket (1,3) を class 解像度で検定 (#F_9 直線)。前項は bucket (1,1) を t_3 で"
- type: depends_on
  target: K2910
  note: "conditional shares |C|P_C(3): (4·2) 129600, order-8 777600"
- type: related
  target: K2922
  note: "search_class_42.py の停止標本 (3 候補に (4·2) 1 個) の補完"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q3_bucket13.py
  role: solver
  note: "1200 標本 (seed 9999) → 679 滑らか → bucket (1,3) 147 候補 → #F9 直線数"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q3_bucket13.json
  role: data
  note: "f9_line_hist {3: 127, 7: 20}"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q3_bucket13_summary.py
  role: verifier
  note: "exact/比例の chi² と MC p → output/class_level_q3_bucket13_summary.json"
---

## 背景

q=3 の bucket (t1,t2)=(1,3) には 2 類がいる:
- `(4, 4^5 2^3 1, trace 1, size 3240)` = **(4·2)**: #F₉ 直線 = #Fix(g²) = **7**
- `(8, 8^3 2 1, trace 1, size 6480)` = order-8: #F₉ 直線 = **3**

t1=1, t2=3, **t3=1 は共通**なので t3 では分けられず、#F₉ 直線数を使う。
exact の条件付き割合 (q=3、|C|P_C(3) の重み 129600 : 777600):
**(4·2) 0.1429, order-8 0.8571**。size 比例なら (1/3, 2/3)。

`K2922` の `search_class_42.py` は「(4·2) が最初に出た時点で break」する停止標本
(3 候補で (4·2) 1 個) だった — exact の下で 3 候補中に (4·2) が 1 個以上出る確率は 0.37 で、
驚くには及ばない。ここでは固定本数・無作為の標本を取った。

## 方法

- F₃ のランダム形式 **1200 個** (seed 9999) → 679 滑らか → t1=1, t2=3 の **147 候補**。
- 各候補で **#F₉ 直線** を数える（`lines_on_surface.count_lines(f, 9)`, 7462 本を全数検査）。
  7 → (4·2)、3 → order-8。
- 4000 回の二項 MC で p 値。

## 結果

N=147、観測 **(4·2), order-8 = (20, 127)**。

| | 期待 | χ² (df 1) | p (MC) |
|---|---|---|---|
| **exact** | (21.0, 126.0) | **0.06** | **0.9081** |
| size 比例 | (49.0, 98.0) | 25.74 | **0.0000** |

**exact 予測とほぼ完全一致、size 比例は強く棄却**。
`K2923` の bucket (1,1) (t3 で 3 類) と合わせ、q=3 の 2 つの bucket が class 解像度で
exact formula を支持する。

## 検証

- ゲート `Q3CLS2/*`、テスト `Q3Bucket13Tests`。

## 限界

- q=3 の 19 bucket のうち 2 つ (1,1) と (1,3) のみ class 解像度。
- N=147。
