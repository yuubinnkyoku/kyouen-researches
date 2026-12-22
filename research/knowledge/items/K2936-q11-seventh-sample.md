---
id: K2936
title: "q=11 第7標本 (N=545) は exact と整合 (TV .0423, p .220)。7 標本統合 N=2155 で TV .0295, p_tv .0363, p_χ² .153, 均質性 χ² 46.25/df36 — 緊張はさらに弱まった"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- seventh q=11 trace sample eases the tension further (p_tv .036 at N=2155)
relations:
- type: extends
  target: K2927
  note: "6 標本 N=1610 に第7標本 (600 形式) を追加 → N=2155"
- type: depends_on
  target: K2910
  note: "exact trace prediction"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/q11_seventh_sample.py
  role: solver
  note: "600 標本 (seed 77777) → 545 滑らか; 6 標本統合と合わせて combined7"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/q11_seventh_sample.json
  role: data
  note: "hist, exact/prop 統計, combined7 (N=2155, homogeneity 46.25/36)"
---

## 第7標本

q=11 で 600 形式 (seed 77777) → **545 滑らか**。

- exact: **TV 0.0423, χ² 13.4, p_tv 0.2197, p_χ² 0.0747** → 整合。
- 7 標本の均質性: χ² 46.25 (df 36)。

## 7 標本統合 (N=2155)

Ns = 270, 266, 279, 271, 260, 264, 545。

| | TV | χ² (df 8) | p_tv | p_χ² |
|---|---|---|---|---|
| **exact** | **0.0295** | 10.9 | **0.0363** | **0.1527** |
| size 比例 | 0.0362 | 14.5 | 0.0033 | 0.0817 |

- 残差 (Poisson z): `t=1` 802 対 854.8 (z −1.81)、`t=2` 601 対 543.6 (z +2.46)、他は |z|<1。
- **統合 p_tv の推移**: N=815 .0007 → 1086 .002 → 1346 .010 → 1610 .005 → **2155 .036**。
  第7標本で緊張はさらに弱まった (χ² では p .153)。

## 解釈

- q=11 の trace の軽い緊張は、7 標本 N=2155 で **p_tv .036 / χ² p .153** まで薄れた。
- 6 標本時点の p_tv .005 は第7標本 (整合的、p .22) で緩和 → 統計揺れの可能性が高い。
- それでも p_tv .036 は完全に無視できる水準ではないので、「要観察」として記録は残す。

## 検証

- ゲート `Q11SEV/*`、テスト `Q11SeventhTests`。
