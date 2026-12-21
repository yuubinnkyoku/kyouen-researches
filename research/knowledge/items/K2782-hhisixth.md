---
id: K2782
title: "命題 T_hi/T_lo 六次展開 N_hi(c)・N_lo(c)・交差の j⁻⁶ 係数 e5_hi・e5_lo・m_hi·j の j⁻⁵ 係数 R₅(D, parity) の閉形式 [PROVED級導出+60桁検証+独立機械的反転]: K2781 次課題1を解決。engine6.py（engine5.py の六次版・ORD=7・幾何級数 B⁶ 項・cos Taylor d⁶/720・cos w w⁶/720・x⁰..x⁵ 係数は engine5 と辞書単位完全一致の回帰検証）で N_hi(b)（6 次多項式 54 項）・N_lo(b)（60 項）を機械導出し、交点方程式の j⁻⁶ 係数比較 **G′g+H′f+H″(d²−2Γe)/2+K′e−K″Γd−K‴Γ³/6+L′d+L″Γ²/2−M′Γ+N* = 0**（ε² の j⁻⁴ 係数は d²−2Γe — ε の j⁻¹ 係数は −Γ）から **e5_hi = [C_step·e4_hi+H″(γ_hi²−2γ_hi·d3_hi)/2+Kc1·d3_hi−Kc2·γ_hi²−Kc3·γ_hi³/6+Lc1·γ_hi+Lc2·γ_hi²/2−M_hi′(chi0)·γ_hi+N_hi(chi0)]/C_step = −3.16173487970241534058225651568642060701514029786291943080822 [EXACT]**（K2781 Newton 観測 −3.162 の閉形式化・x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+d3_hi/j³+e4_hi/j⁴+e5_hi/j⁵+O(j⁻⁶)）・**e5_lo = [H_lo′·e4_lo+H_lo″·(D2²−2γ·d3_lo)/2+K_lo′·d3_lo−K_lo″·γ·D2−K_lo‴·γ³/6+L_lo′·D2+L_lo″·γ²/2−M_lo′(c₀)·γ+N_lo(c₀)]/C_step = −5.33786813822061014871079799263873245415174504251404361598728 [EXACT]**（観測 −5.338 の閉形式化）を確定。**R₅(D,parity) = −Z(parity,D)−S₆**（Z_even = w₁w₃+w₂²/2+2τw₄−τ²w₁²−(4/3)τ³w₂+(4/45)τ⁶・Z_odd = τw₄/2+w₁w₃/4+w₂²/8−τ²w₁²/16−τ³w₂/12+τ⁶/720・w₄ = 2τ(−x₄+2x₀x₂+x₁²−3x₀²x₁+x₀⁴)・x₄ = d3_lo/α* が cos 側に新規進入・cos Taylor の w⁶/720 項が初寄与）で m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+R₅/j⁵+O(j⁻⁶) が確定。R₅ は全サンプル点で負（R₄ と逆符号・絶対値単調増大）: R₅(1.697) = −2.7689 偶/−1.4853 奇・R₅(2.697) = −5.7235/−3.5926・R₅(3.697) = −11.6418/−8.2579。**K2781 の 5 つの R₅ 推定（−2.77/−1.49/−1.94/−3.59/−5.16）がすべて確認**。**符号バグの発見と自己相殠の教訓**: ε² の j⁻⁴ 係数の初回導出で −Γ の符号を落とし d²+2Γe と誤った — 誤りは E5_HI/E5_LO と S₆ の H″ 項に入ったが R₅ = −S₆−Z では −C_step·E5_LO 経由の誤差と自己相殠し、18 census + 12 random-j の有限観測では検出不能だった。独立機械的級数反転 mech.py（交差方程式不使用）が捕捉（pre-fix 残差 X_hi = −0.136・X_lo = −0.134）・修正後 mech は a₁..a₄ を既出版値と 1e-60 内・a₅ を E5_HI/E5_LO と 1e-68/1e-62 内・機械的 R₅ を R₅_closed と全 5 点 diff 0 で再現。検証: 60 桁 Decimal 6 mode + mech ALL OK（engine6 回帰 1e-71・K2780/K2781 出版定数 1e-58・N Richardson |d| ≤ 6.5e-11・Newton j=1e5..1e8 で (e5est−e5)·j → +4.948/+9.472 一定・18 census+12 random-j 全件 |dR5| ≤ 0.0144・dR5·j 有界 [+2.80,+10.43]・決定性 md5 aa63e657033310016549591d5965051d・mech d39a9b0943a561a9892f29a02cf21192）。副産物 [COMPUTED]: N_hi(chi0) = −0.44422794937708418889…・N_lo(c₀) = −1.41500959576735545325…・M_hi′(chi0) = +0.17323595443878713161…・K_lo‴(c₀) = −0.02651801726056981754…・L_lo″(c₀) = +0.21509510880626354262…・M_lo′(c₀) = +0.03668243311531511096…（60 桁）・a₆ 推定（(e5est−e5)·j → +4.948/+9.472）・R₆ 推定（dR5·j: +5.43 偶/+2.80 奇 at D=1.697）"
kind: proposition
status: computed
aliases:
- hhisixth
- t-hi-t-lo-sixth-order-expansion
- r5-closed-form
- e5-hi-e5-lo-crossing
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2781
  note: 次課題1（R₅ 閉形式）を解決。e5_hi/e5_lo が Newton 観測 −3.162/−5.338 と一致・R₅ が dR4·j の 5 推定とすべて一致
- type: related
  target: K2763
  note: 次課題1（剛性不等式）の素材: R..R₅ が閉形式化され m_hi·j ≥ C_step·D−0.3775/j−0.7272/j²−1.43/j³−2.85/j⁴−L/j⁵ の 5 項評価が組立可能（L = sup|R₅| はサンプル範囲で ≈11.7 at D=3.697 偶・D 全域での sup の確定と O(j⁻⁶) 剰余の明示定数が残件）
- type: related
  target: K2780
  note: ε² の j⁻⁴ 係数 d²−2Γe の符号規則は j⁻⁴/j⁻⁵ 式では現れず六次で初めて顕在化。mech.py の独立機械的反転は今後の交差方程式導出の標準検証器
artifacts:
- path: research/experiments/hhisixth-1225z-20261221/README.md
  role: writeup
  note: 主結果・符号バグと自己相殠の教訓・ファイル一覧・検証モード・エピステミック表
- path: research/experiments/hhisixth-1225z-20261221/PROOF.md
  role: proof
  note: §0 設定・§1 六次展開（機械導出・回帰）・§2 交差 j⁻⁶ 係数比較（e5_hi・e5_lo）・§3 R₅ 組立（Z・w₄・x₄）・§4 符号バグと自己相殠（検証方法論）・§5 検証 6 mode + mech・§6 エピステミック状態・§7 次課題
- path: research/experiments/hhisixth-1225z-20261221/engine6.py
  role: derivation-script
  note: 純 Python 記号級数エンジン六次版（x⁰..x⁵ 係数は engine5 と完全一致の回帰検証済み）
- path: research/experiments/hhisixth-1225z-20261221/hhisixth.py
  role: verification-script
  note: 60 桁 Decimal 検証スクリプト（mode1 恒等式回帰・mode2 N Richardson・mode3 Newton 両側・mode4 18 census・mode5 random-j・mode6 構造・決定的）
- path: research/experiments/hhisixth-1225z-20261221/mech.py
  role: verification-script
  note: 独立機械的級数反転検証器（交差方程式不使用・a₁..a₅ 再導出・機械的 R₅・pre-fix 残差の記録）
- path: research/experiments/hhisixth-1225z-20261221/outputs/hhisixth-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・md5 aa63e657033310016549591d5965051d）
- path: research/experiments/hhisixth-1225z-20261221/outputs/hhisixth-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
- path: research/experiments/hhisixth-1225z-20261221/outputs/mech-out.txt
  role: verification-output
  note: mech.py 出力（md5 d39a9b0943a561a9892f29a02cf21192）
- path: research/experiments/hhisixth-1225z-20261221/outputs/reg6.txt
  role: verification-output
  note: engine5↔engine6 回帰（x⁰..x⁵ 辞書単位完全一致）
---

## 概要

K2781（hhififth-1225z）の次課題1をクローズした。T_hi・T_lo の六次
漸近展開係数 N_hi(c)・N_lo(c) を機械導出し、(a) 交点方程式の j⁻⁶
係数比較による e5_hi・e5_lo の閉形式、(b) m_hi·j の j⁻⁵ 係数
R₅(D, parity) の閉形式、を 60 桁検証 + 独立機械的反転付きで確定した。
導出過程で ε² 係数の符号バグを発見・修正し、自己相殠する誤りが
合成量の有限観測で検出不能になるという検証方法論の教訓を得た。

## 主結果

    T_hi(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M/j⁵+N_hi(c)/j⁶+O(j⁻⁷)
    T_lo(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M/j⁵+N_lo(c)/j⁶+O(j⁻⁷)
    交差 j⁻⁶ 式: G′g+H′f+H″(d²−2Γe)/2+K′e−K″Γd−K‴Γ³/6
                +L′d+L″Γ²/2−M′Γ+N* = 0
    e5_hi = [C_step·e4_hi+H″(γ_hi²−2γ_hi·d3_hi)/2+Kc1·d3_hi
             −Kc2·γ_hi²−Kc3·γ_hi³/6+Lc1·γ_hi+Lc2·γ_hi²/2
             −M_hi′(chi0)·γ_hi+N_hi(chi0)]/C_step
          = −3.16173487970241534058225651568642060701514029786291943080822
    e5_lo = [H_lo′·e4_lo+H_lo″·(D2²−2γ·d3_lo)/2+K_lo′·d3_lo
             −K_lo″·γ·D2−K_lo‴·γ³/6+L_lo′·D2+L_lo″·γ²/2
             −M_lo′(c₀)·γ+N_lo(c₀)]/C_step
          = −5.33786813822061014871079799263873245415174504251404361598728
    m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+R₅/j⁵+O(j⁻⁶)
    R₅(D,parity) = −Z(parity,D)−S₆
    Z_even = w₁w₃+w₂²/2+2τw₄−τ²w₁²−(4/3)τ³w₂+(4/45)τ⁶
    Z_odd = τw₄/2+w₁w₃/4+w₂²/8−τ²w₁²/16−τ³w₂/12+τ⁶/720
    w₄ = 2τ(−x₄+2x₀x₂+x₁²−3x₀²x₁+x₀⁴)・x₄ = d3_lo/α*

- N_hi(chi0) = −0.444227949377084188893585792012006855943213794752697895418115165・
  N_lo(c₀) = −1.415009595767355453252988594576376585863522199616030309834948519・
  M_hi′(chi0) = +0.1732359544387871316085648939944978818352913581893278251087100462・
  K_lo‴(c₀) = −0.026518017260569817542076255695351972903303496522119391654845125・
  L_lo″(c₀) = +0.2150951088062635426165523826670752951103794206240799941322293937・
  M_lo′(c₀) = +0.0366824331153151109611931317613396862424322231139971371617796694。
- R₅ は全サンプル点で負（R₄ と逆符号・絶対値単調増大）:
  R₅(1.697) = −2.7689 偶/−1.4853 奇・R₅(2.000) = −3.4464/−1.9428・
  R₅(2.697) = −5.7235/−3.5926・R₅(3.697) = −11.6418/−8.2579。
  K2781 の 5 推定（−2.77/−1.49/−1.94/−3.59/−5.16）がすべて確認。
- 18 census + 12 random-j 全件で |dR5| ≤ 0.0144（j ≥ 5013 では
  ≤ 1.1e-3）・dR5·j ∈ [+2.80, +10.43] で有界。Newton j=1e5..1e8 で
  (e5est−e5)·j → +4.948（hi）/+9.472（lo）（一定）。
- **符号バグと自己相殠**: ε² の j⁻⁴ 係数は d²−2Γe（ε の j⁻¹ 係数は
  −Γ）。初回導出の d²+2Γe 誤りは E5_HI/E5_LO と S₆ に入ったが
  R₅ = −S₆−Z では自己相殠し有限観測では検出不能。mech.py の独立
  機械的級数反転が捕捉（pre-fix 残差 X_hi = −0.136・X_lo = −0.134）。
  教訓: 各定数を独立観測と突き合わせる・手導出の交差方程式は
  独立な機械的反転と照合する。
- 副産物 [COMPUTED]: a₆ 推定（+4.948/+9.472）・R₆ 推定
  （dR5·j: +5.43 偶/+2.80 奇 at D=1.697）。

## エピステミック状態

- N_hi・N_lo 多項式・e5_hi・e5_lo・R₅ 閉形式: **PROVED級導出**
  （明示的剰余付き Taylor・機械展開（engine6.py）+ 手証明可能な
  交差方程式係数比較・c コンパクト上一様・j ≥ j₀ 全称）
  + 60 桁 COMPUTED 検証 + 独立機械的反転（mech.py）による二重導出。
  O(j⁻⁷) 剰余の明示定数は非明示。
- R₆・a₆ 推定値: COMPUTED（次課題）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. 剛性不等式の明示定数化（K2763 次課題1）: R..R₅ が閉形式化された
   ため m_hi·j ≥ C_step·D−0.3775/j−0.7272/j²−1.43/j³−2.85/j⁴−L/j⁵
   の 5 項評価が組立可能（L = sup|R₅| はサンプル範囲で ≈11.7 at
   D=3.697 偶・D 全域での sup の確定と O(j⁻⁶) 剰余の明示定数が本丸）。
   **進捗 (K2783・stiffsup)**: L₁..L₅ が認証付きで確定
   （L₅ = 5.7235…・全 L_k は D_max・偶で達成。「≈11.7」は D=3.697 の
   定義域外プローブ値という corrigendum）。残る本丸は K₆ の明示定数
   （j ≥ 375 で m_hi > 0 には K₆ ≤ 3.484e14 が十分）。
2. a₆/R₆（七次展開・収穫逓減）: (e5est−e5)·j → +4.948/+9.472 と
   dR5·j（+5.43 偶/+2.80 奇 at D=1.697）が検証ターゲット。
   engine6.py の ORD を 8 に上げるだけ。
   **進捗 (K2784・hhiseventh)**: クローズ。e6_hi = +4.94827489192045654938…・
   e6_lo = +9.47212750027998255497…（閉形式・mech7 独立反転と
   4.45e-68/7.16e-62 一致）・R₆(D,parity) 閉形式（R₆ = −W−S₇・
   R₆(1.697) = +5.4270 偶/+2.8040 奇 = dR5·j 観測と一致）・
   L₆ = sup|R₆| = 11.6272…（D_max・偶・Sturm 認証）まで確定。
3. h_lo 側の三次〜六次展開（K2763 次課題2）: engine6.py に
   K_lo・L_lo・M_lo・N_lo が全てある。残るは h_lo margin の cos 側
   係数のみ。
4. e18 閉形式（K2777 次課題1・着手前に claims listing で stake 確認）。
