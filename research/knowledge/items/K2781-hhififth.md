---
id: K2781
title: "命題 T_hi/T_lo 五次展開 M_hi(c)・M_lo(c)・交差の j⁻⁵ 係数 e4_hi・e4_lo・m_hi·j の j⁻⁴ 係数 R₄(D, parity) の閉形式 [PROVED級導出+60桁検証]: K2780 次課題1を解決。engine5.py（engine4.py の五次版・ORD=6・幾何級数 B⁵ 項・sin Taylor d⁵/120・sin w w⁵/120・x⁰..x⁴ 係数は engine4 と辞書単位完全一致の回帰検証）で M_hi(b)・M_lo(b)（5 次多項式）を機械導出し、交点方程式の j⁻⁵ 係数比較 **G′f+H′e−H″Γd+K′d+K″Γ²/2−L′Γ+M* = 0**（K′ は ε の j⁻² 係数 d に結合・K2780 の j⁻⁴ 式と系統的整合）から **e4_hi = (C_step·d3_hi−H″γ_hi²+Kc1·γ_hi+Kc2·γ_hi²/2−Lc1·γ_hi+M_hi(chi0))/C_step = +2.117192416203921362034428188022915775845786771744575339304770 [EXACT]**（K2780 Newton 観測 +2.117 の閉形式化・x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+d3_hi/j³+e4_hi/j⁴+O(j⁻⁵)）・**e4_lo = (H_lo′(c₀)d3_lo−H_lo″γD2+K_lo′D2+K_lo″γ²/2−L_lo′γ+M_lo(c₀))/C_step = +3.130081125101938496044238453228439089098128298757694904231089 [EXACT]**（観測 +3.130 の閉形式化）を確定。**R₄(D, parity) = C_step·e4_lo−H′(chi0+D)d3_lo+H″γD2−K′(chi0+D)D2−K″(chi0+D)γ²/2+L′(chi0+D)γ−M_hi(chi0+D)−Y(parity,D)**（Y_even = w₁w₂+2τw₃−(4/3)τ³w₁・Y_odd = w₁w₂/4+τw₃/2−τ³w₁/12・w₃ = 2τ(2x₀x₁−x₀³−x₂)・x₂ = D2/α* が cos 側に新規進入）で m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+O(j⁻⁵) が確定。R₄ は全サンプル点で正（R₃ と逆符号）: R₄(1.697) = +1.4318 偶/+0.8071 奇・R₄(2.697) = +2.8423/+1.9065。**K2780 の 5 つの R₄ 推定（+1.43/+0.81/+1.06/+1.91/+2.58）がすべて確認**。**パリティギャップ R₄_even−R₄_odd = −(3/4)w₁w₂−(3/2)τw₃+(5/4)τ³w₁ は精確**（+0.6247 at D=1.697）。検証: 60 桁 Decimal 6 mode ALL OK（engine5 回帰 1e-71・K2780 出版 12 定数 1e-55・M Richardson |d| ≤ 3.2e-11・Newton j=1e5..1e8 で (e4est−e4)·j → −3.162/−5.338 一定・18 census+12 random-j 全件 |dR4| ≤ 0.0074・dR4·j 有界 [−5.17,−1.49]・決定性 md5 528831cfdb58fa82a4b4c9f7b8f0ee9a）。副産物 [COMPUTED]: M_hi(chi0) = 0.35926452458971029100…・M_lo(c₀) = 0.80029108750687785034…・K_lo″(c₀) = −0.10775776879896166234…・L_lo′(c₀) = 0.10195686687661557084…（60 桁）・**d3_lo の 66 桁 D2 による精密化** −1.935758518833261328758624497924283727489126165539365515219213121（K2780 出版値との差 5.56e-53 = 52 桁 D2 切り捨ての継承誤差）・R₅ 推定（dR4·j: −2.77 偶/−1.49 奇 at D=1.697）・e5 推定（−3.162/−5.338）"
kind: proposition
status: computed
aliases:
- hhififth
- t-hi-t-lo-fifth-order-expansion
- r4-closed-form
- e4-hi-e4-lo-crossing
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2780
  note: 次課題1（R₄ 閉形式）を解決。e4_hi/e4_lo が Newton 観測 +2.117/+3.130 と一致・R₄ が dR3·j の 5 推定とすべて一致。d3_lo を 66 桁 D2 で精密化（継承誤差 5.6e-53 解消）
- type: related
  target: K2763
  note: 次課題1（剛性不等式）の素材: R・R₂・R₃・R₄ が閉形式化され m_hi·j ≥ C_step·D−0.3775/j−0.7272/j²−1.43/j³−L/j⁴ の 4 項評価が組立可能（L = sup|R₄| ≈ 2.85・O(j⁻⁵) 剰余の明示定数が残件）
- type: related
  target: K2762
  note: T_lo 側五次展開（M_lo・e4_lo）まで確定し x* = α*j+c₀−γ/j+D2/j²+d3_lo/j³+e4_lo/j⁴+O(j⁻⁵)。D2 が cos 側 w₃ 経由で R₄ にも進入
artifacts:
- path: research/experiments/hhififth-1225z-20261221/README.md
  role: writeup
  note: 主結果・ファイル一覧・検証モード・エピステミック表
- path: research/experiments/hhififth-1225z-20261221/PROOF.md
  role: proof
  note: §0 設定・§1 五次展開（機械導出・回帰）・§2 交差 j⁻⁵ 係数比較（e4_hi・e4_lo）・§3 R₄ 組立（Y とパリティギャップ）・§4 d3_lo 精密化・§5 検証 6 mode・§6 エピステミック状態・§7 次課題
- path: research/experiments/hhififth-1225z-20261221/engine5.py
  role: derivation-script
  note: 純 Python 記号級数エンジン五次版（x⁰..x⁴ 係数は engine4 と完全一致の回帰検証済み）
- path: research/experiments/hhififth-1225z-20261221/hhififth.py
  role: verification-script
  note: 60 桁 Decimal 検証スクリプト（mode1 恒等式回帰・mode2 M Richardson・mode3 Newton 両側・mode4 18 census・mode5 random-j・mode6 構造・決定的）
- path: research/experiments/hhififth-1225z-20261221/outputs/hhififth-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・md5 528831cfdb58fa82a4b4c9f7b8f0ee9a）
- path: research/experiments/hhififth-1225z-20261221/outputs/hhififth-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
---

## 概要

K2780（hhifourth-1225z）の次課題1をクローズした。T_hi・T_lo の五次
漸近展開係数 M_hi(c)・M_lo(c) を機械導出し、(a) 交点方程式の j⁻⁵
係数比較による e4_hi・e4_lo の閉形式、(b) m_hi·j の j⁻⁴ 係数
R₄(D, parity) の閉形式、を 60 桁検証付きで確定した。

## 主結果

    T_hi(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M_hi(c)/j⁵+O(j⁻⁶)
    T_lo(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M_lo(c)/j⁵+O(j⁻⁶)
    交差 j⁻⁵ 式: G′f+H′e−H″Γd+K′d+K″Γ²/2−L′Γ+M* = 0
    e4_hi = (C_step·d3_hi−H″γ_hi²+Kc1·γ_hi+Kc2·γ_hi²/2
             −Lc1·γ_hi+M_hi(chi0))/C_step
          = +2.117192416203921362034428188022915775845786771744575339304770
    e4_lo = (H_lo′(c₀)·d3_lo−H_lo″·γ·D2+K_lo′·D2+K_lo″·γ²/2
             −L_lo′·γ+M_lo(c₀))/C_step
          = +3.130081125101938496044238453228439089098128298757694904231089
    m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+O(j⁻⁵)
    R₄(D,parity) = C_step·e4_lo−H′(chi0+D)·d3_lo+H″·γ·D2
                 −K′(chi0+D)·D2−K″(chi0+D)·γ²/2+L′(chi0+D)·γ
                 −M_hi(chi0+D)−Y(parity,D)
    Y_even = w₁w₂+2τw₃−(4/3)τ³w₁・Y_odd = w₁w₂/4+τw₃/2−τ³w₁/12
    w₃ = 2τ(2x₀x₁−x₀³−x₂)・x₂ = D2/α*
    parity gap（精確）: R₄_even−R₄_odd = −(3/4)w₁w₂−(3/2)τw₃+(5/4)τ³w₁

- M_hi(chi0) = +0.359264524589710291000045624049456749192383288769503079228924723・
  M_lo(c₀) = +0.800291087506877850344371124785741516916999468812358529803302334・
  K_lo″(c₀) = −0.107757768798961662340568204745990534814700924785915382169752563・
  L_lo′(c₀) = +0.101956866876615570836135609596414678844683815827829049147834298。
- R₄ は全サンプル点で正（R₃ と逆符号）:
  R₄(1.697) = +1.4318 偶/+0.8071 奇・R₄(2.000) = +1.7666/+1.0571・
  R₄(2.697) = +2.8423/+1.9065。K2780 の 5 推定（+1.43/+0.81/+1.06/
  +1.91/+2.58）がすべて確認。
- 18 census + 12 random-j 全件で |dR4| ≤ 0.0074（j ≥ 5013 では ≤ 6e-4）・
  dR4·j ∈ [−5.17, −1.49] で有界。Newton j=1e5..1e8 で
  (e4est−e4)·j → −3.162（hi）/−5.338（lo）（一定）。
- 副産物 [COMPUTED]: d3_lo 精密化
  −1.935758518833261328758624497924283727489126165539365515219213121
  （66 桁 D2・K2780 出版値との差 5.56e-53 = 継承誤差）・
  R₅ 推定（−2.77 偶/−1.49 奇 at D=1.697・−1.94 at D=2.0 奇・
  −3.59 at D=2.697 奇・−5.16 at D≈2.55 偶）。

## エピステミック状態

- M_hi・M_lo 多項式・e4_hi・e4_lo・R₄ 閉形式・パリティギャップ:
  **PROVED級導出**（明示的剰余付き Taylor・機械展開（engine5.py）+
  手証明可能な交差方程式係数比較・c コンパクト上一様・j ≥ j₀ 全称）
  + 60 桁 COMPUTED 検証（回帰・Richardson・Newton・18+12 点・
  決定性 2 回 byte 一致）。O(j⁻⁶) 剰余の明示定数は非明示。
- R₅・e5 推定値: COMPUTED（次課題）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. ~~R₅ の閉形式（六次展開 N_hi(c)・N_lo(c)・交差 e5 係数・cos 側 Z）。
   dR4·j 観測値（−2.77 偶/−1.49 奇 at D=1.697 等）・
   (e4est−e4)·j → −3.162/−5.338 が検証ターゲット。engine5.py の
   ORD を 7 に上げるだけ。~~ **CLOSED (K2782・hhisixth)**:
   e5_hi = −3.16173487970241534058…・e5_lo = −5.33786813822061014871…
   [EXACT]（Newton 観測 −3.162/−5.338 と一致）・R₅ = −Z(parity,D)−S₆
   閉形式（w₄・x₄ = d3_lo/α* が cos 側に新規進入）で 5 推定すべて
   確認。副産物として ε² 係数の符号バグ（正しくは d²−2Γe）を
   mech.py の独立機械的反転で捕捉・修正（R₅ 内では自己相殠により
   有限観測では検出不能だった）。
2. 剛性不等式の明示定数化（K2763 次課題1）: m_hi·j ≥
   C_step·D−0.3775/j−0.7272/j²−1.43/j³−L/j⁴ の 4 項評価
   （L = sup|R₄| ≈ 2.85・O(j⁻⁵) 剰余の明示定数が残件）。
3. h_lo 側の三次〜五次展開（K2763 次課題2）: engine5.py に
   K_lo・L_lo・M_lo が全てある。残るは h_lo margin の cos 側のみ。
4. e18 閉形式（K2777 次課題1・着手前に claims listing で stake 確認）。
