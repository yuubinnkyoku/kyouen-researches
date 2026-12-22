---
id: K2918
title: "大きい q の trace 検定 — q=13 (N=187) は exact と整合 (TV .0714 p .23)、q=11 は 3 標本 N=815 で軽い緊張が残る (TV .0664 p_tv .0007; t=1 少なめ t=0,2 多め)。batch2 は p .82、均質性 χ² 14.16/df 10"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- trace-level census over F_11 and F_13
- a mild tension with the exact formula at q=11
relations:
- type: extends
  target: K2907
  note: "trace レベル census を q=2..7 から q=11,13 に拡張。q≤7 は整合だった"
- type: depends_on
  target: K2910
  note: "exact trace 予測 = sum_{C: trace=t} |C|P_C(q)/(51840q^4)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_trace_big.py
  role: solver
  note: "q=11 300 標本 (N=270), q=13 200 標本 (N=187)。#X(F_q) から t1"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/census_trace_11b.json
  role: data
  note: "q=11 第2標本 (seed 2222): N=266"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/census_trace_11c.json
  role: data
  note: "q=11 第3標本 (seed 3333): N=279"
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_trace_big_summary.py
  role: solver
  note: "3 標本の統合・均質性・q=13 → output/census_trace_big_summary.json"
---

## 方法

`K2907`/`K2911` の trace census は q ≤ 7 までだった。より大きい素体 q=11, 13 で
out-of-sample 検定を行った（`census_trace_big.py`, `census_trace_big_summary.py`）。

- q=11: `#X(F_11)` = 1464 点 → `t_1 = (n−122)/11`。300 標本 × 3 (seeds 1111, 2222, 3333) →
  滑らか 270, 266, 279。q=11 の第2・第3標本は `census_trace_11b.json` / `census_trace_11c.json`。
- q=13: `#X(F_13)` = 2380 点 → `t_1 = (n−170)/13`。200 標本 → 187 滑らか。
- 滑らかさは `exact_smooth` の Buchberger 判定（p が素数のとき）。
- exact 予測は `Σ_{C: trace=t} |C| P_C(q)/(51840 q⁴)`（`K2910`）、size 比例と比べる。MC 3000 回。

## 結果

### q=11（3 標本）

| 標本 | N | TV | χ² (df 8) | p_tv | p_χ² |
|---|---|---|---|---|---|
| 1 (1111) | 270 | 0.1182 | 18.8 | 0.0010 | 0.0243 |
| 2 (2222) | 266 | 0.0307 | 3.0 | **0.8203** | 0.8420 |
| 3 (3333) | 279 | 0.0831 | 9.3 | 0.0293 | 0.2243 |
| **統合** | **815** | **0.0664** | **16.3** | **0.0007** | **0.0317** |

- 3 標本の均質性: χ² = 14.16 (df 10) → 同じ分布とみてよい。
- 統合で exact と**軽いずれ** (p_tv .0007, p_χ² .032)。内訳: `t=1` 276 対 323.2 (z −2.6)、
  `t=0` 215 対 189.0 (z +1.9)、`t=2` 227 対 205.5 (z +1.5)。size 比例でも TV .0744, p 0 で
  同様にずれる。
- batch2 は非常によく合う (p .82)。batch1・batch3 がずれる。
- **滑らか率は予測と一致**: 815/900 = .9056 対 予測 .9008 (z 0.48)。曲率や判定器全体が
  おかしいわけではない。

### q=13

- N=187: TV **0.0714**, χ² **22.0** (df 8), **p_tv 0.2300**, p_χ² **0.0137**;
  size 比例 .0762, p_tv .1697。
- χ² は小さな期待値のセル (`t=-2`: 2 対 0.4、`t=5`: 1 対 0.1) で押し上げられている。
  TV は整合的。

## 解釈

- **q=13 は問題なし。q=11 の trace 分布に軽いが統計的に無視できないずれがある。**
- 原因は不明。候補: (a) 多数の検定のうちの偶然 (p .0007)、(b) p=11 での滑らかさ判定器や点数計算の
  何か。ただし滑らか率は予測と完全一致なので、判定器が系統的に変というわけではない。
- exact formula 自体は和則・ゼロ類・q≤7 の多数の整合性で強固。**要追試の異常**として記録する。

## 検証

- ゲート `BIGQ/*`、テスト `BigQTraceTests`。

## 限界

- q=11: 3 標本 N=815、q=13: 1 標本 N=187 のみ。
- trace (9 値) のみ。class-level ではない。

## 追記 (K2926)

第5標本 (N=260) を追加し、3 エンジン一致 (300 形式, 0 disagreement) も確認した。
5 標本統合 N=1346 では TV .0437, p_tv .010, p_χ² .113 に緩んだ。新標本自身は p .775 で整合。
