---
id: K1853
title: b=7 列 m=12,13 下界更新（K_circ(2,7,12) ≥ 29・K_circ(2,7,13) ≥ 30・検証済み witness・チェーン停止後に greedy が予算−2 に到達）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, lower-bound, column-sweep, b7-column, greedy-witness, embedding-extension, catalog-check]
aliases: [circ 2 7 12 at least 29, circ 2 7 13 at least 30, b7 column lower bounds m12 m13, chain stops at m13 greedy reaches budget minus 2]
relations:
- type: depends_on
  target: K1755
  note: 予算上界 K_circ(2,b,m) ≤ min(m+3b−2, 6b)。b=7: m=12 → 31・m=13 → 32（cap 42 未満）
- type: extends
  target: K1852
  note: 同一セッション (round19) の b=7 列スイープ。(2,7,9)=27 決定に続き列の tail 側下界を更新
- type: related
  target: K1846
  note: b=6 列 m=10..18 下界更新と相同のスイープ。b=6 の「チェーン停止後に greedy が予算−2 に到達」(m=15..18) と同じパターンが b=7 m=13 でも出現
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_12_29.json
  role: data
  note: 29点 witness（埋め込み完全 k=2 拡張で発見・27点 (2,7,9) decide witness + 139=(1,6,9) + 167=(1,6,11)）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_7_12_29.json
  role: verifier
  note: catalog-free Fraction 検査 C(29,4)=23,751 組 0 違反・safe
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_13_30.json
  role: data
  note: 30点 witness（greedy T=30・seed 2713004・warm 29点・reached_target・full-catalog 再検証済み）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_7_13_30.json
  role: verifier
  note: catalog-free Fraction 検査 C(30,4)=27,405 組 0 違反・safe（JS ツールチェーン非依存の独立検証）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/greedy_2_7_13_T30_r19_report.json
  role: data
  note: greedy レポート（best_size=30・reached_target: true・complete: true・wall 15.1s）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_7_11.json
  role: verifier
  note: (2,7,11) カタログ独立検証 PASS（n=154・72,474 禁止組・22,533,126 subset 双方向差分 0）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_7_12.json
  role: verifier
  note: (2,7,12) カタログ独立検証 PASS（n=168・91,310 禁止組・32,018,910 subset 双方向差分 0）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_7_13.json
  role: verifier
  note: (2,7,13) カタログ独立検証 PASS（n=182・113,009 禁止組・44,224,635 subset 双方向差分 0・09:54Z）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: round19 セクション（b=7 m=11,12,13 スイープの全結果・陰性データ含む）
- path: research/log/2026-12-08-dimcirc-worklist-round19-t28-279-takeover-b7-m11-m12.md
  role: log
  note: round19 log（スイープの実行記録・構造観察）
scope: >-
  共円4点ゲームの 3D 箱 B(2,7,12)・B(2,7,13) の容量下界が検証済み
  witness により更新されたこと（K_circ(2,7,12) ≥ 29・K_circ(2,7,13) ≥ 30）、
  埋め込みチェーンが m=13 で停止した後に greedy が予算−2 の 30点
  witness に到達したこと（(2,5,19)・(2,6,15) と同じパターン）、
  および付随する陰性結果（m=11 埋め込みルート完全陰性・greedy
  m=10,11,12 陰性・カタログ独立検証 2 セル PASS）。
---

## 命題

1. **K_circ(2,7,12) ≥ 29。** B(2,7,12) 内の 29点 witness
   （`witness_2_7_12_29.json`）。構成: (2,7,9) の 27点 decide witness
   （round15）の id 保存埋め込みに 139=(1,6,9)（z=9 層）を足した 28点
   集合（= witness_2_7_10_28・round14）を B(2,7,12) に埋め込み、
   extend_any.js の完全 k=2 拡張で 167=(1,6,11) を追加。
   catalog-free Fraction 検査（witness_check.py・JS 非依存）で
   C(29,4)=23,751 組すべて非禁止（0 違反）。
   列状態: {29, 30, 31}（予算 [K1755] min(12+19, 42)=31・従来下界 28）。
2. **K_circ(2,7,13) ≥ 30。** B(2,7,13) 内の 30点 witness
   （`witness_2_7_13_30.json`・greedy_2bm_T2 T=30・seed 2713004・
   warm: 29点 witness・reached_target: true・witness_reverified_full_catalog:
   true）。catalog-free Fraction 検査で C(30,4)=27,405 組 0 違反
   （`wcheck_2_7_13_30.json`・第 2 系統による独立検証）。
   列状態: {30, 31, 32}（予算 32・従来下界 29）。
   予算−2 までの witness 到達は b=5 (m=17,18 → 29 = cap 30 − 1 帯の
   外側)・b=6 (m=15..18) に続き 3 列目のデータポイント。

## 構造観察（有限・観察）

- 29点 witness は 27点 + 139 (z=9) + 167 (z=11) で **z=10 層を飛ばす**。
  b=5 チェーンの「addable は常に最新 z 層のみ」（round17・有限観察）の
  対照データ: super-box の addable は「新しい層」だが直前の層とは限らない。
- 29点 witness は B(2,7,13) 内で**極大**（addable 0・k=1..2 完全陰性）。
  埋め込みチェーンは m=13 で停止するが、greedy は別ルートで 30点に到達。
  「チェーン停止 ≠ 予算近傍の上限」は (2,5,19)（チェーン m=13 停止 →
  greedy 30）・(2,6,15) と同じパターン（ヒューリスティックな greedy
  到達・チェーンの完全列挙陰性は基底相対）。
- 139・167 は同じ縦線 (x,y)=(1,6) 上（id 13+14z・z=9, 11）。

## 付随する陰性結果（ヒューリスティック・基底相対）

- (2,7,11): 28点 witness は B(2,7,11) 内で極大・27点 witness×2 の
  addable は 139 のみ・k=2 完全陰性 → 埋め込みルートでは 29点に届かない。
  greedy T=29（seed 2711001・200k restarts）best=28。列状態 {28,29,30} 不変。
- (2,7,10): greedy T=29（seed 2710002・200k・warm 28点）best=28 → {28,29} 不変。
- (2,7,12): greedy T=30（seed 2712003・200k・warm 29点）best=29
  （30点は witness ルートで既に確保済みのため探索上の陰性のみ）。
- カタログ独立検証: cat_2_7_11.json・cat_2_7_12.json・cat_2_7_13.json
  とも catalog_check.py（Python Fraction・JS とコード非共有）で
  双方向差分 0（PASS・(2,7,13) は 44,224,635 subset・09:54Z 追加検証）。

## エピステミック状態

- 下界主張は witness の存在 + catalog-free 幾何検査による厳密主張。
  陰性結果は seed 1 本の greedy（ヒューリスティック・非証明）または
  基底相対の完全列挙（全称主張ではない）。
- 標準 11×11 空盤・19 roots・全 closure class は全時点 UNKNOWN・
  verdict 不消費（本項は dimcirc 列の下界更新であり 11×11 の裁定ではない）。
