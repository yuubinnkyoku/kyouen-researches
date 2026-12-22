---
id: K2939
title: "q=11 第8標本 (N=539, TV .0653 p .015) を追加 → 8 標本統合 N=2694: exact TV .0232, p_tv .0897, p_χ² .361 (size 比例 .0205/.162 も整合) → 軽い緊張は解消。均質性 χ² 68.57/df49 (p≈.04) はやや低め"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "eighth q=11 trace sample: the tension is resolved at N=2694"
relations:
- type: extends
  target: K2936
  note: "7 標本 N=2155 に第8標本を追加 → N=2694"
- type: depends_on
  target: K2910
  note: "exact trace prediction"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/q11_eighth_sample.py
  role: solver
  note: "600 標本 (seed 88888) → 539 滑らか; combined7 と合わせて combined8"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/q11_eighth_sample.json
  role: data
  note: "hist, exact/prop 統計, combined8 (N=2694, homogeneity 68.57/49)"
---

## 第8標本

q=11 で 600 形式 (seed 88888) → **539 滑らか**。

- 第8標本自身: exact TV 0.0653, χ² 16.6, p_tv .0153, p_χ² .0403 → やや外れ。
- 8 標本の均質性: χ² 68.57 (df 49)、p ≈ .04 → やや低め (第 1,3,8 標本が外れ気味)。

## 8 標本統合 (N=2694)

Ns = 270, 266, 279, 271, 260, 264, 545, 539。

| | TV | χ² (df 8) | p_tv | p_χ² |
|---|---|---|---|---|
| **exact** | **0.0232** | 7.5 | **0.0897** | **0.3613** |
| size 比例 | 0.0205 | 7.2 | 0.162 | 0.4223 |

- 残差 (Poisson z): `t=2` 732 対 679.6 (z +2.01)、`t=1` 1037 対 1068.6 (z −0.97)、他 |z|<1.3。
- **p_tv .090, χ² p .361 → exact と整合**。size 比例も整合 (.0205, p .162)。
- p_tv の推移: .0007 (N=815) → .002 → .010 → .005 → .036 (2155) → **.090 (2694)**。

## 解釈

- 8 標本 N=2694 で **q=11 の軽い緊張は解消**（exact はもはや棄却されない）。
  標本ごとの揺れは残る (8 標本中 1,3,8 がやや外れ; 均質性 p≈.04) が、統合で exact と一致。
- 以前の p_tv .0007–.005 は「軽い統計揺れ + 多重検定的なもの」だったと考えられる。
  記録は残すが、**未解決の異常とは言わない**水準になった。

## 検証

- ゲート `Q11EIG/*`、テスト `Q11EighthTests`。
