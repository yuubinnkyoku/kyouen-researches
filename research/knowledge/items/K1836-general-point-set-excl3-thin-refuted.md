---
id: K1836
title: K1834定理3（全類サイズ≤3⟹count m−1⟹count m−3）の反証と薄類内反例の完全分類 — 対角二重単独極値（DC構造）⟺薄類反例（証明付き）・第4 witness P10（m=10・スペクトラム[0,m]∖{m−3}）・薄類m=10反例は18圧縮類行列=6二面体類型（完全列挙）・周辺類≤3緩和版も否定・m=11のr=7側はwitness LONE7で実在示し・6×6完全列挙6,200万検査で同値性違反0
kind: proposition
status: proved
topics:
- geometry
aliases: [thin-class excl3 refutation, DC structure, diagonal double lone corners, K1834 theorem 3 refuted]
relations:
- type: refutes
  target: K1834
  note: K1834 定理3「全 x類・全 y類サイズ ≤ 3 ⟹ count m−1 ⟹ count m−3（矩形窓）」を反例で否定。witness P10（m=10・全類 ≤ 3・スペクトラム {0..6,8,9,10} で 7=m−3 のみ欠落）。「反例は必ずサイズ ≥ 4 の類を持つ」タイトness主張も否定（P10 の最大類は 3）。K1834 定理1・定理2（m*=10）は不影響（P10 は第4の非同型 m=10 witness として追加）
- type: related
  target: K1833
  note: 予想3の決着は K1834 のまま。本項は「正しい修正版」の境界を確定: 薄類では DC構造（対角二重単独極値+第2類=3）があるときちょうど含意が破れる
- type: related
  target: K1829
  note: 補題B'（任意窓で count m−1 ⟺ 単独極値）の両方向を明示的に使用。剥離補題C（K1834経由）が⟹方向証明の主武器
- type: related
  target: K1830
  note: lo円補題1（類サイズ 0/2・接点のみ1）はDC構造を排除する（対角2隅+第2類3が円では起これない）ため、lo円の m−1⟹m−3 は定理T3の帰結として再説明可能
artifacts:
- path: research/experiments/general-point-set-excl3-thin-20261208/README.md
  role: proof
  note: 定理T1（K1834定理3反証・witness P10）・定理T2（DC構造十分条件・証明）・定理T3（薄類内 反例⟺DC構造・証明）・補題L10（m=10 は r,s≤6 で全数列挙可能）・ケースA/B・第2類解析・witness・族の構造、事故記録の正本
- path: research/experiments/general-point-set-excl3-thin-20261208/scripts/thin_excl3_check.py
  role: verifier
  note: Python 主系。witness スペクトラル2方法一致・5×5 完全列挙 m=5..11（Gosper・プレフィルタ薄類∧単独極値）で m≤9 反例0 の再確認と薄類内同値性検証・thin 反例全数リスト
- path: research/experiments/general-point-set-excl3-thin-20261208/scripts/thin_excl3_indep.js
  role: verifier
  note: JS 独立実装（仕様のみ再実装）。6×6 完全列挙 m=10,11（行mask DFS・割り当てなし葉パイプライン）。m=10: 148,284,540 薄類行列・28,879,332 検査・薄類反例 128・同値性違反 0
- path: research/experiments/general-point-set-excl3-thin-20261208/output/thin_excl3_check_out.json
  role: data
  note: 主系全出力（witness・族・5×5 m=5..11 完全列挙・thin 反例リスト）
- path: research/experiments/general-point-set-excl3-thin-20261208/output/thin_excl3_indep_out.json
  role: data
  note: JS 全出力（witness・6×6 m=10,11 列挙・thin 反例リスト）
---

# K1834定理3の反証と薄類内反例の完全分類（DC構造定理）

## 命題

1. **定理T1（反証）**: K1834 定理3は偽。薄類（全 x類・全 y類サイズ ≤ 3）
   で count m−1 を実現し count m−3 を実現しない点集合が存在する。
   最小は m = 10:
   **P10 = {(0,0)} ∪ ({1,2,3}²∖{(2,2)}) ∪ {(4,4)}**
   （x類・y類サイズ (1,3,2,3,1)、スペクトラム {0,1,2,3,4,5,6,8,9,10}、
   7 = m−3 のみ欠落）。P10 は K1834 witness W10/W10B/W10C と
   類サイズ多重集合が異なる第4の非同型 m=10 witness。
2. **定理T2（DC構造十分条件・証明付き）**: 4端類がすべて単独で
   対角隅配置（x_min 側点 p と x_max 側点 v の y が両端で交差しない
   対角）かつ4つの第2類がすべて ≥ 3 なら、フレームサイズは
   {0,1,2} ∪ [4,m] に限られ反例（m−1 と m−2 は実現）。
   薄類を要求しない（内部類は任意）。
3. **定理T3（薄類完全分類・証明付き）**: 薄類では
   **反例 ⟺ DC構造（第2類 = 3 ちょうど）**。
   帰結: K1834 定理3の正しい修正版は「薄類かつDC構造なしなら含意は真」。
   前実験残課題②（周辺類のみ ≤ 3 への緩和）も否定: P10 の周辺類は
   すべてサイズ1。
4. **系C10（薄類 m=10 反例の完全分類・機械実測）**: 6×6 完全列挙により
   薄類 m=10 反例は圧縮類行列で **ちょうど18個・二面体同型でちょうど6類型**
   （グリッド実現 128 = 各行列が C(6,r)·C(6,s) 個の実現を持つことで整合。
   5×5 内は P10 とその鏡映の2集合のみ）。m=11 は r,s ≤ 6 の範囲で
   130 行列・22 類型（r=7 側は witness LONE7 と証明が担保）。
5. **補題L10**: 薄類 m=10 反例は x類・y類の個数 r,s ∈ {5,6}。
   ゆえに 5×5+6×6 完全列挙は薄類 m=10 反例の全数を網羅する。

## 証明の骨格

⟹（反例ならDC構造）: WLOG 単独極値 p ∈ X_1。薄類+D2（b=|X_r|∉{2,3}）
より X_r = {v}。t（p の y類位置）が内部（2 ≤ t ≤ s−1）なら c=d=1 となり
剥離補題C(p,w,z)/C(p,w,v) が常に frame 3 を顕在化させ矛盾
（ケースA不可能）。よって t ∈ {1,s}。t=1 では d=1・Y_s={v}（でないと
C(p,z,v)）、c=3 は B=Y_1=3 で frame 3、c=2 は C(p,w,v) で frame 3、
よって c=1: **p, v は対角の二重単独極値**。第2類は =1 が剥離、=2 が
ストリップ和 3（λ_2, ρ_{r−1}=2+1, β_2, τ_{s−1}）でそれぞれ frame 3 を
顕在化するためすべて ≥ 3、薄類で = 3。
⟸（DC構造なら反例）: ストリップサイズは {1}∪[4,∞) に限られ、
サイズ1のストリップは X_1={p}, X_r={v}, Y_1={p}, Y_s={v} のみ。
フレームは ≥4 のストリップを含めばサイズ ≥ 4、含めなければ {p,v} の
部分集合でサイズ ≤ 2。frame 3 は存在し得ない。

## 機械検証（2独立実装・fail-closed）

- witness・族: Python 主系と JS 独立実装が2方法ずつ（類ブロック累積和・
  整数窓直接スキャン）で完全一致。P10・DC(3,3)・RING(3)・BLOCK_EX・
  BLOCK_EX2・LONE7（r=7,s=5 の薄類 m=11 DC構造・6×6 の外側の実在例）
  はすべて薄類・反例・DC構造・欠落 {m−3}。THICK_VARIANT は陰性対照
  （対角二重単独極値だが y 側第2類 2 → 全フレーム実現・反例でない）:
  定理T2の第2類 ≥ 3 条件の必要性の実例。
- 5×5 完全列挙 m=5..11: m ≤ 9 反例 0（K1834 定理2の独立再確認）・
  薄類内同値性違反 0・m=10/11 の 5×5 内反例は P10（+中心点）とその
  鏡映の2集合ずつ。
- 6×6 完全列挙 m=10（全数網羅）: 148,284,540 薄類グリッド行列を列挙し
  28,879,332 集合をフル検査、**薄類反例 128 グリッド = 18 圧縮類行列
  = 6 二面体類型・同値性違反 0**。m=11 は r,s ≤ 6 の部分網羅で
  320 グリッド = 130 行列 = 22 類型・違反 0。
- K1834 witness W10/W10B/W10C と P10 の類サイズ多重集合は
  すべて異なる（非同型性）。

## 限界

- 一般（非薄類）反例の完全分類は open（b ≥ 4 型・W10B 型 c,d ≥ 4 分岐）。
- m=11 の完全列挙は未実施（r,s ≤ 6 の 130 行列は部分網羅。
  r = 7 側は LONE7 witness と定理T3の証明が存在を担保するが、
  7×7 列挙による全数実測は今後課題）。
- 系C10の「類型」は圧縮類行列の二面体同型（行反転・列反転・転置）による
  分類であり、点集合としての完全同型判定（類の非一様な再配列込み）は
  別概念であることに注意。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py
  未実行（repo全体未取得・慣例開示）・パソコン到達不可（scheduled task 実行）。
