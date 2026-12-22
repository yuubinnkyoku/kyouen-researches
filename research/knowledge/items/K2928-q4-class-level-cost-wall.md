---
id: K2928
title: "q≥4 のクラス解像度検定は現行の点数カウンタでは非現実的 — #X(F_64)=77 s/候補、#X(F_25)=1.8 s、#X(F_125)>120 s。#X(F_27)=2.2 s・#X(F_9)=0.4 s と比べ field の次数/標数で桁違い。q=2,3 は全 bucket 完了、q≥4 は bucket レベルのみ"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "cost wall for class-level q>=4 tests: measured point-count times"
- why q=4, q=5 class-level tests were abandoned
relations:
- type: related
  target: K2925
  note: "q=3 全 19 bucket の class 解像度検定が完了。次は q=4 だがコストで断念"
- type: related
  target: K2914
  note: "q=4 の lines 数え上げは 70,170 本 (F16) でこれも高コスト"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q3_bucket11.py
  role: data
  note: "実測した点数カウンタのコストの比較対象 (q=3 では #X(F27) が 2.2 s/candidate で実行できた)"
---

## 何を試して、なぜ断念したか

q=3 の class 解像度検定 (`K2923`–`K2925`) の次は q=4。q=4 の bucket (1,1), (0,2) は
3 類 / 2 類を含み、t3 = trace(g³) で分けられる（q=3 と同じ）。

しかし t3 は `#X(F_64)` の点数カウントを要する。実測:

| 計算 | 点の数 | 実測時間 |
|---|---|---|
| `#X(F_4)` (85 点) | 85 | ~0.00 s |
| `#X(F_16)` (273 点) | 273 | **0.42 s** |
| **`#X(F_64)` (4161 点)** | 4161 | **76.62 s** |
| `#X(F_25)` (651 点) | 651 | **1.80 s** |
| `#X(F_125)` (15751 点) | 15751 | **>120 s** (timeout) |
| 参考: `#X(F_27)` (20440 点) | 20440 | 2.2 s |
| 参考: `#X(F_9)` (820 点) | 820 | ~0.4 s |

- q=4 で (1,1) と (0,2) の候補はそれぞれ ~60 個 → `#X(F_64)` だけで 60×77 s ≈ 77 分。
  サンプリング (`gf4_smooth` 0.01 s/形式 + `#X(F_16)` 0.42 s/滑らか) は安いが t3 が壁。
- q=5 では `#X(F_25)` が全滑らか標本 (450 個) に必要で 1.8 s×450 = 13 分、さらに `#X(F_125)` は
  1 候補で 2 分超 → 断念。
- **現行の点数カウンタは field の次数・標数で桁違いに遅い**（F27 は 2.2 s なのに F64 は 77 s）。
  高速な点数カウンタ（あるいは t3 以外の安価な不変量）が要る。

## 結論

- q=2 (25 類) と q=3 (全 19 bucket) の class 解像度検定が現状の到達点。
- q≥4 の class 解像度検定は、点数カウンタの性能改良なしには非現実的。
- 実施予定だった `class_level_q4_buckets.py` は完成せず削除（部分出力なし）。
- 代替案: q=4 では `#F_16` 直線 (70,170 本) で (1,3) を分けられるが、これも 1 候補 ~10–20 s で
  高コスト（未実施）。

## 追記 (K2929): コスト壁は解消

`fast_count.py`（射影点を chart 分割し、加算・乗算テーブルと w の Horner で評価）で
F_64 が 69.6 s → 0.16 s (435×) になった。q=4 の class-level 検定を実施:
(0,2) は exact と整合・size 比例を棄却、 (1,1) は逆に size 比例寄りで軽い緊張 (`K2929`)。
