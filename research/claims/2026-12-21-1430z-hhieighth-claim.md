# Claim 2026-12-21-1430z — 八次展開 Q_hi(c)/Q_lo(c)・交差 j⁻⁸ 係数 e7_hi/e7_lo・R₇(D, parity) 閉形式・認証付き L₇（fast lane）

- **status: OPEN**
- **target**: K2784 次課題1（K₇ への道・八次展開）/ K2763 次課題1 の sup 台帳 R₇ までの拡張。
  T_hi/T_lo 八次展開（8 次係数 Q_hi(c)/Q_lo(c)）、出生点の e7_hi・e7_lo、
  m_hi·j の j⁻⁷ 係数 R₇(D, parity) の閉形式化・L₇ = sup|R₇| の認証付き確定・
  組立 7 項評価。
- **検証ターゲット（K2784 COMPUTED 観測）**:
  Newton j=1e5..1e8 で (e6est−e6)·j → −8.011（hi）/−17.325（lo）
  （hhiseventh mode 3）・30 イベントで dR6·j ∈ [−21.21, −5.39]
  （hhiseventh mode 4/5・R₇ は全イベントで負）。
- **方法**: engine7.py の ORD=9 化（回帰: x⁰..x⁷ 全係数が engine7 と
  完全一致）+ 交差方程式 j⁻⁸ 係数比較 + 独立機械的反転（mech8）+
  60 桁 Decimal 検証 + Sturm 認証（stiff7）。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003/12213 進行中（無関係・
  push 直前 HEAD 再取得・K2785 番号の空きを push 直前に再確認）。
- HEAD at stake: bd083683 (hhiseventh claim CLOSED (1400z fast lane): K2784 published - seventh-order P_hi/P_lo, e6_hi/e6_lo EXACT, R6(D,parity) closed)
