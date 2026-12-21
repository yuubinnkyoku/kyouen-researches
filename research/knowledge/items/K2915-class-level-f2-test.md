---
id: K2915
title: "F_2 census のクラス別 (25 類) カウントで exact formula を検定 — N=654・16 類を観測。exact TV .0539・χ² 14.3 (df 17) p .375/.586 で整合、size 比例は TV .272 (p≈0) で棄却。最大残差 z=1.87"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- class-level test of the exact formula on the F_2 census
- the 25-class resolution test at q=2
relations:
- type: extends
  target: K2910
  note: "K2910 の 19 接頭辞 (bucket) 検定を、F_2 census のクラス別 (25 分割) カウントで細かく検定した"
- type: depends_on
  target: K2900
  note: "census_f2.json の distribution（4 個の点数で類を同定, K2591）を使う"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_f2_test.py
  role: verifier
  note: "census_f2.json の distribution を 25 類に直し、exact と size 比例の予測と比較 (4000 回 MC)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_level_f2_test.json
  role: data
  note: "N=654, 16 observed classes, TV/chi2/p、残差、0 観測類"
---

## 方法

`census_f2.json` の `distribution` は、各滑らかな曲面の Frobenius 類を点数シグネチャで
同定した**クラス別**カウントを持つ（4 個の点数が類を決める `K2591`）。これは `K2910` で
使った 19 接頭辞 (bucket) より細かい **25 分割**の検定になる。

- N = 654（662 smooth − inconsistent 8 個）。
- exact 予測: `E_C = N · |C| P_C(2)/(51840·16)`。
- size 比例: `E_C = N · |C|/51840`。
- 4000 回の多項モンテカルロで TV・χ² の p 値。

## 結果

| | TV | χ² | df | p_tv | p_χ² |
|---|---|---|---|---|---|
| **exact** | **0.0539** | **14.3** | 17 | **0.3752** | **0.5855** |
| size 比例 | 0.2720 | 274.9 | 24 | 0.0000 | 0.0000 |

- **25 類のうち 16 類を観測**（9 類は 0 観測）。0 観測の 9 類のうち **7 類は `P_C(2)=0`**
  （exact の予測どおり）。残り 2 類は `(2, 2^6 1^15, t=5)`（サイズ 36）と
  `(2, 2^12 1^3, t=1)`（サイズ 540）で、exact 期待値は小さく、0 観測と矛盾しない
  （後者は期待 0.9）。
- 大きい残差（exact 予測比）: `[6,6,6,2,2,2,1,1,1]` trace 2: **45 対 34.1 (z 1.87)**、
  `[6,6,3,3,2,2,2,2,1]` trace 0: 21 対 30.7 (z −1.74)、`[5^5 1^2]` trace 2: 95 対 81.8 (z 1.47)。
  |z| の最大は 1.87 で、クラス別でも系統的なずれは見えない。

**クラス解像度 (25 分割) でも exact formula は整合**し、size 比例は強く棄却される。

## 検証

- ゲート `CLSF2/*`、テスト `ClassLevelF2Tests`。

## 限界

- q=2 のみ（クラス別の分類を保存している census は q=2 だけ。q=3–5 は bucket レベルのみ）。
- N=654。観測 16 類のうち 9 類は 0 観測なので、残りの類の予測は弱い検定。
