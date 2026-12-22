---
id: K2923
title: "q=3 のクラスレベル検定 (bucket (1,1)、t_3 で 3 類を分離) — 無作為 110 標本で (C9,C23,C14)=(0,30,80)。exact 予測 (0.44,35.6,73.9) と整合 (χ² 1.83, p .328)、size 比例 (5,45,60) は棄却 (χ² 16.67, p .0006)。K2921 の停止標本 (44 候補に C9 1) は偶然 (exact 下で 16%)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- class-level q=3 test in bucket (1,1) using t_3
- unbiased class-level sample of the (1,1) bucket at q=3
relations:
- type: extends
  target: K2915
  note: "q=2 のクラスレベル検定に続き、q=3 の 1 bucket を class 解像度で検定"
- type: depends_on
  target: K2910
  note: "conditional shares |C|P_C(3): (C9 480×6, C23 4320×54, C14 5760×84)"
- type: related
  target: K2921
  note: "K2921 の探索は t3=7 で停止した停止標本。その 44 候補ヒストグラムは iid でない"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q3_bucket11.py
  role: solver
  note: "1200 標本 (seed 8888) → 693 滑らか → bucket (1,1) 110 候補 → #X(F27) で t3"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q3_bucket11.json
  role: data
  note: "t3hist {−2: 80, 1: 30} (t3=7 は 0)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q3_bucket11_summary.py
  role: verifier
  note: "exact/比例の chi² と MC p → output/class_level_q3_bucket11_summary.json"
---

## 背景

`K2921` の (3,3) 探索は「t3=7 が出た時点で break」する**停止標本**だった。その 44 候補の
t3 内訳 `{−2:25, 1:18, 7:1}` は iid ではなく、class 割合の推定には使えない
（exact の下で 44 候補中に C9 が 1 個以上出る確率は 1−0.996⁴⁴ = **0.162**）。

そこで固定本数の無作為標本を取り直した。

## 方法

- F3 のランダム形式 **1200 個** (seed 8888) → 693 滑らか → t1=1, t2=1 の **110 候補**。
- 各候補で #X(F27) → t3。t3 の値と類の対応（群の代表元で trace(g³) を計算して確認）:
  **C9 = (3, 3^9, trace 1, size 480) → t3=7**、
  **C23 = (6, 6^4 3, trace 1, size 4320) → t3=1**、
  **C14 = (9, 9^3, trace 1, size 5760) → t3=−2**。
- exact の条件付き割合 (q=3): |C|P_C(3) の重み
  C9 480×6=2880, C23 4320×54=233280, C14 5760×84=483840
  → **(0.0040, 0.3240, 0.6720)**。
- size 比例: (480,4320,5760)/10560 = (0.0455, 0.4091, 0.5455)。

## 結果

N=110、観測 **(C9, C23, C14) = (0, 30, 80)**。

| | 期待 (C9, C23, C14) | χ² (df 2) | p (MC) |
|---|---|---|---|
| **exact** | (0.44, 35.64, 73.92) | **1.83** | **0.3283** |
| size 比例 | (5.0, 45.0, 60.0) | 16.67 | **0.0006** |

- **exact と整合、size 比例は棄却**。q=3 の bucket 内 class 割合でも exact formula が支持される。
- K2921 の 44 候補で C9 が 1 個出たのは exact の下では 16% の偶然。無作為 110 では 0 個
  （exact 期待 0.44）で矛盾しない。

## 検証

- ゲート `Q3CLS/*`、テスト `Q3ClassLevelTests`。

## 限界

- q=3 の 19 bucket のうち 1 つ (bucket (1,1)) のみ。
- N=110。
