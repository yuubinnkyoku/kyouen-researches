# Claim 2026-12-21-1225z — h_hi 三次展開 K_hi(c)・R₂ 閉形式・d2_hi 証明（fast lane）

- **status: OPEN**
- **target**: K2778 次課題1・2（research/experiments/hhiclosed-1115z-20261221/PROOF.md §7）。
  T_hi(j, α*j+c) の三次展開 1+G_hi/j+H_hi/j²+K_hi(c)/j³+O(j⁻⁴) の多項式閉形式、
  m_hi·j の j⁻³ 係数 R₂(D, parity) の閉形式、交点方程式 j⁻³ 係数比較による
  d2_hi の確定（候補 +γ_hi の証明または反例）。
- **方法**: 記号展開（sympy）+ 60 桁 Decimal 数値二経路検証（hhi.py 方式の拡張）+
  census 18 events + random-j での R₂ 再現 + Newton x_hi での d2_hi 収束検証。
- **成果物（予定）**: research/experiments/hhithird-1225z-20261221/（kit）・
  K item（K2779 予定・push 直前に再確認）・session log・claim CLOSED。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003 進行中（無関係・push 競合は push 直前 HEAD 再取得で回避）。
