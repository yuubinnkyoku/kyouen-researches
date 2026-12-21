---
id: K2914
title: "有理直線の本数の分布は exact formula の予測と一致 — q=2 (N=461) で TV .0392 (p .294)、q=3 (N=458) で .0290 (p .576)。size 比例は q=2 で棄却 (p .0003)。途中で q=2 の直線数え上げの罠 (直線は 3 点しかない) を見つけ修正"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the distribution of the number of F_q-rational lines matches the exact prediction
- "counting lines over F_2: a line has only 3 rational points (three-point trap)"
relations:
- type: extends
  target: K2910
  note: "exact formula の新しい観測量への検定: #有理直線 = #Fix(g) = 1-サイクルの数"
- type: supersedes
  target: K2908
  note: "q=2 の直線数え上げは 3 点判定で過剰カウントだった。Fermat over F2 は 7 → 3 本。witness の q=3,9,27 の数値は不変"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/line_count_census.py
  role: solver
  note: "q=2 1500 標本→461 滑らか、q=3 800→458。各曲面の有理直線数を直接数える"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/line_count_census.json
  role: data
  note: "#有理直線のヒストグラム、exact/size 比例の TV・chi2・p、平均"
- path: research/experiments/w3q-sixer-stabilizer-20261218/lines_on_surface.py
  role: solver
  note: "count_lines を q=2 では F_4 点上で判定するよう修正 (3 点では 3 次式を決められない)"
---

## 新しい観測量: `#F_q-rational lines`

`#(F_q-rational lines) = #Fix(Frob) =` cycle type の 1-サイクルの数。exact formula (`K2910`)
はこの分布を予測する:

```
Pr[#lines = w] = sum_{C: #1cycles(C)=w} |C| P_C(q) / (51840 q^4).
```

予測（q=2）: 0 本 0.4222, 1 本 0.3555, 2 本 0.125, 3 本 0.0569, 5 本 0.0352, 9 本 0.0052。
平均は q に依らず **1.000**（exact 予測も size 比例も）。

一様ランダムな三次形式を q=2 で 1500 個（461 滑らか）、q=3 で 800 個（458 滑らか）採取し、
各曲面の有理直線を `lines_on_surface.count_lines` で数えた（`line_count_census.py`）。

## 結果

| q | N | 観測ヒストグラム | 平均 | exact TV / p_tv | size 比例 TV / p_tv |
|---|---|---|---|---|---|
| 2 | 461 | 0:177, 1:170, 2:63, 3:28, 5:21, 9:2 | 1.091 | **0.0392 / 0.294** | 0.0968 / 0.0003 |
| 3 | 458 | 0:204, 1:154, 2:53, 3:21, 5:23, 9:3 | 1.015 | **0.0290 / 0.576** | 0.0499 / 0.137 |

- **exact 予測は両方の q と整合** (p_tv .294 / .576; χ² 4.0 / 6.1, df 8)。
- **size 比例は q=2 で強く棄却** (p_tv .0003, p_χ² .0198)。q=3 でも TV は exact の約 1.7 倍。
- 平均 #lines の観測 1.091 / 1.015 は予測 1.000 と整合。

## 途中で見つけたバグ: q=2 の直線は 3 点しかない

最初の q=2 のヒストグラムは `{0:35,1:72,2:91,3:79,4:32,6:69,7:47,8:13,13:21,22:2}` で、
**4, 6, 8, 13, 22 本** はどの cycle type の 1-サイクル数にも出ない値だった → 過剰カウント。

- 原因: `count_lines` は「3 次式が直線の q+1 点で 0 なら直線全体で 0」を使っていたが、
  **q=2 の直線は 3 点しか持たない**（3 次式を決めるには 4 点が要る）。
- 修正: q=2 のときは直線の **F_4 点上（5 点）** で判定（F_2-直線を F_4 に底変換して評価）。
- これで **Fermat over F_2 の直線数は 7 → 3 本** に訂正（F_4 の 27 本は不変）。
  `K2908` の witness の数値 (q=3,9,27) は q≥3 なので**不変**。
- 修正後の q=2 census が上表（exact と整合）。

## 検証

- ゲート `LINECENSUS/*`、`LINES/*`（Fermat over F2 = 3 に更新）、テスト `LineCountCensusTests`。

## 限界

- q=2,3 のみ（q=4 は直線数 357 本/曲面と点数から、費用対効果で省略）。
- 統計のみ。観測量は #Fix のみで、cycle type 全体ではない。

## 追記: q=4, 5 への拡張

q=4 は `gf4_smooth.is_smooth`（GF(4) 判定器, `K2904`）、q=5 は `exact_smooth` で滑らかさを
判定し、直線を数えた。

| q | 標本→滑らか | ヒストグラム | 平均 | exact TV / p_tv | size 比例 TV / p_tv |
|---|---|---|---|---|---|
| 4 | 200 → 136 | 0:62, 1:53, 2:10, 3:5, 5:5, 9:1 | 0.897 | **0.0692 / 0.3317** | 0.0750 / 0.2820 |
| 5 | 400 → 292 | 0:139, 1:92, 2:25, 3:21, 5:14, 9:1 | 0.973 | **0.0412 / 0.4720** | 0.0347 / 0.6590 |

- q=4, 5 でも exact 予測と整合（p .33 / .47）。
- ただし q=4,5 では size 比例も同程度に良い（q4 .0750、q5 .0347）。予測の差が O(1/q) で
  縮むため、**この観測量が効くのは q=2,3**。q=2 では size 比例が p=.0003 で棄却された。
- q=4 の滑らかさは GF(4) 判定器（`K2904`）、q=5 は `exact_smooth`（prime field）。
