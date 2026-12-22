---
id: K2926
title: "q=11 の再検 — 3 エンジン (buchberger/grevlex/linear) は 300 標本で完全一致 (0 disagreement) で判定器バイアスなし。新無作為 N=260 標本は exact と整合 (TV .0333 p .775)。5 標本統合 N=1346 で TV .0437 p_tv .010 (χ² p .113; 均質性 χ² 27.1/df 24) — 軽い緊張は残るが弱まった"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "q=11 recheck: three smoothness engines agree; a fresh sample fits; combined tension weakens"
relations:
- type: extends
  target: K2918
  note: "q=11 の trace 緊張 (4 標本 N=1086) の追試"
- type: extends
  target: K2919
  note: "第 4 標本まで。第 5 標本とエンジン一致検証を追加"
- type: depends_on
  target: K2910
  note: "exact trace prediction sum_C trace=t |C|P_C(q)/(51840q^4)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/q11_engine_agreement.py
  role: verifier
  note: "300 標本で buchberger/grevlex/linear を比較し、同時に t1 ヒストグラムを取得"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/q11_engine_agreement.json
  role: data
  note: "verdict_patterns TTT 260 / FFF 40, disagreements 0; fresh sample stats"
- path: research/experiments/w3q-sixer-stabilizer-20261218/q11_combined_all.py
  role: solver
  note: "5 標本統合 → output/q11_combined_all.json"
---

## 1. 3 エンジンの一致 (q=11) — 判定器バイアスはない

`exact_smooth` の 3 エンジン（`buchberger`, `grevlex`, `linear`）で q=11 のランダム 300 形式を
判定: **TTT 260, FFF 40、disagreement 0**。滑らかさ判定のばらつきが q=11 の緊張の原因では
ない。（3 エンジンのどれも 1 つの形式あたり 0.03–0.08 秒。）

## 2. 新しい無作為標本 (N=260) — exact と整合

同じ 300 標本 (seed 12221) の滑らかな 260 個で t1 を数えた:

- hist `{−1:13, 0:56, 1:108, 2:68, 3:14, 4:1}`、**TV 0.0333, χ² 2.2, p_tv 0.7753** → 整合。

## 3. 5 標本の統合 (N=1346)

Ns = 270, 266, 279, 271, 260（第5 = engine 検証サンプル）→ **N=1346**。

| | TV | χ² (df 8) | p_tv | p_χ² |
|---|---|---|---|---|
| **exact** | **0.0437** | 12.0 | **0.0100** | **0.113** |
| size 比例 | 0.0517 | 15.8 | 0.0013 | 0.062 |

- 5 標本の均質性: χ² 27.1 (df 24)。
- 前回 (4 標本 N=1086) は TV .0548, p_tv .0020, p_χ² .0607 だった → **第5標本を足すと
  p_tv .0100, p_χ² .113 に緩んだ**。
- 残差は `t=1` 487 対 533.8 (z −2.6)、`t=2` 375 対 339.5 (z +2.4)、`t=0` 330 対 312.1 (z +1.0)。
- 新しい標本自身はよく合い (p .78)、エンジンも完全一致 → 「q=11 で系統的にずれる」証拠は弱まった。

## 結論

q=11 の軽い緊張は **p_tv .01 まで弱まり**、χ² では p .11。明確な原因（判定器バイアス等）は
見つからず、**統計揺れの可能性が高い**。記録は残す（要追試）。

## 検証

- ゲート `Q11ENG/*`、テスト `Q11EngineTests`。

## 限界

- 5 標本 N=1346。p_tv .01 はまだ完全には落ち着いていない。

## 追記 (K2927)

第6標本 (N=264) を追加 → 6 標本統合 N=1610: exact TV .0414, p_tv .005, p_χ² .066
(均質性 χ² 35.26 / df 30)。第6標本自身は p .152 で整合。軽い緊張は残った。
