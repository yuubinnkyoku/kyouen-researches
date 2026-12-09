---
id: K1668
title: "3×m・q=4 欠陥極大の生存窓補題（全称証明）: 平行移動族×円被覆集合 C(S) で m=19..23 の全876 witness が478族・過不足0で予測。7石は標準族（C=[−4,16]・m≥22で絶滅）とジャストフィット族（C=[0,18]・m=19のみ）の2族。8石の絶滅カスケードは340/80/46/4/8族が m=19..23 で絶え、m=23 到達4形状・m=24 到達0（M_{3,4}=24 と整合）"
kind: proposition
date: 2026-12-04
experiment: research/experiments/three-row-q4-family-windows-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [生存窓, survival window, 欠陥極大族, extinction cascade, 標準7石族]
relations:
- type: verifies
  target: K1654
  note: "m=19..23 のサイズ別極大個数（7石 {8,4,2,0,0}・8石 {578,188,68,20,8}）と witness 876件が生存窓理論で478族に分類され全件厳密予測（過0・不足0）。第4系統として m=19 cap=7 再列挙8件一致・m=17 8石3656件一致・公表 witness 標本132件が独立 Fraction 検証器で全件 PASS"
- type: related
  target: K0302
  note: "M_{3,4}=24 と整合: 478族の生存窓は全て m≤23 で閉じる。ただし本項は m≥24 の欠陥極大非存在を再証明しない（K0302 が既に証明済み）"
- type: related
  target: K1183
  note: "補題0（3行盤では非水平直線は各行と最大1回しか交わらず4共線は水平のみ＝行容量に帰着）は K1654 の行キャップ簡約と同一の線形性論拠を補題として明示化"
artifacts:
- path: research/experiments/three-row-q4-family-windows-20261204/README.md
  role: proof
  note: "補題の証明・478族分類・絶滅カスケード・検証スタック・再現コマンド"
- path: research/experiments/three-row-q4-family-windows-20261204/output/families_compact.csv
  role: data
  note: "478族の形状・石数・絶滅幅・生存窓（m=19..23）・国勢調査所属"
- path: research/experiments/three-row-q4-family-windows-20261204/output/family_windows_summary.json
  role: data
  note: "主要族（標準・W・F1/F2/F3）の C 集合・生存窓・検証記録"
- path: research/experiments/three-row-q4-family-windows-20261204/scripts/analyze_families_lib.py
  role: verifier
  note: "coverage_set（3石円の疎行整数点・Fraction 厳密）と family_windows の核心実装"
- path: research/experiments/three-row-q4-family-windows-20261204/scripts/cascade.py
  role: verifier
  note: "窓×国勢調査照合（876/876・過0・不足0）"
- path: research/experiments/three-row-q4-family-windows-20261204/scripts/spot_checks.py
  role: verifier
  note: "窓端9件の直接検証（m=24 未ブロック列の特定）・m=17 族予測照合10/10"
- path: research/experiments/three-row-q4-family-windows-20261204/scripts/check_pattern.py
  role: verifier
  note: "カタログ不使用・Fraction 厳密の安全+極大検証器（4点共円・共線と空セル円ブロック）"
- path: research/experiments/three-row-mu-band-reenum-20261209/README.md
  role: verifier
  note: "2026-12-09 enum8 較正復元: K1654 公表 enum_mu3m.js を cap=8 で再実行し m=11..13・18・19 の 7/8石個数を再較正（m=20..23 は進行中/次課題）"
status: proved
---

# 3×m・q=4 欠陥極大の生存窓: 平行移動族による完全構造化と絶滅カスケード

## 主張

### 補題0（3行盤では直線条件が消える・全称）

3行盤では非水平な直線は各行と最大1回しか交わらないため、4石の共線は
水平（同一行内4石）しかない。よって q=4・3行では安全性は「4石共円の不在」
に帰着し、行容量3は水平共線として自動的に従う。疎行の空セルのブロックも
円ブロックのみで判定できる。

### 補題（生存窓・全称証明）

安全配置 S（疎行 r: |S_r|≤2、他行満杯）に対し
C(S) = S の3石組の円が行 r 上に持つ整数点の列集合
（Fraction 厳密。安全より3石円は常にちょうど3石）と定めると:

> S+a が 3×m で極大 ⟺ 石が盤内 かつ [0, m−1] ⊆ (C(S) ∪ S_r) + a

証明: 補題0より判定は円ブロックのみ。疎行の空セル w がブロック
されている ⟺ w ∈ C(S) ∪ S_r。円・安全性とも平行移動で不変
（C(S+a) = C(S)+a）。∎

### 系1（標準7石族の生存則・全称）

標準族 base(a) = 行 {a,a+3,a+6}/{a+6}/{a+6,a+9,a+12} は C = [−4,16]
（21列・厳密計算）を持ち、3×m で極大 ⟺ **max(0, m−17) ≤ a ≤ min(4, m−13)**。
特に m≥22 で標準族は全平行移動が絶滅（全称）。行交換対込みの個数
2·|窓| = 2,4,6,8,10,8,6,4,2（m=13..21）のうち m=17..21 分
10,8,6,4,2 が7石国勢調査の標準族分と完全一致。

### 系2（ジャストフィット7石族・全称）

W = 行 {0,9,12}/{9}/{6,9,18} は **C = [0,18]（19列・余裕ゼロ）** を持ち、
生存窓は {(19,0)} のみ。m=19 の非標準7石極大2件（行交換対）の正体で、
m=19 以外の全幅で絶滅（全称）。両端石 0・18 が C の両端をちょうど埋める。

### 有限計算: 478族分類・絶滅カスケード（m=19..23）

- 全876 witness は478平行移動族に分類され、各族の生存窓が5幅の
  国勢調査所属を **876/876・過予測0・不足0** で予測。
- 7石14件は4形状のみ: 標準族（m=19..21 で 6,4,2件）+ W族（m=19 で 2件）。
- 8石の絶滅幅分布: **340/80/46/4/8 族が m=19/20/21/22/23 で絶滅**。
- m=23 到達は4形状（⟨V,R⟩ で2軌道・8件、q34 レポートの2構成を含む）:
  F1 外側行疎 {a,a+16}/{a+6,a+9,a+12}/{a+8,a+9,a+11}（C 区間部 [−1,21]・窓 m=17..23）、
  F2 中央行疎 {a+1,a+4,a+15}/{a,a+1}/{a+1,a+7,a+10}（C=[−3,19]・窓 m=16..23）、
  +鏡映・行交換対。いずれも m=23 で閉じる（F1 は a=1・被覆右端 22 でジャスト）。
- m=22 で絶える「標準族+1石」族: F3 = 行 {a,a+3,a+6}/{a+6,a+17}/{a+6,a+9,a+12}
  （C=[−14,−11,−8,−4..17]・窓 m=18..22）+ 鏡映 F4、計4件。
- **478族のどの生存窓も m=24 に達しない**（K0302 の M_{3,4}=24 と整合）。

## 根拠

- 補題0・生存窓補題は本文の証明のとおり（上の ∎）。
- C(S) は3点の円の行 r 二次方程式の判別式の完全平方判定（Fraction）で厳密計算。
- 検証: (i) 窓×国勢調査 876/876（過0・不足0）; (ii) 窓端9件の独立 Fraction
  検証器による直接検証（F1 m=24 a=1 は列23未ブロック、F3 m=23 a=5 は
  列0未ブロック等、未ブロック列は C の境界と正確に一致）;
  (iii) 第4系統列挙（本項実験の enum8/enum8v2）で m=17 8石 3656 =
  q34・第三系統公表値、sr=2 は sr=0 の鏡映で node 数まで一致、
  標本120件全件 PASS、F1/F2/F2V の窓予測10件が全件発見;
  (iv) m=19 cap=7 再列挙（K1654 公表スクリプト不改変）で μ=7・7石8件;
  (v) 公表 witness 標本132件（7石全14件含む）が独立検証器で全件 PASS。

## 範囲と限界

- 生存窓補題・系1・系2 は全称証明。
- 478族分類・絶滅カスケードは m=19..23 の有限国勢調査
  （3系統一致 + 本項第4系統の部分照合）に基づく有限計算。
- m≥24 の欠陥極大非存在は K0302（proved）による。本項は m≥24 を再証明しない。
- 第4系統列挙器 enum8/enum8v2 と CSV 再生成スクリプト gen_compact.py は
  実行環境リセットで原本を喪失した（未コミットだった）。較正記録
  （m=10: 8石 44696、m=17: 936+1784+936=3656・sr=2 は sr=0 の鏡映で node 数まで一致、
  m=19 cap=7: μ=7・8件・249,745,929 nodes）は本項と実験 README に保持される。
  **2026-12-09 update（較正復元）**: K1654 公表 enum_mu3m.js（不改変）を cap=8 で
  再実行する形で enum8 相当の較正機能を復元した
  （research/experiments/three-row-mu-band-reenum-20261209/）。
  m=18 cap=7 較正ランは公表値と nodes 155,940,459 まで完全一致、
  m=11..13 の8石 64200/68896/54344・m=19 の 7石8・8石578 が公表値と一致、
  m=19 witness 8件は独立検証器で全件 PASS。m=20..23 の cap=8 再較正は次課題。
- μ(3,m) 表そのものは K1654 が既に完答済みであり、本項はその構造的説明
  （7→8ジャンプ = 標準族の m≥22 絶滅、8→9ジャンプ = 全族の m=24 手前絶滅）
  と独立検証を供給する。
