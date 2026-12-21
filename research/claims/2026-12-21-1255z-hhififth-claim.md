# Claim 2026-12-21-1255z — 五次展開 M_hi/M_lo・e4_hi/e4_lo・R₄ 閉形式（fast lane）

- **status: CLOSED (published as K2781)**
- **target**: K2780 次課題1（R₄ の閉形式 = m_hi·j の j⁻⁴ 係数）。
  五次展開 M_hi(c)・M_lo(c) の機械導出・交差方程式 j⁻⁵ 係数比較に
  よる e4_hi・e4_lo の確定。
- **検証ターゲット（K2780 COMPUTED 観測）**: Newton (d3est−d3)·j →
  +2.117（hi）/+3.130（lo）・dR3·j → R₄: +1.43 偶/+0.81 奇 at
  D=1.697・+1.06 at D=2.0 奇・+1.91 at D=2.697 奇・+2.58 at D≈2.55 偶。
- **方法**: engine4.py の五次版（ORD=6・B⁵ 項・d⁵/120・w⁵/120）+
  60 桁 Decimal 検証（回帰・Richardson・Newton・census 18 + random-j 12）。
- **成果物（予定）**: kit research/experiments/hhififth-1225z-20261221/・
  K item（K2781 予定・push 直前に再確認）・log・claim CLOSED。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003 進行中（無関係・push 直前 HEAD 再取得）。

## Results (closure)

- **K2781 として出版**（research/knowledge/items/K2781-hhififth.md）。
  K2780 次課題1をクローズ。
- **e4_hi = +2.117192416203921362034428188022915775845786771744575339304770
  [EXACT]**（観測 +2.117 と一致）・**e4_lo =
  +3.130081125101938496044238453228439089098128298757694904231089 [EXACT]**
  （観測 +3.130 と一致）。j⁻⁵ 交差方程式
  G′f+H′e−H″Γd+K′d+K″Γ²/2−L′Γ+M* = 0 の係数比較。
- **R₄(D,parity) 閉形式**（Y_even/Y_odd・w₃ = 2τ(2x₀x₁−x₀³−x₂)・
  x₂ = D2/α*）。R₄ は全サンプル点で正（R₃ と逆符号）。
  K2780 の 5 つの R₄ 推定がすべて確認。パリティギャップ
  −(3/4)w₁w₂−(3/2)τw₃+(5/4)τ³w₁ 精確（+0.6247 at D=1.697）。
- 検証 6 mode ALL OK・決定性 md5 528831cfdb58fa82a4b4c9f7b8f0ee9a・
  18 census + 12 random-j 全件 |dR4| ≤ 0.0074・dR4·j 有界 [−5.17,−1.49]・
  Newton (e4est−e4)·j → −3.162/−5.338（一定）。
- 副産物 [COMPUTED]: M_hi(chi0)・M_lo(c₀)・K_lo″/L_lo′(c₀) 60 桁値・
  **d3_lo の 66 桁 D2 による精密化**
  −1.935758518833261328758624497924283727489126165539365515219213121
  （K2780 出版値との差 5.56e-53 = 52 桁 D2 の継承誤差）・
  R₅ 推定（dR4·j）・e5 推定（−3.162/−5.338）。
- kit: research/experiments/hhififth-1225z-20261221/（fetch-back 全件
  byte-exact）・log: research/log/2026-12-21-hhififth-1225z.md。
  11×11 空盤 UNKNOWN 不変。
