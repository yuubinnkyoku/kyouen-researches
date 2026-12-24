---
id: K3169
title: "**36 GQ(3,3) spreads と36 double sixes は W(E6)-同型**: 25 類の代表元について **spreads の固定点数 = ds36 の固定点数** (permutation characters 完全一致; 値 [0×8,1×4,2×3,3×2,4×2,6×2,8,12,16,36])。両者とも W(E6) の single orbit36 (K3168; double sixes は K3069) で、order1440 の stabilizer を持つので、**W(E6)-同変な bijection (36 spreads ↔36 double sixes) が存在**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the permutation characters of W(E6) on the 36 spreads and on the 36 double sixes are equal"
- "there is a W(E6)-equivariant bijection between the 36 GQ(3,3) spreads on the 40 parallel classes and the 36 double sixes"
- "both 36-element sets are transitive W(E6)-sets with stabilizer order 1440"
- "fixed counts for the 25 classes on spreads = on ds36: [0^8,1^4,2^3,3^2,4^2,6^2,8,12,16,36]"
relations:
- type: extends
  target: K3168
  note: "36 spreads の W-set 構造を36 double sixes と同定"
- type: extends
  target: K3167
  note: "GQ(3,3) spread と cubic surface double sixes の対応"
- type: extends
  target: K3166
  note: "parallel class graph の spread; ds36 は K3069"
- type: related
  target: K3069
  note: "36 double sixes の W-action / fixed counts を使用"
- type: related
  target: K3064
  note: "double sixes = partner sixer pairs の同定"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gq33_spreads_double_sixes.py
  role: solver
  note: "25 類代表元を (order,trace,lines cycle) で同定し、36 spreads の固定点数と ds36 fixed count を比較"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq33_spreads_double_sixes.json
  role: data
  note: "spread_fixed_counts, double_six_fixed_counts, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gq33_spreads_double_sixes.log
  role: log
  note: "実行ログ: equal True/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ33DSISO/* ゲート (追加予定)"
---

## 設定

K3168 の36 GQ(3,3) spreads と、36 double sixes (ds36) は、ともに W(E6) の
single orbit36 (stabilizer1440)。両者の **permutation character** を25類の代表元で
計算して比較する。有限群では transitive G-set G/H の permutation character が
等しい ⟺ H が共役 ⟺ G-同型。

## 結果 (gq33_spreads_double_sixes.py)

- 25類代表元を (order, trace, lines cycle type) で同定 (25/25)。
- **spreads の固定点数 = ds36 の固定点数** が全25類で一致。
  - fixed counts の multiset: `[0×8, 1×4, 2×3, 3×2, 4×2, 6×2, 8, 12, 16, 36]`
    (25値; 合計は25類に対する値)。
- よって **36 spreads と36 double sixes は isomorphic W(E6)-sets**:
  **W(E6)-同変な bijection が存在** (explicit 写像は未構成)。
- 検証: 25 reps, 36 spreads, permutation characters equal — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3069/K3168 と整合)。

## 検証

- ゲート `GQ33DSISO/*` (run.py)、テスト `GQ33SpreadDoubleSixTests`。

## 限界

- 同型は permutation character 一致からの存在証明; explicit equivariant bijection は
  未構成。
- 独立検証は未依頼。
