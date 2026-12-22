---
id: K2930
title: "q=4 class-level 第2標本 (N=697 滑らか) — (1,1) の緊張は残る (統合 N=184: C9 過剰 7 対 2.54、exact χ² 9.41 p .012、size 比例 p .68)。新たに (-1,1) N=46 と (2,4) N=43 は exact と整合し size 比例を棄却。 (0,2) 統合 N=210 は exact と整合 (p .37)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "second q=4 class-level sample: (1,1) tension persists; (-1,1) and (2,4) fit exact"
relations:
- type: extends
  target: K2929
  note: "q=4 class-level の第2標本 + 残り 2 bucket (-1,1), (2,4)"
- type: related
  target: K2923
  note: "q=3 の (1,1) (exact と整合) と食い違う q=4 (1,1) の緊張"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_buckets2.py
  role: solver
  note: "1000 標本 (seed 33333) → 697 滑らか → (1,1) 121, (0,2) 147, (-1,1) 46, (2,4) 43"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q4_buckets2.json
  role: data
  note: "t3 ヒストグラム"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_buckets2_summary.py
  role: verifier
  note: "exact/比例 share の chi² と MC p、第1標本との統合 → output/class_level_q4_buckets2_summary.json"
---

## 第2標本 (q=4, seed 33333)

1000 標本 → **697 滑らか** → buckets: (1,1) 121、(0,2) 147、(-1,1) 46、(2,4) 43。
1 標本目 (`K2929`, seed 22222) では (1,1), (0,2) のみだったので、残りの多類 bucket
(-1,1) と (2,4) を t3 で追加検定した。

| bucket | N | obs | exact share | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|---|
| (1,1) | 121 | [4, 44, 73] | (.0138,.3515,.6347) | 3.47 / **.1575** | 1.76 / .4128 |
| (0,2) | 147 | [67, 80] | (.4698,.5302) | **0.12 / .7429** | 4.77 / .0305 |
| (-1,1) | 46 | [31, 15] | (.6393,.3607) | **0.24 / .6496** | 5.57 / .0254 |
| (2,4) | 43 | [7, 36] | (.2578,.7422) | **2.03 / .1669** | 19.56 / 0.0 |

- **(0,2), (-1,1), (2,4): exact と整合し size 比例を棄却**。
- (1,1) は第2標本単独では exact・size 比例の両方と整合 (exact p .16, prop p .41)。→ 第1標本の
  ずれは再現しなかったが、統合すると:

## 第1+第2標本の統合

| bucket | N | obs | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|
| (1,1) | 184 | [7, 71, 106] | **9.41 / .0121** | **0.78 / .6844** |
| (0,2) | 210 | [92, 118] | **0.85 / .3674** | 9.76 / .0014 |

- **q=4 (1,1) の緊張は残る**: 統合 N=184 で exact は p .012 で棄却、size 比例は p .68。
  主因は **C9 (3^9) の過剰: 7 個 対 期待 2.54** (z ≈ +2.8、P(≥7)≈2%)。C23 71 対 64.7、C14 106 対 116.8。
- (0,2) は統合でも exact と整合し size 比例を棄却。
- q=4 の多類 4 bucket を class 解像度で検定した結果: (0,2), (-1,1), (2,4) は exact 支持、
  **(1,1) だけが size 比例寄り**。q=3 の (1,1) (`K2923`, N=110) は exact 支持だったので食い違う。

## 注意: q=4 は C9 の P_C を初めて実質的に検定する場所

C9 (3^9) は P_C(2)=0 (`K2910` のゼロ類) で、q=3 でも期待 0.44 個 (N=110, 観測 0) と検定力が
なかった。**q=4 が P_C9 を実際に検定する最初の点**であり、そこでのみずれている。

## 検証

- ゲート `QC4B2/*`、テスト `Q4SecondSampleTests`。

## 限界

- (1,1) 統合 N=184。C9 期待 2.54 → 観測 7。
- exact formula の他の検証 (q=2 全類、q=3 全 bucket、#lines、和則) は整合。
