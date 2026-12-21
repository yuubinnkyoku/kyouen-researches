---
id: K2780
title: "命題 T_hi/T_lo 四次展開 L_hi(c)・L_lo(c)・交差の j⁻⁴ 係数 d3_hi・d3_lo・m_hi·j の j⁻⁴ 係数 R₃(D, parity) の閉形式 [PROVED級導出+60桁検証]: K2779 次課題1・2を解決。engine4.py（K2779 engine.py の四次版・T_hi/T_lo 両 builder）で L_hi(b)・L_lo(b)（4 次多項式）を機械導出し、交点方程式の j⁻⁴ 係数比較から **d3_hi = γ_hi+H″γ_hi²/(2C_step)−Kc1·γ_hi/C_step+L_hi(chi0)/C_step = −1.519284955759937685686552657734898908172735001943124086562 [EXACT]**（K2779 Newton 観測 −1.5193 の閉形式化・出生点 x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+d3_hi/j³+O(j⁻⁴)）・**d3_lo = (H_lo′(c₀)D2+H_lo″γ²/2−K_lo′(c₀)γ+L_lo(c₀))/C_step = −1.935758518833261328758624497924283727489126165539365570779 [EXACT]**（x* = α*j+c₀−γ/j+D2/j²+d3_lo/j³+O(j⁻⁴)）を確定。**R₃(D, parity) = C_step·d3_lo−(C_step+H″D)D2−H″γ²/2+(Kc1+Kc2D+Kc3D²/2)γ−L_hi(chi0+D)−X(parity,D)**（X_even = w₁²/2+2τw₂−2τ⁴/3・X_odd = w₁²/8+τw₂/2−τ⁴/24・w₁ = −2τx₀・w₂ = 2τ(x₀²−x₁)・x₀ = (chi0+D−1)/α*・x₁ = −γ/α*）で m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+O(j⁻⁴) が確定。R₃ は全サンプル点で負（R₃(1.697) = −0.7528 偶/−0.4548 奇 = K2779 COMPUTED 推定と一致）・**パリティギャップ R₃_even−R₃_odd = −(3w₁²/8+3τw₂/2−5τ⁴/8) は精確**。検証: 60 桁 Decimal 6 mode ALL OK（engine vs K2778/K2761 公表閉形式 1e-71・Richardson |d| ≤ 1.5e-11・Newton j=1e5..1e8 で (d3est−d3)·j → +2.117/+3.130 一定・18 census+12 random-j 全件 |dR3| ≤ 0.0038・dR3·j 有界 [+0.81,+2.59]・決定性 md5 23282e7f9a31382b5e9419c4ee1d2ab1）。副産物 [COMPUTED]: L_hi(chi0)・L_lo(c₀)・Lc1..Lc4・H_lo′/H_lo″/K_lo′(c₀) の 60 桁値・D2 の 66 桁拡張・R₄ 推定（dR3·j: +1.43 偶/+0.81 奇 at D=1.697・j=375 と 1.7e7 で同一値）。技術 lesson: L_hi(chi0+D) の 1 次打ち切り（v1）は dR3·j ∝ j の発散残差を生む・取りこぼし = Lc2D²/2+Lc3D³/6+Lc4D⁴/24 が v1 残差 −0.1913 と符号違いで完全一致"
kind: proposition
status: computed
aliases:
- hhifourth
- t-hi-t-lo-fourth-order-expansion
- r3-closed-form
- d3-hi-d3-lo-crossing
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2779
  note: 次課題1（d3_hi 閉形式）・次課題2（R₃ 閉形式）を解決。d3_hi 観測 −1.5193 と R₃ 推定 −0.75/−0.45 がともと閉形式値と一致
- type: extends
  target: K2762
  note: T_lo 側四次展開（L_lo・d3_lo）を追加し x* = α*j+c₀−γ/j+D2/j²+d3_lo/j³+O(j⁻⁴) まで確定。D2 を 66 桁に拡張（恒等式 D2 = (K_lo(c₀)−H_lo′(c₀)γ)/C_step の直接計算・公表 52 桁と 3.8e-53 一致）
- type: related
  target: K2763
  note: 次課題1（剛性不等式）の素材が揃った: m_hi·j ≥ C_step·D−0.3775/j−0.7272/j²−L/j³ の L = sup|R₃| ≈ 1.43（O(j⁻⁴) 剰余の明示定数が残件）
- type: related
  target: K2761
  note: T_lo の K_lo(c)・L_lo(c) が engine4 で機械導出され h_lo 側三次・四次展開（K2763 次課題2）の障壁が消えた
artifacts:
- path: research/experiments/hhifourth-1225z-20261221/README.md
  role: writeup
  note: 主結果・ファイル一覧・検証モード・エピステミック表
- path: research/experiments/hhifourth-1225z-20261221/PROOF.md
  role: proof
  note: §0 設定・§1 四次展開（機械導出）・§2 交差 j⁻⁴ 係数比較（d3_hi・d3_lo）・§3 R₃ 組立（X とパリティギャップ）・§4 v1 バグの解剖（L-tail）・§5 検証 6 mode・§6 エピステミック状態・§7 次課題
- path: research/experiments/hhifourth-1225z-20261221/engine4.py
  role: derivation-script
  note: 純 Python 記号級数エンジン四次版（T_hi/T_lo 両 builder・G/H は K2778/K2761 公表閉形式と 1e-71 一致の相互検証）
- path: research/experiments/hhifourth-1225z-20261221/hhifourth.py
  role: verification-script
  note: 60 桁 Decimal 検証スクリプト（mode1 恒等式・mode2 Richardson・mode3 Newton 両側・mode4 18 census・mode5 random-j・mode6 構造・決定的）
- path: research/experiments/hhifourth-1225z-20261221/outputs/hhifourth-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・md5 23282e7f9a31382b5e9419c4ee1d2ab1）
- path: research/experiments/hhifourth-1225z-20261221/outputs/hhifourth-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
---

## 概要

K2779（hhithird-1225z）の次課題1・2をクローズした。T_hi・T_lo の
四次漸近展開係数 L_hi(c)・L_lo(c) を機械導出し、(a) 交点方程式の
j⁻⁴ 係数比較による d3_hi・d3_lo の閉形式、(b) m_hi·j の j⁻⁴ 係数
R₃(D, parity) の閉形式、を 60 桁検証付きで確定した。

## 主結果

    T_hi(j, α*j+c) = 1 + G_hi/j + H_hi/j² + K_hi/j³ + L_hi(c)/j⁴ + O(j⁻⁵)
    T_lo(j, α*j+c) = 1 + G_lo/j + H_lo/j² + K_lo/j³ + L_lo(c)/j⁴ + O(j⁻⁵)
    d3_hi = γ_hi + H″γ_hi²/(2C_step) − Kc1·γ_hi/C_step + L_hi(chi0)/C_step
          = −1.519284955759937685686552657734898908172735001943124086562
      ⟹ x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+d3_hi/j³+O(j⁻⁴)
    d3_lo = (H_lo′(c₀)D2 + H_lo″γ²/2 − K_lo′(c₀)γ + L_lo(c₀))/C_step
          = −1.935758518833261328758624497924283727489126165539365570779
      ⟹ x* = α*j+c₀−γ/j+D2/j²+d3_lo/j³+O(j⁻⁴)
    m_hi·j = C_step·D + R/j + R₂/j² + R₃/j³ + O(j⁻⁴)
    R₃(D, parity) = C_step·d3_lo − (C_step+H″D)·D2 − H″γ²/2
                  + (Kc1+Kc2D+Kc3D²/2)·γ − L_hi(chi0+D) − X(parity,D)
    X_even = w₁²/2+2τw₂−2τ⁴/3・X_odd = w₁²/8+τw₂/2−τ⁴/24
    w₁ = −2τx₀・w₂ = 2τ(x₀²−x₁)・x₀ = (chi0+D−1)/α*・x₁ = −γ/α*
    parity gap（精確）: R₃_even − R₃_odd = −(3w₁²/8+3τw₂/2−5τ⁴/8)

- L_hi(chi0) = −0.271391138884695789734656337492536397221350050013269475633348・
  L_lo(c₀) = −0.423543549678933929161852162510076732467593988108860841458021・
  Lc1 = −0.04986324905030930549…・Lc2 = +0.08178098283488072263…・
  Lc3 = +0.07955405178170945263…・Lc4 = +0.02499893549435634397…・
  H_lo′(c₀) = +0.10980022525777598165…・H_lo″(c₀) = +0.03670870846319728620…・
  K_lo′(c₀) = −0.12989710620276926850…（60 桁）。
- R₃ は全サンプル点（D ∈ [1.697, 2.697]・両パリティ）で負:
  R₃(1.697) = −0.7528 偶/−0.4548 奇（K2779 推定と一致）・
  R₃(2.000) = −0.9196/−0.5933・R₃(2.697) = −1.4274/−1.0305。
- 18 census + 12 random-j 全件で |dR3| ≤ 0.0038（j ≥ 5013 では ≤ 3e-4）・
  dR3·j ∈ [+0.81, +2.59] で有界。Newton 両側 j=1e5..1e8 で
  (d3est−d3)·j → +2.117（hi）/+3.130（lo）（一定・O(1/j) 収束）。
- 副産物 [COMPUTED]: R₄ 推定 dR3·j = +1.43 偶/+0.81 奇 at D=1.697
  （j = 375 と j = 1.7e7 で同一値・j 5 桁で安定）・D2 の 66 桁拡張
  1.286212071467741006954506639716712351819858714613912137645123。

## エピステミック状態

- L_hi・L_lo 多項式・d3_hi・d3_lo・R₃ 閉形式・パリティギャップ:
  **PROVED級導出**（明示的剰余付き Taylor・機械展開（engine4.py）+
  手証明可能な交差方程式係数比較・c コンパクト上一様・j ≥ j₀ 全称）
  + 60 桁 COMPUTED 検証（公表閉形式一致・Richardson・Newton・18+12 点・
  決定性 2 回 byte 一致）。O(j⁻⁵) 剰余の明示定数は非明示。
- R₄ 推定値: COMPUTED（次課題）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. ~~R₄ の閉形式（五次展開 M_hi(c)・M_lo(c)・交差 e4 係数・cos 側の
   次係数 Y）。dR3·j の観測値（+1.43 偶/+0.81 奇 at D=1.697 等）が
   検証ターゲット。engine4.py の ORD を 6 に上げるだけで機械導出可能。~~
   **CLOSED (K2781・1255z)**: e4_hi = +2.1171924162039…・
   e4_lo = +3.1300811251019…（Newton 観測 +2.117/+3.130 と一致）・
   R₄(D,parity) = C_step·e4_lo−H′(chi0+D)d3_lo+H″γD2−K′(chi0+D)D2
   −K″(chi0+D)γ²/2+L′(chi0+D)γ−M_hi(chi0+D)−Y(parity,D)。
   R₄ は全サンプル点で正・5 推定すべて確認・パリティギャップ
   −(3/4)w₁w₂−(3/2)τw₃+(5/4)τ³w₁ 精確。
2. 剛性不等式の明示定数化（K2763 次課題1）: R・R₂・R₃ が閉形式化された
   ため m_hi·j ≥ C_step·D−0.3775/j−0.7272/j²−L/j³ の 3 項評価が組立可能
   （L = sup|R₃| ≈ 1.43・O(j⁻⁴) 剰余の明示定数が残件）。
3. h_lo 側の三次・四次展開（K2763 次課題2・Λ 残差 +3.10/j² の閉形式）:
   engine4.py の T_lo builder に K_lo・L_lo が既にあり残るは cos 側のみ。
4. e18 閉形式（K2777 次課題1・着手前に claims listing で stake 確認）。
