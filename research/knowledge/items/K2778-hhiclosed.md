---
id: K2778
title: "命題 h_hi 側 O(1/j) 補定数の閉形式 Λ_hi と T_hi 二次交差定数 γ_hi [PROVED級導出+60桁検証]: bandwin-0630z が観測した rel_hi·j の極限（−1.762 偶 / −1.381 奇・frac 依存 −1.461/−1.641/−1.390）が **Λ_hi(frac, parity) = (γ_hi−γ)/D − 1 − κ·D − Φ/(C_step·D)**（D = c₀−chi0+1−frac・κ = (S+τ(√2−1))/(α*·S) = 0.24671227469601909530946359195996690909113922185031470655863…・Φ = 2τ² 偶 / τ²/2 奇・定数項 −1 は精確）に確定（K2763 次課題3・K2764 次課題2を解決）。導出: T_hi の二次展開 T_hi(j,αj+c) = 1+G_hi(c)/j+H_hi(c)/j²+O(j⁻³)（G_hi 一次・H_hi 二次多項式・b_w = (1−c)/α*）と三つの精確恒等式 **H_hi(chi0) = −2√2τ²・H_hi_b(−1) = −2τS（⟹ H_hi′(chi0) = C_step 精確）・H_hi_bb = 4τ(S+τ(√2−1))** から。**T_hi 側二次交差定数 γ_hi = π/(2√2S) = π/(4√(√2−1)) = 1.22033122553794584751261489259089047433620911704239846019121…**（3 表示 60 桁一致）で x_hi = α*j+chi0−γ_hi/j+O(j⁻²)（K2756 追補2 の次項・K_hi 出生点の精密化）。**parity gap は精確**: Λ_even−Λ_odd = −(3τ²/2)/(C_step·D)（frac→1 で −0.38128 = 観測 −0.381）。絶対形式: m_hi·j = C_step·D+R/j+O(j⁻²)・R = C_step(γ_hi−γ−D)−H_hi_bb·D²/(2α*²)−Φ。極限値: 偶 frac→1 = −1.761925・奇 frac→1 = −1.380643・奇 0.697373 = −1.461072・奇 frac→0 = −1.641487（bandwin 観測を完全再現）。**corrigendum**: K2763/K2764 記録の「−1.754 偶」は j=375 の j 有限値で真の偶極限は −1.7619。検証: 60 桁 Decimal 5 mode（恒等式 11 件・G_hi/H_hi 2 経路・Newton x_hi 5 点・bandwin 18 census events dev·j ∈ [+2.14,+3.20]・random-j 12 点 frac 0.0097..0.87 全件一致）+ 決定性 2 回 byte 一致（md5 7a0644804704dfb418d7453935994a18）。副産物 [COMPUTED]: (γ_hi_j−γ_hi)·j → −1.220331 ≈ −γ_hi ⟹ d2_hi = +γ_hi 候補（三次展開で証明可能・次課題）。"
kind: proposition
status: computed
aliases:
- hhiclosed
- hhi-o1j-closed-form
- gamma-hi-crossing-constant
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2763
  note: 次課題3（h_hi 側 O(1/j) 補定数 −1.754/−1.381 の閉形式）を解決。Λ_hi 閉形式・γ_hi・parity gap・corrigendum（−1.754 は j=375 の有限値・真の偶極限 −1.7619）。h_hi margin 則の二次精密化 m_hi·j = C_step·D+R/j+O(j⁻²) は次課題1（剛性不等式）の二項評価の素材
- type: extends
  target: K2764
  note: 次課題2（h_hi 側補定数の閉形式）を解決。e4fourth-0715z の rel_hi 観測（−1.754/−1.381）の全 frac・parity 依存が閉形式で確定
- type: extends
  target: K2761
  note: 手法（二次展開+交点方程式+60 桁 Newton/Richardson 検証）の T_hi 版。γ（K2761）・d₂（K2762）と対になる T_hi 側定数系 γ_hi・d2_hi を確定
- type: related
  target: K2756
  note: 追補2 の一次定数系（chi0 = α*+1・G_hi(chi0) = 0・x_hi = α*j+chi0+O(1/j)）の二次精密化。x_hi = α*j+chi0−γ_hi/j+O(j⁻²) で K_hi 出生点 j₀ の予測が二次まで可能に
- type: related
  target: K2758
  note: BAD 定義（BAD_c: cos(w)−T_hi・BAD_s: cos(w/2)−T_hi）の margin に閉形式が乗った。h_hi 側は漸近的に常に発火（K2763）の定量的裏付け
- type: related
  target: K2762
  note: delta3 の三次展開手法が次課題（R₂ の閉形式・d2_hi 証明）で T_hi 側に再利用される
artifacts:
- path: research/experiments/hhiclosed-1115z-20261221/README.md
  role: writeup
  note: 主結果・ファイル一覧・再現手順・エピステミック表
- path: research/experiments/hhiclosed-1115z-20261221/PROOF.md
  role: proof
  note: §0設定・§1 T_hi 二次展開・§2 三恒等式（γ_hi 導出）・§3 交点二次化と d2_hi 候補・§4 margin 組立（Λ_hi・R・parity gap）・§5 検証 5 mode・§6 エピステミック状態・§7 次課題
- path: research/experiments/hhiclosed-1115z-20261221/hhi.py
  role: verification-script
  note: 60 桁 Decimal 検証スクリプト（mode1 恒等式・mode2 G_hi/H_hi 2 経路・mode3 Newton・mode4 18 census events・mode5 random-j・決定的）
- path: research/experiments/hhiclosed-1115z-20261221/outputs/hhi-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・md5 7a0644804704dfb418d7453935994a18）
- path: research/experiments/hhiclosed-1115z-20261221/outputs/hhi-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
---

## 概要

bandwin-0630z（K2763）が観測した h_hi 側相対補正 rel_hi·j の極限
（−1.762 偶 / −1.381 奇・frac 依存 −1.461 at 0.697 / −1.641 at frac→0 /
−1.390 at 0.958）を、T_hi の二次漸近展開と三つの精確恒等式から
閉形式 Λ_hi(frac, parity) として確定した。K2763 次課題3・
K2764 次課題2をクローズ。

## 主結果

    γ_hi = π/(2√2·S) = π/(4·√(√2−1)) = 1.22033122553794584751261489259089047433620911704239846019121…
    x_hi = α*j + chi0 − γ_hi/j + O(j⁻²)          （T_hi 実交点・chi0 = α*+1 厳密）
    κ = (S+τ(√2−1))/(α*·S) = 0.24671227469601909530946359195996690909113922185031470655863…
    Φ = 2τ²（偶）・τ²/2（奇）,  D = c₀−chi0+1−frac ∈ (1.697, 2.697)
    rel_hi·j → Λ_hi(frac, parity) = (γ_hi−γ)/D − 1 − κ·D − Φ/(C_step·D)
    m_hi·j = C_step·D + R/j + O(j⁻²),  R = C_step(γ_hi−γ−D) − H_hi_bb·D²/(2α*²) − Φ
    parity gap（精確）: Λ_even − Λ_odd = −(3τ²/2)/(C_step·D)
    極限値: 偶 frac→1 = −1.761925・奇 frac→1 = −1.380643・
            奇 0.697373 = −1.461072・奇 frac→0 = −1.641487

- 定数項 −1 は H_hi′(chi0) = C_step（精確恒等式）による精確値。
- 三恒等式: H_hi(chi0) = −2√2τ²・H_hi_b(−1) = −2τS・
  H_hi_bb = 4τ(S+τ(√2−1))（b_w 非依存・cos(π/4+2τ) = √2−1 は F=1 の言い換え）。
- corrigendum: K2763/K2764 の「−1.754 偶」は j=375（frac 0.998392）の
  j 有限値。真の偶極限は −1.7619（j ≥ 5013 の偶イベントはすべて
  −1.761/−1.762 で矛盾しない）。
- 副産物 [COMPUTED]: (γ_hi_j−γ_hi)·j → −1.220331 ≈ −γ_hi ⟹
  d2_hi = +γ_hi 候補（成立すれば x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+…
  の自己相似形）。R₂（j⁻³ 係数）は D にほぼ線形
  （偶 ~0.31D−0.13・奇 ~0.30D−0.24）。

## エピステミック状態

- T_hi 二次展開・γ_hi・Λ_hi・R・κ・Φ・parity gap・定数項 −1:
  PROVED級導出（明示的剰余付き Taylor・手証明可能・c コンパクト上一様・
  j ≥ j₀ 全称）+ 60 桁 COMPUTED 検証（2 経路・Newton・18 census +
  12 random-j・決定性 2 回 byte 一致）。
- d2_hi 候補・R₂ の D 線形構造・corrigendum: COMPUTED。
- O(j⁻³) 剰余の明示定数: 未取得（剛性不等式への組込みが次課題）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. ~~R₂（m_hi·j の j⁻³ 係数）の閉形式: T_hi 三次展開 K_hi(c)
   （K2762 delta3 方式の T_hi 版）。~~
   **CLOSED (K2779・1225z)**: R₂(D, parity) = C_step(D2−2γ_hi+γ)+D(H″γ−Kc1)−Kc2D²/2−Kc3D³/6+c_τ(chi0+D−1)/α*（D の 3 次多項式・c_τ = 4τ² 偶/τ² 奇）。parity gap 3τ²(chi0+D−1)/α* が精確（frac→1 で +0.133579 = 観測 +0.134 の正体）。線形フィット（偶 0.31D−0.13・奇 0.30D−0.24）は chord（+0.3232/−0.1445・+0.3012/−0.2408）として定量的に説明。18 census + 12 random-j 全件 |dR2| ≤ 0.0020。詳細は K2779・research/experiments/hhithird-1225z-20261221/。
2. ~~d2_hi = +γ_hi の証明（三次展開の交点方程式 j⁻³ 係数比較）。~~
   **CLOSED (K2779・1225z)**: K_hi(chi0) = 4√2·τ² [EXACT]（b_w = −1 で τ・τ³ 係数が完全消去・3 経路 5e-69 一致）から d2_hi = +γ_hi が EXACT に確定。出生点は自己相似形 x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+O(j⁻³)・mode 3 観測 −1.220331 = −γ_hi の正体。副産物: d3_hi ≈ −1.5193 [COMPUTED]。
3. 剛性不等式への組込み（K2763 次課題1）: m_hi·j ≥ C_step·D − |R(D)|/j
   の二項形式で h_hi 側の明示的 j₀（worst D = 2.697 偶で R = −0.3775
   ⟹ j ≥ 3 で正・O(j⁻³) 制御が残件）。
   → K2779 で R₂ が閉形式化されたため 3 項評価（− 0.7272/j² − L/j³）
   まで組立可能（L = R₃ の sup・O(j⁻⁴) の明示定数が残件）。
4. h_lo 側 Λ(frac)（K2763）と Λ_hi(frac, parity) の対構造の一般化
   （frac 依存の正体は双方とも H′/H_hi′ の c 依存で同型）。
