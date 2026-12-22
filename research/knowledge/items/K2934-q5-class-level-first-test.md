---
id: K2934
title: "q=5 の class-level 検定 (初) — fast_count で #X(F_125) が 0.7 s。600 標本 → 438 滑らか、4 bucket: (1,1) N=84 exact p .067 (size 比例 p .010), (0,2) N=88 p .914, (-1,1) N=26 p 1.0, (2,4) N=24 p .268 → すべて exact と整合 (検出力低い)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- first q=5 class-level tests via fast_count (#X(F125))
relations:
- type: extends
  target: K2929
  note: "fast_count を q=5 に適用 (#X(F125) 0.7s)"
- type: extends
  target: K2933
  note: "q=4 の class-level に続き q=5 へ"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q5_buckets.py
  role: solver
  note: "600 標本 (seed 66666) → 438 滑らか → (1,1) 84, (0,2) 88, (-1,1) 26, (2,4) 24"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_q5_buckets.json
  role: data
  note: "t3 ヒストグラム (bad=0: 点数の整除性チェック)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q5_buckets_summary.py
  role: verifier
  note: "exact shares |C|P_C(5)、chi²、MC p → output/class_level_q5_buckets_summary.json"
---

## 方法

`fast_count` で `#X(F_125)` が 0.7 秒 → q=5 の class-level 検定が可能になった。
600 標本 (seed 66666) → **438 滑らか** (exact_smooth, p=5)。

- t1 = (#X(F5) − 26)/5、t2 = (#X(F25) − 626)/25、t3 = (#X(F125) − 15626)/125。
- 全候補で整除性チェック通過 (`bad=0`)。
- bucket (1,3) は 2 類とも t3=1 で t3 では分けられないため除外 (要 #F25 直線)。

## 結果

| bucket | N | obs | exact share | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|---|
| (1,1) | 84 | [3, 21, 60] | (.0205,.3655,.6140) | 5.39 / **.0675** | 9.76 / .0097 |
| (0,2) | 88 | [42, 46] | (.4878,.5122) | 0.04 / **.9143** | 1.65 / .2369 |
| (-1,1) | 26 | [16, 10] | (.6066,.3934) | 0.01 / **1.0** | 1.38 / .3252 |
| (2,4) | 24 | [10, 14] | (.3040,.6960) | 1.44 / **.2675** | 0.67 / .5439 |

- すべて exact と整合。 (1,1) は exact p .067 とやや際どいが、size 比例 (p .0097) より良い。
- N が 24–88 と小さく (q=5 の bucket 確率は q=4 と同程度だが標本 600 のため)、検出力は低い。
  (2,4) は exact より size 比例の方が当てはまりが良い (p .54 vs .27) が、どちらも棄却されない。
- q=4 の 4 bucket の結論 (すべて exact 支持) と矛盾しない。

## 検証

- ゲート `QC5/*`、テスト `Q5ClassLevelTests`。

## 限界

- N が小さい。 bucket (1,3) は未検定。 q=5 の class-level はこれが初。
