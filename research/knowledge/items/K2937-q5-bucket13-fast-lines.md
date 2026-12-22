---
id: K2937
title: "q=5 の最後の多類 bucket (1,3) を #F_25 直線で検定 — fast_lines (表引き, 4 点プローブ) で 3.6 s/件。N=96 で (4·2, ord8)=(27,69)、exact (.2308,.7692) p .276、size 比例 p .332 → 両方と整合 (検出力低い)。q=5 の多類 5 bucket が揃った"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "fast_lines: table-based 4-point line containment probe"
- q=5 bucket (1,3) class-level test via F25-line counts
relations:
- type: extends
  target: K2934
  note: "q=5 の 4 bucket に続き、最後の (1,3) を class 解像度で検定"
- type: related
  target: K2935
  note: "q=4 の (1,3) 検定 (#F16 直線) の q=5 版 (#F25 直線)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/fast_lines.py
  role: solver
  note: "表引き + t=0,1,2,3 の 4 点プローブで直線包含を判定 (q=9,16 で count_lines と一致; q16 5.2→0.6s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q5_bucket13.py
  role: solver
  note: "600 標本 (seed 88888) → 464 滑らか → 96 候補 → #F25 直線 hist {3:69, 7:27}"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q5_bucket13.json
  role: data
  note: "f25_line_hist and candidates"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q5_bucket13_summary.py
  role: verifier
  note: "exact/prop の chi²、MC p → output/class_level_q5_bucket13_summary.json"
---

## fast_lines: 速い直線カウント

`lines_on_surface.count_lines` は各直線の q+1 点すべてで三次式を評価する (F16 で 5.2 s)。
三次式の直線への制限は t の 3 次以下なので、**4 点 (t=0,1,2,3) で十分**。
`fast_lines.count_lines_fast` は表引き (fast_count._tables) で評価し、
q=9, q=16 で `count_lines` と一致 (q=16: 5.2 s → 0.6 s, 8.7×)。q=25 は 3.6 s。

## q=5 bucket (1,3) の検定

(4·2) 3240 (F25 直線 7) と order-8 6480 (3)。t1=t2=t3=1 共通。
600 標本 (seed 88888) → 464 滑らか → **96 候補** → #F25 直線ヒスト **{3: 69, 7: 27}**。

| | 期待 | χ² (df 1) | p (MC) |
|---|---|---|---|
| **exact** | (22.15, 73.85) | 1.38 | **.2763** |
| size 比例 | (32.0, 64.0) | 1.17 | .3320 |

- **両方と整合** (exact p .276 / size 比例 p .332)。N=96 では差 (.231 vs .333) を分ける検出力がない。
  観測 27/96 = .281 は exact 寄りだが有意でない。
- これで **q=5 の多類 5 bucket** ((1,1),(0,2),(-1,1),(2,4) [K2934] + (1,3) 本項) が class 解像度で
  揃った。q=5 では全体に N が小さく、exact を棄却する証拠も size 比例を支持する証拠もない。
  q=4 (`K2929`–`K2935`) の「全部 exact 支持」を弱く支持。

## 検証

- ゲート `QC5B13/*`、テスト `Q5Bucket13Tests`。
