# Claim 2026-12-21-1400z — 七次展開 P_hi/P_lo・交差 j⁻⁷ 係数 e6_hi/e6_lo・R₆(D, parity) 閉形式（fast lane）

- **status: OPEN**
- **target**: K2782 次課題2（R₆ の閉形式・七次展開）/ K2783 次課題2。
  T_hi/T_lo 七次展開（7 次係数 P_hi(c)/P_lo(c)）、出生点
  x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+d3_hi/j³+e4_hi/j⁴+e5_hi/j⁵+e6_hi/j⁶+O(j⁻⁷)
  の e6_hi・x* 側の e6_lo、m_hi·j の j⁻⁶ 係数 R₆(D, parity) の閉形式化。
- **検証ターゲット（K2782/K2783 COMPUTED 観測）**:
  (e5est−e5)·j → +4.948（hi）/+9.472（lo）（K2782 mode 3）・
  dR5·j → R₆: +5.43 偶/+2.80 奇 at D=1.697（K2782 §3）・
  30 イベントで R₆ ∈ [+2.804, +10.430]（K2783 R₆ 推定）。
- **方法**: engine6.py の ORD=8 化（回帰: x⁰..x⁶ 全係数が engine6 と
  完全一致することを機械検証）+ 交差方程式 j⁻⁷ 係数比較 +
  独立機械的反転（mech 方式・K2782 §4 教訓）+ 60 桁 Decimal 検証
  （census 18 + random-j 12・Newton j=1e5..1e8）。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003/12213 進行中（無関係・
  push 直前 HEAD 再取得・K2784 番号の空きを push 直前に再確認）。
- HEAD at stake: 3dc6dee2 (n11-12213 env-reset addendum (1225z takeover): host died ~13:2xZ right after sli)
