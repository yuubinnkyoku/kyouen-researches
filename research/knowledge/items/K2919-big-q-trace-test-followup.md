---
id: K2919
title: "大 q の trace 検定 (続): q=17 (N=96)・q=19 (N=57) は exact と整合、q=11 第4標本 (N=271) も整合 (TV .0447 p .498)。q=11 の 4 標本統合 N=1086 は TV .0548 p_tv .002・χ² p .061・均質性 χ² 21.51/df 21 で軽いずれが残る"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "further large-q trace samples: q=17, q=19 and a fourth q=11 batch"
- the q=11 tension after four batches
relations:
- type: extends
  target: K2918
  note: "K2918 の q=11 緊張 (3 標本 N=815) の追試。第4標本・q=17,19 を追加"
- type: depends_on
  target: K2910
  note: "exact trace 予測 sum_{C: trace=t}|C|P_C(q)/(51840q^4)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_trace_big2.py
  role: solver
  note: "q=17 100 標本 (N=96), q=19 60 標本 (N=57), q=11 第4標本 300 標本 (N=271)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/census_trace_big2.json
  role: data
  note: "上記のヒストグラムと exact/比例 統計"
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_trace_big2_summary.py
  role: solver
  note: "4 標本統合・均質性 → output/census_trace_big2_summary.json"
---

## 動機

`K2918` で q=11 の trace 分布に軽いずれ (3 標本 N=815, p_tv .0007) が見つかった。q=13 は整合。
(1) 他の大きい q でも同様のずれが出るか (q=17, 19)、(2) q=11 の第4標本を追加、
を検定した。

## 結果: 新しい q

| q | N | exact TV | χ² (df 8) | p_tv | p_χ² |
|---|---|---|---|---|---|
| 17 | 96 | 0.0809 | 8.3 | **0.4060** | 0.2377 |
| 19 | 57 | 0.0972 | 3.0 | **0.5070** | 0.7383 |
| 11 (batch4) | 271 | 0.0447 | 3.4 | **0.4977** | 0.7647 |

- q=17, 19 は exact と整合（ただし N=96, 57 で検出力は低い）。
- **q=11 第4標本 (seed 4444) も整合** (p .50)。

## q=11 の 4 標本統合

| | N | TV | χ² (df 8) | p_tv | p_χ² |
|---|---|---|---|---|---|
| exact | 1086 | **0.0548** | 14.2 | **0.0020** | **0.0607** |
| size 比例 | 1086 | 0.0628 | 17.9 | 0.0003 | 0.0397 |

- 標本 N: 270, 266, 279, 271 (計 1086)。**均質性 χ²=21.51 (df 21)** → 4 標本は同じ分布。
- 残差: `t=1` 379 対 430.7 (z −2.5)、`t=2` 307 対 273.9 (z +2.0)、`t=0` 274 対 251.9 (z +1.4)。
- **4 標本中 b1, b3 がずれ、b2, b4 は整合**。統合では軽いずれが残る (p_tv .002, χ² p .061)。

## 解釈

- **q=17, 19 が整合**なので「大きい q で系統的にずれる」わけではない。
- q=11 の軽いずれは 4 標本統合でも残る (p_tv .002)。ただし χ² では p .061 と境界的で、
  効果量 TV .055 は小さい。統計揺れの可能性は残るが、要追試の異常として記録。
- exact formula 自体は和則・ゼロ類・多数の q の整合性で強固。

## 検証

- ゲート `BIGQ2/*`、テスト `BigQ2Tests`。

## 限界

- q=17, 19 は N が小さい (96, 57)。q=11 は 4 標本 N=1086。
- trace (9 値) のみ。

## 追記 (K2926)

第5標本 (N=260, seed 12221) を追加。5 標本統合 N=1346: exact TV .0437, p_tv .010, p_χ² .113
(前回 4 標本では .0548 / .0020 / .0607) → 緊張は弱まった。同じ標本で 3 エンジン一致も確認 (0 不一致)。
