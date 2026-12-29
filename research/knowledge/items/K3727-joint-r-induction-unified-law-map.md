---
id: K3727
title: "T_s (s 奇) の統一 2 法則 map と合同 R 帰納による閉包 + K3721 corrigendum: 偶数行 (m 偶 ≤ s+1) は補正版 waterfall (両帯・j≥0)、奇数行 m≤s は ρ≥0 で証明済み oracle 行 A_{s+1}(j+1,z) に collapse (j=0 は K3716 基底行と恒等)、左帯 (j≥1, ρ<0) は LB(ρ)=2[ρ奇]/0。corrigendum: 例外列族 Exc の下限は ∩[0,∞) が正しく E/F クラス e≤s−3 の j=0 も例外列 (値 ECHO(s−1,0)、旧公式の j=0 外挿 FIT(s+1,0) は両帯で誤り、808 セル不一致、j≥1 は不変)。統一 map は 174,148 点 (s=3..29 core + 31,33 純ホールドアウト、両帯) で law-vs-engine BAD=0 かつ帰納ステップ (子の法則値の mex = 親の法則値、子はすべて R−1) 全点機械検証 → 基底は証明済み K3717 + R=0 (+ 空局面=0) のみで map 全体が単一の R 帰納で確定 (pinned engine model 447f639d 内、分岐は s 一様)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [unified two-law map, joint R-induction closure, K3721 corrigendum j=0 exception columns, odd-row collapse to oracle row, empty position lemma, mutual induction closure]
relations:
- type: corrects
  target: K3721
  note: "corrigendum: Exc の下限は [0,∞)。E/F e≤s−3 の j=0 も例外列で値 ECHO(s−1,0)。旧検証グリッドは j≥1 で j=0 が未被覆、j≥1 の結果はすべて不変"
- type: extends
  target: K3722
  note: "吸収補題の経験的条件 (K3721) が合同 R 帰納の閉包で解消: 基底は証明済み K3717 + R=0 のみ (engine model 内)"
- type: extends
  target: K3726
  note: "左帯奇数法則・ρ=0 境界族を統一 map に統合し、合同閉包の一部として再検証"
- type: depends_on
  target: K3717
  note: "oracle 行 A_{s+1} (証明済み) が奇数行 collapse の値そのもの。合同帰納の唯一の非自明基底"
- type: depends_on
  target: K3716
  note: "j=0 の奇数行は K3716 基底行と恒等 (ECHO(s,0)、上で 1 = formula_Q(k=1) と同一関数)"
- type: related
  target: K3728
  note: "次課題 (b) の偶数行半分を法則化 (even-s T_s 左部偶数行の完全 map、経験法則・ホールドアウト検証済み)。even-s 奇数行の atlas が残る"
artifacts:
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_joint.py
  role: verifier
  note: 統一 2 法則 map + 合同 R 帰納の機械検証 ((V) law-vs-engine、(I) 帰納ステップ、(X) corrigendum tally)
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_joint.txt
  role: log
  note: 検証ログ (ALL PASS、engine pin 447f639d)
- path: research/experiments/cm7-twovalue-2230z-20261228/NOTES-twovalue.md
  role: notes
  note: §13 (統一 map・合同 R 帰納・corrigendum)
---

# 統一 2 法則 map と合同 R 帰納による閉包、K3721 corrigendum

## 主張

位置: T_s(m,j,z) := H(R,(m,1^j),z)、R = m+2j+z−s、ρ = 2j+z+1−s (s 奇)。
engine (pin 447f639d) の子はすべて R−1:
A 子 (m≥2) = (m−1,j,z)、C 子 (j≥1) = (m,j−1,z+1)、
z 手 (z≥1) = 1^値(m,j,z−1)。m=1, j=0 の取り除き子は空局面で
値は常に 0 (H(R,(),z)=0、機械確認済み)。

**統一 2 法則 map** (R≥1、両帯、j≥0、m∈[1,s+1]):

- **m 偶 ∈ [2,s+1]** → formula_A2 (K3721 waterfall + corrigendum)。
  両帯 (ρ≥0・ρ<0)、j≥0、top 行 e=s+1 を含む (top 行は oracle でなく
  waterfall の E/F クラス)。
- **m 奇 ≤ s、j=0 または ρ≥0** → formula_Q (K3717 oracle 行
  A_{s+1}(j+1,z))。**奇数行 collapse**: すべての奇数行 m≤s が
  oracle 行に等しい。j=0 では K3716 基底行 (ECHO(s,0)、上で 1) と
  恒等 (両者は同一の関数)。
- **m 奇 ≤ s、j≥1、ρ<0** → LB(ρ) = 2[ρ奇]/0 (K3726 左帯奇数法則)。

**K3721 corrigendum**: 例外列族
Exc(e) = {(s−3−e)/2, (s−3−e)/2−2, ...} の下限は ∩[1,∞) でなく
**∩[0,∞)**。E/F クラス (e≡s+1 (mod 4)) の e≤s−3 では (s−3−e)/2 が
偶数で j=0 に到達し、j=0 も例外列、値は **ECHO(s−1,0)**。旧公式の
j=0 外挿 FIT(s+1,0) は両帯で誤り。misfire クラスは (s−3−e)/2 が
常に奇数で j=0 例外を持たず、top 行 e=s+1 も例外なし — 両者は
旧公式どおり。**j≥1 の K3721 の結果はすべて不変** (旧検証グリッドは
j≥1 で j=0 が未被覆だった)。

## 合同 R 帰納

偶数行と奇数行 (吸収補題/collapse) の相互依存は R−1 で閉じる:
偶数行の子は奇数行 (A 子)・偶数行 (C 子)・z 手、奇数行の子は
偶数行 (A 子)・奇数行 (C 子・z 手)。よって上の map 全体が単一の
R 帰納で確定し、必要な基底は R=0 (→0)・空局面 (→0)・m=1
(証明済み K3717) のみ。K3721 を外部の経験的条件とする構造
(K3722/K3726 の「K3721 条件付き」)はこの閉包で解消。

## 検証 (verify_joint.py、engine pin 447f639d)

グリッド: s=3..29 奇 (core) + 31,33 (純ホールドアウト)、
m∈[1,s+1]、j∈[0,min(s,9)]、z∈[0,s+40]、R≥1、両帯。計 174,148 点。

- **(V) law == engine**: BAD=0 (内訳 collapse 76,528 / even 87,516 /
  leftband 10,104、すべて bad=0)。
- **(I) 帰納ステップ**: 子の法則値の mex = 親の法則値、全点 BAD=0
  (子はすべて R−1 で同一 map 内、基底 R=0→0・空局面→0)。
- **(X) corrigendum tally**: 旧 K3721 公式の j=0 不一致 808 セル
  (E/F e≤s−3 のみ。s ごとの手数え
  0+3+5+10+14+21+27+36+44+55+65+78+90+105+119+136 = 808 と一致)。

## エピステミック状態

- 本項の全称主張は **pinned engine model (447f639d) 内**。
  帰納ステップは 16 s 値の全グリッド点で機械検証済みで、ステップの
  分岐は s の mod 4・パリティ・s 相対領域 (head ≤ s+1、z ≤ s+40 で
  漸近領域まで被覆) のみに依存 (s 一様)。symbolic all-s の
  per-case ステップ証明ではなく、11×11 等の個別局面主張は含まない。
- corrigendum は有限全称 (グリッド内) で完全機械検証済み。
- j≥1 における K3721・K3722・K3726 の既存結果はすべて不変。
- 次課題: (a) 帰納ステップの symbolic all-s per-case 証明、
  (b) even-s T_{s+1} 左部行 (m≤s+1) の法則化 (K3721 を独立に証明する
  相互帰納の相手側)。
