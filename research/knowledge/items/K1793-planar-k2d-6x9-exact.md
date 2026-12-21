---
id: K1793
title: 平面 K_2D(6,9)=14 の確定と k=3a−3 列挙フレームワーク（pack_enum5・3P/PS/E モード）の構築・交叉検証。(4,6) k=9 の構造仮定なしブートフォース388安全集合との完全照合で a=6 列 m=6..13 が 11,13,13,14,15,16,17,18 に完結し、線形域 K=m+5 は m=8..13 の6連続で成立
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, decision-procedure, exhaustive-enumeration, brute-force-crosscheck]
aliases: [k2d 6x9 = 14, pack_enum5, 3p mode, ps mode, empty column mode, k=3a-3 framework, a6 column complete]
relations:
- type: extends
  target: K1791
  note: k=3a−2 までの 2P/S フレームワーク（pack_enum4）を不足和3の 3P/PS/E に拡張。(4,6) 交叉検証の手法を踏襲し (6,9)=14 で a=6 列の唯一のギャップを埋め、K1791 の a=6 線形域観測（m=10..13）を m=8..13 に拡張
- type: depends_on
  target: K1758
  note: 2D 予算定理・行間対和補題（C2）・列/行キャップの必要条件を列挙の枝刈りで使用。(4,6)=9・(6,8)=13 は出版値と一致
- type: depends_on
  target: K1786
  note: a=6 列の (6,8)=13（出版済み）と接続し線形域の下端が m=8 であることを確定
artifacts:
- path: research/experiments/planar-k2d-column-exact-20261207/scripts/pack_enum5.js
  role: verifier
  note: k=3a−3 モード列挙器。3P（TRIPS=c1,c2,c3・c1<c2<c3・和≤⌊3(a−1)/2⌋）・PS（P1S=cp,cs・cp≠cs・和≤a−1）・E（EMPTC=ce・ce≤⌊(a−1)/2⌋）。T/P/2P/S は pack_enum4 と同一コード。列不足和3の分割 {1,1,1},{1,2},{3} が構造型の全体
- path: research/experiments/planar-k2d-column-exact-20261207/output/xv5/brute_46_k9_all.json
  role: data
  note: (4,6) k=9 の構造仮定なし全安全集合 388（C(24,9)=1,307,504 部分集合検査）。列構造分類: 3P型 240 + PS型 148 + E型 0（他構造ゼロ=不足和3分割の実証）
- path: research/experiments/planar-k2d-column-exact-20261207/output/xv5/xv5_summary.json
  role: data
  note: 交叉検証統括。membership+structure PASS・orbit coverage 388/388 PASS・E consistency PASS・k=10 陰性意味論 PASS・決定論性 PASS
- path: research/experiments/planar-k2d-column-exact-20261207/output/t69/out_3P_0_1_2.json
  role: data
  note: (6,9) k=15 3P (0,1,2) found:false・10,638,156 nodes。31ラン（3P 10 + PS 18 + E 3）すべて found:false・計 266,096,655 nodes → K_2D(6,9) ≤ 14
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_6x9_k14_s1.json
  role: data
  note: (6,9) k=14 SA seed 1 found:true・witness 発見（42,539 moves・高速）→ K_2D(6,9) ≥ 14
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_6x9_k14_s1.json
  role: data
  note: k=14 witness [1,4,7,8,11,16,25,30,32,39,41,42,48,52]（box [6,9,1]・id=x+6y）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_6x9_k14_s1.json
  role: data
  note: witness の catalog-free Fraction 検査。C(14,4)=1001 組・0違反・safe:true
scope: >-
  平面格子 {0..5}×{0..8} の最大安全集合サイズ K_2D(6,9)=14 の確定。
  k=3a−3=15 の列構造強制（列不足和3の分割 {1,1,1}/{1,2}/{3} = 3P/PS/E）
  と x 反射軌道被覆による完全列挙（31ラン・266,096,655 nodes・全 found:false）、
  k=14 witness の catalog-free Fraction 検査、(4,6) での構造仮定なし
  ブートフォース交叉検証（388 集合の完全照合）、および a=6 列
  m=6..13 の完結（11,13,13,14,15,16,17,18）。
---

## 主張

1. **K_2D(6,9) = 14**（新厳密値）。上界: k=15 の完全列挙。列キャップ ≤3 より
   k=3a−3=15 点安全集合の列不足 d_i = 3 − n_i ≥ 0 の和は 3 で、その分割は
   {1,1,1}（3ペア列+3トリプル列=3P）・{1,2}（1ペア列+1単独列+4トリプル列=PS）・
   {3}（1空列+5トリプル列=E）のみ。x 反射での軌道被覆:
   3P は c1<c2<c3・c1+c2+c3 ≤ ⌊3(a−1)/2⌋=7 の10ラン、PS は cp≠cs・
   cp+cs ≤ a−1=5 の18ラン、E は ce=0..⌊(a−1)/2⌋=2 の3ラン。計31ラン
   すべて found:false（計 266,096,655 nodes）→ 15点安全集合は存在しない →
   K_2D(6,9) ≤ 14。下界: k=14 witness
   `[1,4,7,8,11,16,25,30,32,39,41,42,48,52]`
   （SA seed 1・42,539 moves・box [6,9,1] id=x+6y）。catalog-free Fraction
   検査 C(14,4)=1001 組 0違反 → K_2D(6,9) ≥ 14。
2. **a=6 列 m=6..13 が完結**: 11, 13, 13, 14, 15, 16, 17, 18
   （(6,6),(6,7) は K1758・(6,8) は K1786・(6,10)..(6,13) は K1791・
   (6,9) は本項目）。増分は +2, 0, +1, +1, +1, +1, +1 で、停滞は m=7→8 の
   13 の重複のみ。**線形域 K=m+5 は m=8..13 の6連続で成立**（K1791 の
   観測「m=10..13」を2つ下に拡張）。
3. **pack_enum5 の交叉検証（(4,6) k=9）**: 構造仮定なしブートフォースが
   388 安全集合を確定し、列構造分類は 3P型 240 + PS型 148 + E型 0
   （他構造ゼロ=主張1の構造分割の実証）。12ラン（3P 2 + PS 8 + E 2）の
   うち10陽性ランはすべて found:true・witness は全て 388 のメンバーで
   モード整合（3P witness のペア列は t3 と一致 etc.）、**全388集合が
   実行ランの鏡像軌道代表で被覆**。E 2ランは found:false（brute の E型
   ゼロと一致）。k=10（3a−2）は brute 0・2P/S ラン found:false で陰性
   意味論一致。3P (0,1,2) の独立再実行は nodes/dead/found 完全一致
   （決定論性）。

## 方式

- pack_enum5.js は pack_enum4.js の拡張（T/P/2P/S コードパスは同一）。
  新モードのレベルマッピング: 3P は level 0,1,2 = ペア（c1,c2,c3）・
  level 3.. = トリプル、PS は level 0 = ペア・level 1 = 単独・level 2.. =
  トリプル、E は level 0 = 空割付（候補1つ）・level 1.. = トリプル。
  E モードの空割付は applyCol の空 ys/sums で自明に成功し undo も対称。
- catalog は 6×9（8,175組・gen --verify PASS・sha256 pin）。
- 下界 witness は hunt20_sa.js（K1790 出版コード）で発見し
  verify_witness.py（Python/Fraction・列挙器とコード非共有）で検証。

## エピステミック状態

K_2D(6,9)=14 は有限完全列挙（上界）と Fraction 検査 witness（下界）の一致に
よる厳密値。依存は K1758/K1759 出版補題（全称証明+機械検証済み）と
(4,6) 交叉検証済みの pack_enum5 意味論。a=6 列の増分パターンと線形域の
観測は有限データの記録。標準 11×11 空盤・19 roots・二石 root {60,27}・
第三手 {100,108}・全 closure class は全時点 UNKNOWN・verdict 不消費。
check.py/build.py 未実行（sandbox に repo 全体なし・慣例開示）。
