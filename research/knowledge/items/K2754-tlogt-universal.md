---
id: K2754
title: "定理 T-GAP [PROVED]: ep− 条件付き2閾値の順序 T_lo > T_hi の全称証明と PHASE-GAP 分解 — K2753 次課題1 をクローズ。D := T_lo−T_hi = 2[c1·sin(kδ)+c2·sin(mδ)−c3·sin(δ)]（m = k−j−2 ∈ [1,k−2]・δ = t−u = π/((4k−4)(4k−3)) > 0・c1 = cos(π/4−(3/4)u−t) ∈ [√2/2,1]・c2 = cos(π/4−m(u+t)) ∈ [√2/2,1]・c3 = sin(π/4−(u+t)) ∈ (0,√2/2)）に完全分解し、sin x ≥ x−x³/6（f‴ = 1−cos x ≥ 0 論法）・kδ ≤ π/24 < 11/84 < 1/7（P1: 4k²−13k+3 ≥ 0）・角度域多項式 P2: 4k²−14k+9 ≥ 0・P3: 2k−2 ≥ 4・P4: 4k²−15k+10 ≥ 0・√2 > 707/500・π < 355/113 < 22/7 のみで D > (19093/5250)δ ≈ 3.6368δ > 0（k ≥ 3・0 ≤ j ≤ k−3・実メンバー域 k ≥ 2j+5 を含む）を導く。中間形式 T_lo = cos(π/4−2u)+sin(π/4−(3/2)u)+sin(π/4−2mu)・T_hi = cos(π/4−2t)+sin(π/4−2t)+sin(π/4−2mt)（t−(3/4)u = kδ は正確な有理恒等式）。系 [ASYMPTOTIC]: D/δ → √2k+2m·cos(π/4−(m/k)(π/2))−√2（j=0: √2π/(8k) = K2753 漸近と一致・j=k−3: √2π/(16k) = 全域最小・j~k/2: c2 → 1 で plateau 比 1.138 の正体）。"
kind: proposition
status: proved
aliases:
- tgap
- phase-gap
- tlogt
topics:
- famladder
- conditional-forms
- epminus
relations:
- type: extends
  target: K2753
  note: 次課題1「T_lo > T_hi の全称証明」をクローズ。PHASE-EXACT の2閾値の順序が全称確定し、sliver 位相窓（幅 → 1/2・各遷移線に高々1本）と「右腕は c = j+3 ちょうど」（K2749 追補⑧）の機構記述が全称基盤を得る。K2753 §エピステミック状態の T_lo > T_hi [COMPUTED+ASYMPTOTIC] を [PROVED] に昇格
- type: extends
  target: K2749
  note: F_j ep− 条件付きの構造解析（追補⑤積形式）の閾値比較を全称化。未解決 (b)「死後の内部根不在」への構造的入口（PHASE-EXACT の r 非依存閾値対の順序確定）
- type: related
  target: K2750
  note: M−（edge-sign ⟺ 条件付き・全称）の上に閾値順序を重ねる。K2752 BAND-NEG（ep+ band）の ep− 側対応が閾値比較レベルで完了
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j・ep− 窓と box の定義・u/t/w 規約）
artifacts:
- path: research/experiments/tlgap-0110z-20261221/PROOF.md
  role: proof
  note: m-置換 → 2項形式 → 3括弧の和積公式 → 角度域多項式 P1..P4 → 定数鎖の全証明（各ステップ機械検証指示つき）+ 鋭い漸近系
- path: research/experiments/tlgap-0110z-20261221/tlgap.js
  role: verification-script
  note: モード [0]..[4]: identity-float（raw h → PHASE-EXACT → m-form → PHASE-GAP 全鎖）・identity-exact（2^160 固定小数点 BigInt 区間・方向付き丸め）・chain-exact（全定数・P1..P4・per-(k,j) 厳密鎖 48,045 点）・census-float・asymptotic
- path: research/experiments/tlgap-0110z-20261221/outputs/tlgap-results.txt
  role: verification-output
  note: 最終実行出力（ALL OK・決定性 2 回 byte 一致）
---

## 概要

K2753 が定義した ep− 条件付き判定の2閾値 T_lo, T_hi（ともに r 非依存）について、
T_lo > T_hi を全有効 (j,k) で全称証明した。鍵は **PHASE-GAP 分解**:
差 D = T_lo − T_hi が「先行する左端第2項（kδ）」「遅れる m 項（mδ）」「閉じる
区間幅（δ）」の3寄与に完全分解され、全ての正負寄与が δ の定数倍になるため、
k+m ≥ 4 という粗い評価だけで全域正になる。証明に使うのは積和公式と
有理定数不等式のみ（BAND-NEG 流・機械認証は独立確認）。

## PHASE-GAP 分解 [PROVED・純代数]

m := k−j−2（j ∈ [0,k−3] ⟺ m ∈ [1,k−2]）・δ := t−u = π/((4k−4)(4k−3))。

    T_lo = cos(π/4−2u) + sin(π/4−(3/2)u) + sin(π/4−2mu)
    T_hi = cos(π/4−2t) + sin(π/4−2t)   + sin(π/4−2mt)

（導出: ku = π/4+(3/4)u・kt = π/4+t の窓端関係で j 因子を m に組み替え、
2 sin X cos Y = sin(X+Y)+sin(X−Y) で確定。t−(3/4)u = kδ は正確な有理恒等式。）
3括弧を和積公式で落とすと:

    D = 2[c1·sin(kδ) + c2·sin(mδ) − c3·sin(δ)]
    c1 = cos(π/4−(3/4)u−t) ∈ [√2/2, 1]
    c2 = cos(π/4−m(u+t))   ∈ [√2/2, 1]
    c3 = sin(π/4−(u+t))    ∈ (0, √2/2)

## 定理 T-GAP [PROVED・全称]

すべての整数 k ≥ 3・0 ≤ j ≤ k−3 で

    D > (19093/5250)·δ ≈ 3.6368·δ > 0

（実メンバー存在域 k ≥ 2j+5 ⟺ j ≤ (k−5)/2 ≤ k−3 を含む広域）。
証明鎖: sin x ≥ x−x³/6（f‴ = 1−cos x ≥ 0）・sin x ≤ x・
kδ ≤ π/24 < 11/84 < 1/7（P1: 4k²−13k+3 ≥ 0・π < 355/113 < 22/7）より
sin(kδ) > (293/294)kδ・sin(mδ) > (293/294)mδ・c1, c2 ≥ √2/2（P2/P3）・
c3 ≤ 1・√2 > 707/500（707² = 499849 < 500000）より

    D/2 > (707/1000)(293/294)(k+m)δ − δ ≥ (4·207151/294000 − 1)δ = (534604/294000)δ。

角度域は全て k ≥ 3 の2次多項式不等式（P1: 4k²−13k+3・P2: 4k²−14k+9・
P3: 2k−2 ≥ 4・P4: 4k²−15k+10・基底値+離散導関数で全称）。

## 系: 鋭い漸近形 [ASYMPTOTIC]

    D/δ → √2·k + 2m·cos(π/4 − (m/k)(π/2)) − √2

- j = 0（m = k−2）: D ~ √2π/(8k)（K2753 の漸近と一致）。
- j = k−3（m = 1）: D ~ √2π/(16k)。全域最小（census の min D が常に
  j = k−3 に現れる機構）。
- j ~ k/2（m ~ k/2）: c2 → cos(0) = 1 で ρ ~ (√2+1)k。K2753 の
  D_direct/pred 比 1.138 の plateau の正体。

## 機械検証 [COMPUTED]

- mode[0] identity-float: raw h → PHASE-EXACT（K2753 の再検証込み）→ m-form →
  PHASE-GAP の全鎖。k=3..300 全 j（44,551 ペア）+ k ∈ {10³..10⁶}。
  max 残差 1.110e-15 / 8.882e-16 / 1.081e-15。
- mode[1] identity-exact: 2^160 固定小数点 BigInt 区間（方向付き丸め・
  π は atan(1/2)+atan(1/3) 交代級数の厳密区間）で 10 spot の恒等式厳密一致
  （幅 ≤ 4.71e-29）。
- mode[2] chain-exact: 全定数（707² < 500000・355/113 < 22/7・π ∈ (333/106, 355/113)・
  11/84 < 1/7）・P1..P4（k=3..2000 全数検査）・sin 下界の固定小数点区間 grid 検査・
  per-(k,j) 厳密鎖 48,045 点（k=3..300 全 j・k ∈ {500,1000,2000} 全 j）で
  slack > 0（min 6.946e-5 at (1997,2000)）。
- mode[3] census-float: k=3..1200（j ≤ min(k−3,64)）+ k=3..400 全 j +
  k ∈ {10⁴,10⁵,10⁶} で D ≤ 0 が 0 点・下界違反 0。
- mode[4] asymptotic: k=10⁴..10⁶ で漸近比 1.000000..1.000001。
- 決定性: 2 回実行 byte 一致。

## K2753・K2749 への帰結

- K2753 次課題1 クローズ。T_lo > T_hi は [PROVED] に昇格。
- PHASE-EXACT の位相構造（sliver 幅 → 1/2・各遷移線に高々1本・右腕 c = j+3
  機構）の閾値順序が全称確定。
- K2749 未解決 (b) の全称化（K2753 次課題2）に対し、r 依存余弦
  （cos(2ru−π/4)・cos(rt−π/4)）と (j,k) 依存閾値の分離が明示形式で利用可能に。

## エピステミック状態

- 定理 T-GAP・PHASE-GAP 分解・m-form は [PROVED・全称]（初等変形のみ・
  機械は mode[0..3] で独立確認・形式検証未実施）。
- 漸近系は [ASYMPTOTIC]（有限確認・全称主張はしない）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. 符号構造法則の全称化（K2753 次課題2）: PHASE-GAP の r 依存余弦と閾値の
   分離を使い、r ≥ j+3 での h_hi > 0・c 側の h_lo 符号を同種の
   「角度域多項式 + 定数鎖」で全称化。
2. c_max(j) = 2j+3+⌊(j−1)/5⌋ の導出（K2753 次課題4）。
3. k_off(j,s) の増大の定式化（K2753 次課題3・K2748 k_last 接続）。
