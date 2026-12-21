---
id: K2755
title: "定理 ep− (b) 全称クローズ: ARM-DOMINANCE + LIFE-REDUCTION [PROVED・全称]: (1) **ARM-DOMINANCE** [PROVED・全称・新恒等式・機械 3.02e-16] — h_lo(k−j−3)−h_lo(j+2) = 2sin(u/4)sin(π/4−(2j+17/4)u)（T_lo が r 非依存なので cos 項のみ・積和公式・2ku = π/2+3u/2 で angle_arm = π/4−(2j+9/2)u・(A+B)/2 = −u/4・(A−B)/2 = π/4−(2j+17/4)u）。k ≥ 2j+6 で右辺 > 0（π/4−(2j+17/4)u > 0 ⟺ 8j+17 < 4k−3 ⟺ k ≥ 2j+6・k = 2j+5 は arm = linger 同一メンバーで両辺 0）⟹ **右腕は linger より長生きできない**（MIRROR（K2750・θ_hi 側対称性 h_hi(r) = h_hi(k−1−r)）の θ_lo 側対応物）。(2) **LIFE-REDUCTION** [PROVED・全称] — k > k_off(j,2) で F_j の ep− 条件付き存在 ⟺ h_lo(j+2) < 0（linger 条件付き）。GATE（h_hi > 0 ⟹ j+2 ≤ r ≤ k−j−3: LEFT-GATE+MIRROR）+ FULL-INTERVAL（h_hi(j+2) > 0 ⟹ 全区間正: (j+2)w ≤ π/4 ⟺ k ≥ 2j+5 と cos 単調性+MIRROR）+ H-LO-STRUCTURE（T_lo > √2/2 直示・cos(2ru−π/4) 単峰性 ⟹ {h_lo<0} = [0,r1]∪[r2,k] 型）+ ARM-DOMINANCE の組立のみ。**「家族の最後は常に linger」が全称定理に昇格**（K2753 census [COMPUTED] → PROVED）・内点条件付きはすべて linger か腕に挟まれる（K2749 追補⑧の前置区間観測 {j+2, k−j−3} のみ・j=1..12 が全 j 全 k に拡張）。(3) **(b)-CLOSE** [PROVED・全称] — 全 j ≥ 0・全 k > k_death(j) で F_j の ep− 条件付きメンバー不存在（LIFE-REDUCTION + linger h_lo 単一交叉（追補⑥・j ≥ 1 PROVED）+ k_off < k_death 順序（K2750 (a) PROVED）・j = 0 の linger 交叉は機械検証 k ≤ 10⁵ + R1 凹性評価の j=0 適用）。**K2749 未解決 (b) クローズ。F_j の ep− 生涯は有限区間 [2j+5, k_death(j)] に含まれ死は永久**（追補⑪の有限検証 j=0..12・k ≤ 1000 は全称に昇格・機械 mode [5] は j=0..20・k ≤ 1600・22,291 ペア 0 件）。(4) **G_j 因数分解** [PROVED・機械 6.11e-16] — T_hi−cos((j+2)w−π/4) = √2(cos(w/2)+sin(w/2))·G_j(w)・G_j = √2cos(π/4+w/2)−cos((2j+3)w/2)・G_j(0) = 0・G_j′(0) = −1/2・G_j″ ≥ (9/4)(4/5)−√2/4 ≥ 27/20 > 0（有理数のみ・(2j+3)w/2 ≤ 3π/16 ⟺ k ≥ 2j+5）⟹ 凸性で h_hi(j+2) 単一交叉を独立再導出（追補⑥ R2 log 凹性の別証明）・**k_off(j,2) ≈ π(2j+3)²/8+1** [ASYMPTOTIC・j=1..20 表一致 20/20・整数表と ±0.52]。"
kind: theorem
status: proved
aliases:
- arm-dominance
- life-reduction
- b-close
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: closes
  target: K2749
  note: 未解決 (b)「死後の内部根不在の全称化」を全称クローズ（ARM-DOMINANCE + LIFE-REDUCTION + 追補⑥・K2750 (a) の組立）。F_j ep− 生涯の有限性・死の永久性が全称確立。「家族の最後は常に linger」も census 観察から全称定理へ昇格
- type: extends
  target: K2753
  note: PHASE-EXACT・LEFT-GATE をそのまま使用。次課題2 の目的（(b) の全称化）をクローズ（符号構造法則の全体証明は不要であることが判明・法則自体の k ≥ K(j) 全称証明は独立課題として残存）。MIRROR（K2750）と ARM-DOMINANCE が θ_hi/θ_lo 両窓端の対称性ペア
- type: extends
  target: K2750
  note: MIRROR 恒等式（h_shared(k−c) = h_shared(c−1)）を h_hi の GATE/FULL-INTERVAL に使用。ARM-DOMINANCE はその θ_lo 側対応物
- type: related
  target: K2751
  note: k_ra_end（腕死）< k_death（linger 死）の順序が ARM-DOMINANCE から必然（腕は linger より長生きできない）。k_ra_end 閉形式の漸近比 2/3 は ARM-DOMINANCE の差 2sin(u/4)sin(π/4−(2j+17/4)u) ≈ (√2/4)u が正体の一部
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j = {+g_{2r}+f_{2k−4−2j}}・ep− 窓と box の定義・famdrift.js 規約）
artifacts:
- path: research/experiments/epminus-bclose-0130z-20261221/README.md
  role: writeup
  note: ARM-DOMINANCE・LIFE-REDUCTION・(b)-CLOSE の結果概要とエピステミック状態
- path: research/experiments/epminus-bclose-0130z-20261221/PROOF.md
  role: proof
  note: 補題 A（GATE）→B（FULL-INTERVAL）→C（H-LO-STRUCTURE）→D（ARM-DOMINANCE）→E（LIFE-REDUCTION）→F（(b)-CLOSE）の手証明（初等変形のみ）と G_j 因数分解
- path: research/experiments/epminus-bclose-0130z-20261221/bclose.js
  role: verification-script
  note: mode [0]〜[8]: ARM-DOM 恒等式+符号・GATE・FULL-INTERVAL・H-LO 構造・LIFE-REDUCTION・(b) 直接・表+閉形式・j=0 交叉・G_j 因数分解+凸性（決定的・2 回実行 byte 一致）
- path: research/experiments/epminus-bclose-0130z-20261221/outputs/bclose-results.txt
  role: verification-output
  note: 最終実行の出力（全 20 チェック OK・違反 0・md5 e568016e2961c6b2483d0bdee2665cb6）
---

## 概要

K2749 未解決 (b)「死後の内部根不在の全称化」を、新恒等式 ARM-DOMINANCE
（MIRROR の θ_lo 側対応物）と LIFE-REDUCTION（家族の生存が linger 1 体の
h_lo 符号に帰着）で全称クローズした。すべて既証明部品（PHASE-EXACT・
edge-sign 全称・LEFT-GATE・MIRROR・追補⑥両端単一交叉・K2750 (a) 順序）と
初等変形のみで構成され、新しい部品は ARM-DOMINANCE の 1 行恒等式のみ。

## ARM-DOMINANCE [PROVED・全称]

    h_lo(k−j−3) − h_lo(j+2) = 2 sin(u/4) sin(π/4 − (2j+17/4)u)

T_lo は r 非依存なので差は cos 項のみ。2ku = π/2+3u/2 より
angle_arm = π/4−(2j+9/2)u・angle_linger = (2j+4)u−π/4 で、
積和公式の (A+B)/2 = −u/4・(A−B)/2 = π/4−(2j+17/4)u。
k ≥ 2j+6 で π/4−(2j+17/4)u ∈ (0, π/4] ⟹ 右辺 > 0。
**右腕は linger より長生きできない**（k = 2j+5 は同一メンバー）。

## LIFE-REDUCTION [PROVED・全称]

k > k_off(j,2) において F_j の ep− 条件付き存在 ⟺ h_lo(j+2) < 0。

- GATE: h_hi > 0 ⟹ j+2 ≤ r ≤ k−j−3（LEFT-GATE + MIRROR）。
- FULL-INTERVAL: h_hi(j+2) > 0 ⟹ 区間全体で h_hi > 0
  （(j+2)w ≤ π/4 ⟺ k ≥ 2j+5 と cos の単調性 + MIRROR）。
- H-LO-STRUCTURE: T_lo > √2/2（直示）・{h_lo < 0} は単峰性により
  [0, r1] ∪ [r2, k] 型（T_lo ≥ 1 なら全域）。
- 内点条件付きは左側なら linger に・右側なら腕に挟まれ、腕は
  ARM-DOMINANCE で linger に従属。

帰結: **「家族の最後は常に linger」[PROVED・全称]**（K2753 census の
[COMPUTED] 観察から昇格）。K2749 追補⑧の「前置区間の条件付きは
{j+2, k−j−3} のみ（j=1..12）」観測の全 j・全 k 版。

## (b)-CLOSE [PROVED・全称]

全 j ≥ 0・全 k > k_death(j) で F_j の ep− 条件付きメンバーは存在しない。
F_j の ep− 生涯は有限区間 [2j+5, k_death(j)] に含まれ、**死は永久**。

組立: k > k_death(j) ⟹ k > k_off(j,2)（K2750 (a)）⟹ 生存 ⟺ h_lo(j+2) < 0
（LIFE-REDUCTION）⟹ しかい h_lo 単一交叉（追補⑥・j ≥ 1 PROVED）で
k > k_death(j) では h_lo(j+2) ≥ 0。矛盾。∎

j = 0 のみ linger h_lo 交叉が機械検証（k ≤ 10⁵・符号変化 1 回・
h_lo(2) < 0 ⟺ k ≤ 7）+ 追補⑥と同じ R1 凹性評価の j=0 適用。

## G_j 因数分解（補足）

T_hi − cos((j+2)w−π/4) = √2(cos(w/2)+sin(w/2))·G_j(w)、
G_j = √2cos(π/4+w/2) − cos((2j+3)w/2)。G_j(0) = 0・G_j′(0) = −1/2・
G_j″ ≥ 27/20 > 0（有理数評価のみ）⟹ 凸性による h_hi(j+2) 単一交叉の
独立再導出（追補⑥ R2 の別証明）+ k_off(j,2) ≈ π(2j+3)²/8+1
[ASYMPTOTIC・表一致 20/20]。

## 追補: PAIR-DOMINANCE（s 一般化）[PROVED・全称]

ARM-DOMINANCE（s=2）の一般化。s ≥ 2・k ≥ 2j+2s+2 で:

- h_lo(k−j−s−1) − h_lo(j+s) = 2 sin(u/4) sin((k−2j−2s−1)u) > 0
- h_hi(k−j−s−1) = h_hi(j+s)（MIRROR 対: k−1−(k−j−s−1) = j+s）

証明は ARM-DOMINANCE と同じ一般形（(r1+r2) = k−1・(k−1)u = π/4−u/4
⟹ (a1+a2)/2 = −u/4・sin > 0 は (k−2j−2s−1)u ≤ (k−5)u < π）。
**系: 右メンバー (c = j+s+1) 条件付き ⟹ 左メンバー (s) 条件付き**。
右腕の条件付き構造は項ごとに左側の鏡像に従属し、s=2 ペアが
「右腕は c = j+3 ちょうど」・右側の最後 ≤ linger を与える。
k < 2j+2s+1 ではペアの左右が入れ替わるため k ≥ 2j+2s+2 が本質
（(j,s,k) = (0,4,7) で発見・ラベリング問題と判明）。
機械 mode [9]: j=0..20・s=2..6・k ≤ 600・59,955 ペアで恒等式残差
3.0e-16・MIRROR 相等 2.2e-16・正値違反 0・含意違反 0・決定的 2 回 byte 一致。

## エピステミック状態

- ARM-DOMINANCE・LIFE-REDUCTION・(b)-CLOSE: [PROVED・全称・初等変形のみ]。
  機械（bclose.js・決定的・2 回 byte 一致）は補助確認: 恒等式残差
  3.0e-16/6.1e-16・全走査違反 0（GATE・FULL-INTERVAL・H-LO・
  LIFE-REDUCTION j=0..20 k ≤ 1500・(b) 直接 j=0..20 k ≤ 1600・22,291 ペア）。
- j = 0 の linger 交叉: [COMPUTED・k ≤ 10⁵] + R1 凹性評価の j=0 適用
  （(log R1)″ ≤ −7.3 < 0・追補⑥と同じ有理数評価）。
- k_off/k_death 閉形式: [ASYMPTOTIC]（floor(k*) = k_death は 20/20）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. (c) 一般 s ≥ 3 の端点評価の全称化（K2749 残る未解決・本 item の
   LIFE-REDUCTION は条件付き存在の判定を linger に帰着させたが、
   各 s の区間 [k_off(j,s)+1, k_death(j,s)] の閉形式精度は別課題）。
2. 符号構造法則（K2753 (4)）の k ≥ K(j) 全称証明は (b) には不要と判明
   （LIFE-REDUCTION が直接 (b) を与える）。法則自体の全称化は
   独立の整理課題として残存（情報価値は (b) クローズ後は低い）。
3. ARM-DOMINANCE の ep+ 側対応物（ep+ 窓での同種の差恒等式）の有無。
   PAIR-DOMINANCE（追補）により ep− 側の右→左従属は一般 s で閉じた。
   c_max(j) = 2j+3+⌊(j−1)/5⌋ の鋭い曲線（~2.2j）の導出には
   PAIR-DOMINANCE の従属だけでは足りず、別の包絡解析が必要。
