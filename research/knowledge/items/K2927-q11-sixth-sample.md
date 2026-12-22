---
id: K2927
title: "q=11 第6標本 (N=264, exact TV .0659 p .152) — 6 標本統合 N=1610 で TV .0414 p_tv .005 (χ² p .066; 均質性 χ² 35.3/df 30)。軽い緊張は残る (t=1 z −2.2, t=2 z +2.2)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- a sixth q=11 trace sample and the six-sample combined test
relations:
- type: extends
  target: K2926
  note: "5 標本 (N=1346) に第6標本を追加 → N=1610"
- type: depends_on
  target: K2910
  note: "exact trace prediction"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/q11_sixth_sample.py
  role: solver
  note: "300 標本 (seed 55555) → 264 滑らか; 5 標本統合と合わせて 6 標本統合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/q11_sixth_sample.json
  role: data
  note: "第6標本の hist と exact/prop 統計、combined6"
---

## 第6標本

q=11 の trace 標本をもう 1 つ: 300 形式 (seed 55555) → **264 滑らか**。

- hist: `{−1: 21, 0: 66, 1: 95, 2: 75, 3: 7}`（`output/q11_sixth_sample.json`）
- exact: **TV 0.0659, χ² 7.9, p_tv 0.152, p_χ² 0.3193** → 整合。

## 6 標本統合 (N=1610)

Ns = 270, 266, 279, 271, 260, 264 → **N=1610**。

| | TV | χ² (df 8) | p_tv | p_χ² |
|---|---|---|---|---|
| **exact** | **0.0414** | 13.6 | **0.005** | **0.0663** |
| size 比例 | 0.0486 | 17.3 | 0.0007 | 0.049 |

- 6 標本の均質性: χ² 35.26 (df 30) → 問題なし。
- 残差: `t=1` 582 対 638.6 (z −2.24)、`t=2` 450 対 406.1 (z +2.18)、`t=0` 396 対 373.3 (z +1.18)。
- 5 標本 (N=1346) では p_tv .010 / p_χ² .113 だった。第6標本はそれ自身整合 (p .152) だが、
  統合では p_tv .005 / p_χ² .066 と**軽い緊張は残る**（第5標本の緩和は続かなかった）。

## 解釈

- 6 標本中、第1・第3・第6 がやや外れ、第2・第4・第5 は整合。統合では `t=1` が約 2σ 低く
  `t=2` が約 2σ 高い。
- 判定器の 3 エンジンは完全一致 (K2926) であり、原因不明のまま。**「要追試の軽い異常」**として
  記録を続ける。exact formula の他の検証 (和則・class-level q=2,3・#lines 等) はすべて整合。

## 検証

- ゲート `Q11SIX/*`、テスト `Q11SixthTests`。

## 限界

- N=1610。p_tv .005 は「揺れ」と言い切るにはやや小さく、系統誤差の可能性も残る。
