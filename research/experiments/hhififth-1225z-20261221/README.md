# hhififth-1225z-20261221 — 五次展開 M_hi/M_lo・e4_hi/e4_lo・R₄ 閉形式

K2780（hhifourth-1225z）の次課題 1 をクローズする高速レーン実験。

## 結果（要点）

1. **e4_hi 閉形式 [EXACT]** — 交点方程式の j⁻⁵ 係数比較。
   e4_hi = (C_step·d3_hi−H″γ_hi²+Kc1·γ_hi+Kc2·γ_hi²/2−Lc1·γ_hi
   +M_hi(chi0))/C_step = +2.117192416203921362034428188022915775845786771744575339304770。
   K2780 の Newton 観測 +2.117 を閉形式化。
2. **e4_lo 閉形式 [EXACT]** —
   e4_lo = (H_lo′·d3_lo−H_lo″·γ·D2+K_lo′·D2+K_lo″·γ²/2−L_lo′·γ
   +M_lo(c₀))/C_step = +3.130081125101938496044238453228439089098128298757694904231089。
   K2780 の Newton 観測 +3.130 を閉形式化。
3. **R₄(D, parity) 閉形式** — m_hi·j の j⁻⁴ 係数。R₄ は全サンプル点で
   正（R₃ と逆符号）。K2780 の 5 つの R₄ 推定（+1.43/+0.81/+1.06/
   +1.91/+2.58）がすべて確認。パリティギャップ
   −(3/4)w₁w₂−(3/2)τw₃+(5/4)τ³w₁ 精確（+0.6247 at D=1.697）。
4. 副産物 [COMPUTED]: M_hi(chi0)・M_lo(c₀)・K_lo″/L_lo′(c₀) の 60 桁値・
   d3_lo の 66 桁 D2 による精密化（継承誤差 5.6e-53 の解消）・
   R₅ 推定（dR4·j: −2.77 偶/−1.49 奇 at D=1.697）・
   e5 推定（(e4est−e4)·j → −3.162/−5.338）。
5. 構造: j⁻⁵ 交差方程式 G′f+H′e−H″Γd+K′d+K″Γ²/2−L′Γ+M* = 0 の
   係数添字規則（K′ は ε の j⁻² 係数 d に結合）が K2780 の j⁻⁴ 式と
   系統的に整合。

## ファイル

- `PROOF.md` — 導出と検証の全体（§4 に d3_lo 精密化）。
- `engine5.py` — engine4.py の五次版（ORD=6・B⁵ 項・d⁵/120・w⁵/120。
  x⁰..x⁴ 係数は engine4 と辞書単位で完全一致の回帰検証済み）。
- `hhififth.py` — 検証スクリプト（mode 1-6・60 桁 Decimal・決定的）。
- `outputs/hhififth-run{1,2}.txt` — 2 回実行（byte 一致・
  md5 528831cfdb58fa82a4b4c9f7b8f0ee9a）。
- `MANIFEST-sha256` — SHA-256。

## 検証モード

1. 恒等式・回帰（engine5 vs 公表閉形式・K2780 12 定数・e4 vs 観測）ALL OK
2. M_hi・M_lo vs 数値 Richardson ALL OK
3. Newton 両側交点（e4_hi・e4_lo）ALL OK
4. 18 census events R₄ 再現 ALL OK
5. random-j 12 点 ALL OK
6. R₄ 構造（D 依存・パリティギャップ）

## エピステミック状態

11×11 空盤は UNKNOWN（不変）。M_hi・M_lo・e4_hi・e4_lo・R₄ は
PROVED級導出 + 60 桁 COMPUTED 検証（O(j⁻⁶) 剰余の明示定数は非明示）。
R₅・e5 推定値は COMPUTED。verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
