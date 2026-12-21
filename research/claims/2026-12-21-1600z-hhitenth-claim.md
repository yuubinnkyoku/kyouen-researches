# Claim 2026-12-21-1600z — 十次展開 V_hi(c)/V_lo(c)・交差 j⁻¹⁰ 係数 e9_hi/e9_lo・R₉(D, parity) 閉形式・認証付き L₉（fast lane）

- **status: OPEN**
- **target**: K2786 次課題1（K₉ の明示定数化・十次展開）/ K2763 次課題1
  の sup 台帳 R₉ までの拡張。T_hi/T_lo 十次展開（10 次係数
  V_hi(c)/V_lo(c)・engine10 は eng10prep kit で回帰 ALL OK 済み）、
  出生点の e9_hi/e9_lo 閉形式化（交差方程式 j⁻¹⁰ 係数比較・k9
  スロットを閉じる）、m_hi·j の j⁻⁹ 係数 R₉(D, parity) = −W₉−S₁₀
  の閉形式化（τ¹⁰ 純定数 +4τ¹⁰/14175 の再登場に注意・W₉ は偶数次
  で純定数が現れる）、認証付き L₉ = sup|R₉| の Sturm 確定、
  組立 9 項評価（残る未定は K₁₀ のみ）。
- **検証ターゲット（K2786 COMPUTED 観測）**:
  Newton 6 点フィットで e9_hi = −22.556・e9_lo = −61.938
  （hhininth mode 3）・30 イベントで R9(frac) 観測全負
  （even −89..−48・odd −50..−26・R₉ < 0 と予想 = R₈ と符号反転）。
- **方法**: engine10.py（eng10prep・x⁰..x⁹ が engine9 と辞書単位完全
  一致の回帰済み）+ 交差方程式 j⁻¹⁰ 係数比較 + 独立機械的反転
  （mech10）+ 60 桁 Decimal 検証（census + HP パイプライン prec 140）+
  Sturm 認証（stiff9・L₉ と実根カウント）。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 28003/29892/30208 進行中（無関係）。push 直前に
  HEAD 再取得・K2787 番号の空きを items で再確認予定。
- HEAD at stake: 7e34ce3344c52d960308585bfd03979482f84747
