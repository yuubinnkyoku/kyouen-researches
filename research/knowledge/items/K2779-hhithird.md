---
id: K2779
title: "命題 T_hi 三次展開 K_hi(c) と m_hi·j の j⁻³ 係数 R₂(D, parity) の閉形式・d2_hi = +γ_hi [PROVED級導出+60桁検証]: K2778 次課題1・2を解決。機械導出（純Python記号級数エンジン・(sA,cA,sB,cB,√2,τ,b_w) モノミアル多項式係数）で T_hi(j,αj+c) = 1+G_hi/j+H_hi/j²+K_hi(c)/j³+O(j⁻⁴) の三次係数 K_hi(b_w)（3次多項式）を確定し、**K_hi(chi0) = 4√2·τ² [EXACT]**（b_w = −1 で τ・τ³ 係数が sin(B−A) = −√2/2・cos(A−B) = √2/2 により完全消去・3 経路 5e-69 一致）を経て交点方程式 j⁻³ 係数比較から **d2_hi = +γ_hi [EXACT]** を証明（出生点の自己相似形 x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+O(j⁻³)・γ_hi = π/(4√(√2−1)) が j⁻¹・j⁻² 両係数に出現・K2778 mode 3 観測 (γ_hi_j−γ_hi)·j → −1.220331 = −γ_hi の正体）。**R₂(D, parity) = C_step(D2−2γ_hi+γ)+D(H″γ−Kc1)−Kc2D²/2−Kc3D³/6+c_τ(chi0+D−1)/α***（D の 3 次多項式・Kc1 = −0.03297610937860534940…・Kc2 = −0.07341741692639457241…・Kc3 = −0.02651801726056981754… = K_hi の chi0 での c 微分・c_τ = 4τ² 偶/τ² 奇 = (1−cos φ)·j の Ψ 係数）で m_hi·j = C_step·D+R/j+R₂/j²+O(j⁻³) が確定。**parity gap R₂_even−R₂_odd = 3τ²(chi0+D−1)/α* は精確**（frac→1 で +0.13357935908997… = K2778 観測 +0.134 の正体）。K2778 の粗い線形フィット（偶 ~0.31D−0.13・奇 ~0.30D−0.24）は 3 次多項式の chord（slope +0.3232/切片 −0.1445・+0.3012/−0.2408）として定量的に説明。検証: 60 桁 Decimal 6 mode ALL OK（K₀ 3 経路・手 t/a 形式 vs engine 多項式 7 点 2e-71・K_hi 数値 Richardson |d| ≤ 4.9e-12・Newton j=1e4..1e8・18 census + 12 random-j 全件 |dR2| ≤ 0.0020・dR2·j 有界で R₃ = O(1) 確認・決定性 2 回 byte 一致 md5 1ace76410e4e04b5e349f019c00fa204）。副産物 [COMPUTED]: d3_hi ≈ −1.5193（(γ_hi_j−γ_hi+γ_hi/j)·j² が j=1e4..1e8 で 4 桁安定）・R₃(D=1.697) ≈ −0.75 偶/−0.45 奇（abs/rel 2 独立推定が一致）。"
kind: proposition
status: computed
aliases:
- hhithird
- t-hi-third-order-expansion
- r2-closed-form
- d2-hi-self-similar-crossing
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2778
  note: 次課題1（R₂ 閉形式）・次課題2（d2_hi = +γ_hi 証明）を解決。R₂ の D 線形観測は 3 次多項式の chord と判明・parity gap +0.134 の正体は 3τ²(chi0+D−1)/α*
- type: extends
  target: K2762
  note: delta3（T_lo 三次展開・K2762 方式）の T_hi 版として K_hi(c) を機械導出。D2（x* の j⁻² 係数・K2762）が R₂ の定数項 C_step(D2−2γ_hi+γ) に初登場
- type: related
  target: K2763
  note: 次課題1（剛性不等式）の素材が揃った: m_hi·j ≥ C_step·D − 0.3775/j − 0.7272/j² − L/j³ の 3 項評価が組立可能（L = R₃ の sup・O(j⁻⁴) 剰余の明示定数が残件）
- type: related
  target: K2761
  note: γ（T_lo 側一次交差定数）が R₂ の D 線形項 H″·γ と定数項 C_step·γ に再登場し T_lo/T_hi 両側の定数系が一つの三次形式に結合
artifacts:
- path: research/experiments/hhithird-1225z-20261221/README.md
  role: writeup
  note: 主結果・ファイル一覧・検証モード・エピステミック表
- path: research/experiments/hhithird-1225z-20261221/PROOF.md
  role: proof
  note: §0 設定・§1 三次展開（機械導出）・§2 K_hi(chi0) = 4√2τ²（grouping 消去）・§3 交点方程式 j⁻³ 係数比較（d2_hi）・§4 R₂ 組立（Ψ とパリティギャップ）・§5 検証 6 mode・§6 エピステミック状態・§7 次課題
- path: research/experiments/hhithird-1225z-20261221/engine.py
  role: derivation-script
  note: 純 Python 記号級数エンジン（1/j 級数×多項式係数の sin/cos 加法定理展開・G_hi/H_hi は K2778 閉形式と 1e-72 一合の相互検証）
- path: research/experiments/hhithird-1225z-20261221/hhit.py
  role: verification-script
  note: 60 桁 Decimal 検証スクリプト（mode1 恒等式・mode2 K_hi 3 経路・mode3 Newton d3_hi・mode4 18 census・mode5 random-j・mode6 構造・決定的）
- path: research/experiments/hhithird-1225z-20261221/outputs/hhit-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・md5 1ace76410e4e04b5e349f019c00fa204）
- path: research/experiments/hhithird-1225z-20261221/outputs/hhit-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
---

## 概要

K2778（hhiclosed-1115z）の次課題1・2をクローズした。T_hi の三次
漸近展開係数 K_hi(c) を機械導出し、(a) K_hi(chi0) = 4√2·τ² という
精密消去恒等式、(b) 交点方程式の j⁻³ 係数比較による d2_hi = +γ_hi
の証明、(c) m_hi·j の j⁻³ 係数 R₂(D, parity) の閉形式、の 3 点を
60 桁検証付きで確定した。

## 主結果

    T_hi(j, α*j+c) = 1 + G_hi/j + H_hi/j² + K_hi(c)/j³ + O(j⁻⁴)
    K_hi(chi0) = 4√2·τ²  [EXACT・τ/τ³ 係数の完全消去]
    d2_hi = +γ_hi [EXACT]
      ⟹ x_hi = α*j + chi0 − γ_hi/j + γ_hi/j² + O(j⁻³)   （自己相似形）
    m_hi·j = C_step·D + R/j + R₂/j² + O(j⁻³)
    R₂(D, parity) = C_step·(D2 − 2γ_hi + γ) + D·(H″·γ − Kc1)
                   − Kc2·D²/2 − Kc3·D³/6 + c_τ·(chi0 + D − 1)/α*
    parity gap（精確）: R₂_even − R₂_odd = 3τ²·(chi0 + D − 1)/α*

- Kc1 = −0.03297610937860534940…・Kc2 = −0.07341741692639457241…・
  Kc3 = −0.02651801726056981754…（K_hi の chi0 での c 微分・多項式微分で精確）。
- c_τ = 4τ²（偶）/ τ²（奇）: (1−cos φ)·j = Φ/j + Ψ/j² + O(j⁻³) の
  Ψ = −c_τ·(chi0+D−1)/α* に由来。
- K2778 観測の再現: parity gap at frac→1 = +0.133579（観測 +0.134）・
  chord slope 偶 +0.3232/奇 +0.3012（粗フィット 0.31/0.30）・
  R₂(1.697) = +0.4040/+0.2704・R₂(2.697) = +0.7271/+0.5716。
- 18 census + 12 random-j 全件で |dR2| ≤ 0.0020（j ≥ 5013 では ≤ 2e-4）・
  dR2·j ∈ [−1.31, −0.45] で有界（R₃ = O(1)・abs/rel 2 独立推定が
  R₃(D=1.697) ≈ −0.75 偶/−0.45 奇 で一致）。
- 副産物 [COMPUTED]: d3_hi ≈ −1.5193
  （(γ_hi_j−γ_hi+γ_hi/j)·j² が j = 1e4..1e8 で 4 桁安定）。

## エピステミック状態

- K_hi 多項式・K_hi(chi0) = 4√2τ²・d2_hi = +γ_hi・R₂ 閉形式・
  パリティギャップ: **PROVED級導出**（明示的剰余付き Taylor・機械展開
  （engine.py）+手証明可能な grouping・c コンパクト上一様・j ≥ j₀ 全称）
  + 60 桁 COMPUTED 検証（K₀ 3 経路・K_hi 3 経路・Newton・18+12 点・
  決定性 2 回 byte 一致）。
- d3_hi ≈ −1.5193・R₃ の大きさ: COMPUTED（次課題）。
- O(j⁻⁴) 剰余の明示定数: 未取得。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. ~~d3_hi の閉形式（四次展開 L_hi(c)・交点方程式 j⁻⁴ 係数比較）。
   観測値 −1.5193 との照合で検証可能。~~
   **CLOSED (K2780・1225z)**: d3_hi = γ_hi+H″γ_hi²/(2C_step)
   −Kc1·γ_hi/C_step+L_hi(chi0)/C_step
   = −1.519284955759937685686552657734898908172735001943124086562 [EXACT]
   （観測 −1.5193 と一致）。
2. ~~R₃ の閉形式（m_hi·j の j⁻⁴ 係数・L_hi と Ψ の次の係数 X から組立）。
   abs/rel 2 独立推定がすでに一致しているため検証は容易。~~
   **CLOSED (K2780・1225z)**: R₃(D,parity) = C_step·d3_lo−(C_step+H″D)D2
   −H″γ²/2+(Kc1+Kc2D+Kc3D²/2)γ−L_hi(chi0+D)−X(parity,D)。
   R₃(1.697) = −0.7528 偶/−0.4548 奇（本 item の COMPUTED 推定と一致）・
   パリティギャップ −(3w₁²/8+3τw₂/2−5τ⁴/8) 精確。
3. 剛性不等式の明示定数化（K2763 次課題1）: R・R₂ の閉形式化により
   m_hi·j ≥ C_step·D − 0.3775/j − 0.7272/j² − L/j³ の 3 項評価が可能
   （L = R₃ の sup・O(j⁻⁴) の明示定数が残件）。j ≥ 375 では第 3 項まで
   で m_hi > 0 の見込み。
4. h_lo 側の三次展開（K2763 次課題2・Λ 残差 +3.10/j² の閉形式）:
   engine.py の T_lo 版（u = (τ/j)(1+b/j+b²/j²+b³/j³)・b = (3−4c)/(4α*)）
   で同一機構が適用可能。
