# Claim 2026-12-21-1400z — 七次展開 P_hi/P_lo・交差 j⁻⁷ 係数 e6_hi/e6_lo・R₆(D, parity) 閉形式（fast lane）

- **status: CLOSED**（Results: K2784 として出版・kit
  `research/experiments/hhiseventh-1400z-20261221/`・log
  `research/log/2026-12-21-hhiseventh-1400z.md`）
- **target**: K2782 次課題2（R₆ の閉形式・七次展開）/ K2783 次課題2。
  T_hi/T_lo 七次展開（7 次係数 P_hi(c)/P_lo(c)）、出生点
  x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+d3_hi/j³+e4_hi/j⁴+e5_hi/j⁵+e6_hi/j⁶+O(j⁻⁷)
  の e6_hi・x* 側の e6_lo、m_hi·j の j⁻⁶ 係数 R₆(D, parity) の閉形式化。
- **検証ターゲット（K2782/K2783 COMPUTED 観測）**:
  (e5est−e5)·j → +4.948（hi）/+9.472（lo）（K2782 mode 3）・
  dR5·j → R₆: +5.43 偶/+2.80 奇 at D=1.697（K2782 §3）・
  30 イベントで R₆ ∈ [+2.804, +10.430]（K2783 R₆ 推定）。
- **結果（すべての検証ターゲットが閉形式で一致）**:
  e6_hi = +4.94827489192045654938…・e6_lo = +9.47212750027998255497…
  （Newton 観測と一致・mech7 独立反転と 4.45e-68/7.16e-62 一致）・
  R₆ = −W−S₇ 閉形式（R₆(1.697) = +5.4270 偶/+2.8040 奇・
  30 イベント全件一致・dR6·j ∈ [−21.21, −5.39] で有界）・
  認証付き L₆ = sup|R₆| = 11.62721969085399654180（D_max・偶・
  Sturm・K2783 外挿 ≈11-12 の確定）・組立 6 項評価まで完了
  （j ≥ 5013 で margin +0.0509 → K₇ ≤ 4.05e24・残る未定は K₇ のみ）。
  検証: engine7 回帰（x⁰..x⁶ 完全一致）+ 60 桁 7 mode + mech7 +
  stiff6 mode A-D ALL OK・決定性 3 スクリプト 2 回 byte 一致。
- **方法**: engine6.py の ORD=8 化（回帰: x⁰..x⁶ 全係数が engine6 と
  完全一致することを機械検証）+ 交差方程式 j⁻⁷ 係数比較 +
  独立機械的反転（mech 方式・K2782 §4 教訓）+ 60 桁 Decimal 検証
  （census 18 + random-j 12・Newton j=1e5..1e8）。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003/12213 進行中（無関係）。
  push 直前 HEAD 再取得（8a899d7a = 本 claim のまま・K2784 番号空きを
  items で再確認済み）。
- HEAD at stake: 3dc6dee2 (n11-12213 env-reset addendum (1225z takeover): host died ~13:2xZ right after sli)
