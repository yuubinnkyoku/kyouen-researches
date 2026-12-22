---
id: K2935
title: "q=4 の最後の多類 bucket (1,3) を #F_16 直線で class 解像度検定 — N=85 で (4·2, order8)=(18,67)、exact 予測 (17,68) と一致 (χ² 0.07, p .89)、size 比例 (28.3,56.7) は棄却 (p .019)。これで q=4 の全 5 多類 bucket が exact 支持"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "class-level q=4 bucket (1,3) via F16-line counts: (4,2) vs order-8"
- all five q=4 multi-class buckets now support the exact formula
relations:
- type: extends
  target: K2933
  note: "q=4 の 4 多類 bucket に続き、最後の (1,3) を class 解像度で検定"
- type: depends_on
  target: K2904
  note: "count_lines に F_4 係数を F_16 へ埋め込む必要 (素の 0..3 では誤り)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_bucket13.py
  role: solver
  note: "600 標本 (seed 77777) → 419 滑らか → bucket (1,3) 85 候補 → #F16 直線数"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q4_bucket13.json
  role: data
  note: "f16_line_hist {3: 67, 7: 18}; 候補の係数も保存"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_bucket13_summary.py
  role: verifier
  note: "exact (.2,.8) / prop (1/3,2/3) の chi²、MC p → output/class_level_q4_bucket13_summary.json"
---

## 対象

q=4 の bucket (t1,t2)=(1,3) の 2 類:

- `(4, 4^5 2^3 1, trace 1, size 3240)` = **(4·2)**: #F₁₆ 直線 = #Fix(g²) = **7**
- `(8, 8^3 2 1, trace 1, size 6480)` = order-8: #F₁₆ 直線 = **3**

t1=t2=t3=1 が共通なので t3 では分けられない。**#F₁₆ 直線**で分ける。
exact の条件付き割合 (q=4, |C|P_C(4)): 重み 3240×170=550800 対 6480×340=2203200 →
**(0.2, 0.8)**。size 比例は (1/3, 2/3)。

## 方法と注意

- 600 標本 (seed 77777) → 419 滑らか → t1=1, t2=3 の **85 候補** → `count_lines(f,16)` (3.4 s/件)。
- **罠**: 最初 `count_lines(f,16)` に F₄ ラベルの係数 (0..3) をそのまま渡してしまい、
  ヒストグラムが {0,1,2,3,5,9,11,15} という無意味な形になった。F₄→F₁₆ の埋め込み
  (w=6, `K2904`) をして渡すと **{3: 67, 7: 18}** の 2 値だけになる。候補の係数も保存した。

## 結果

N=85、観測 **(4·2), order-8 = (18, 67)**。

| | 期待 | χ² (df 1) | p (MC) |
|---|---|---|---|
| **exact** | (17.0, 68.0) | **0.07** | **0.8899** |
| size 比例 | (28.3, 56.7) | 5.65 | **0.0193** |

- **exact とほぼ完全一致、size 比例は棄却**。
- これで **q=4 の多類 5 bucket すべて** ((1,1),(0,2),(-1,1),(2,4),(1,3)) が class 解像度で
  検定され、**すべて exact formula を支持、size 比例は棄却**された
  (`K2929`–`K2933`, 本項)。
- q=5 は 4 bucket が初検定済み (`K2934`)、bucket (1,3) のみ未検定。

## 検証

- ゲート `QC4B13/*`、テスト `Q4Bucket13Tests`。
