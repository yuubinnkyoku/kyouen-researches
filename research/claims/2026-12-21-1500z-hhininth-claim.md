# Claim 2026-12-21-1500z — 九次展開 U_hi(c)/U_lo(c)・交差 j⁻⁹ 係数 e8_hi/e8_lo・R₈(D, parity) 閉形式・認証付き L₈・符号交互 R₆>0・R₇<0・R₈>0 の Sturm 認証（fast lane）

- **status: CLOSED**（Results: K2786 として出版・kit
  `research/experiments/hhininth-1500z-20261221/`・log
  `research/log/2026-12-21-hhininth-1500z.md`）
- **target**: K2785 次課題1（K₉ への道・九次展開）/ K2785 次課題2
  （符号交互の全称形式化）/ K2763 次課題1 の sup 台帳 R₈ までの拡張。
  T_hi/T_lo 九次展開（9 次係数 U_hi(c)/U_lo(c)）、出生点の e8_hi・e8_lo、
  m_hi·j の j⁻⁸ 係数 R₈(D, parity) の閉形式化・L₈ = sup|R₈| の認証付き
  確定・R₆/R₇/R₈ の符号交互の Sturm 認証・組立 8 項評価。
- **検証ターゲット（K2785 COMPUTED 観測）**:
  Newton j=1e5..1e7 で (e7est−e7)·j → +13.308（hi）/+32.450（lo）
  （hhieighth mode 3）・30 イベントで dR7·j ∈ [+10.38, +43.41]
  （hhieighth mode 4/5・R₈ は全イベントで正と予想）。
- **結果（すべての検証ターゲットが閉形式で一致）**:
  e8_hi = +13.30813634…・e8_lo = +32.45049447…（Newton 観測と一致・
  mech9 独立反転と 2.11e-67/8.53e-64 一致）・R₈ = −W₈−S₉ 閉形式
  （R₈(1.697) = +21.5143 偶/+10.5293 奇・30 イベント全件一致・
  R₈ は定義域全体・両パリティで正 = R₇ と符号反転）・認証付き
  L₈ = sup|R₈| = 48.94567902349122771462（D_max・偶・Sturm・認証
  bracket 幅 0・L₇/L₈ 比 2.058）・**符号交互 R₆>0・R₇<0・R₈>0 の
  Sturm 認証**（実根 0 個の明示出力・両パリティ・K2785 次課題2 を
  クローズ）・組立 8 項評価まで完了（j ≥ 5013 で margin +0.0509 →
  K₉ ≤ 1.018e32・残る未定は K₉ のみ）。
  付随成果: 9 次ノイズフロアの完全特性化（census π 誤差の j⁰
  ブラケット混入を特定・HP パイプライン prec 140 で除去・
  |dR8| ≤ 7.2e-4 全 12 イベント）・e9 ウィンドウ（e9_hi = −22.556・
  e9_lo = −61.938・6 点フィット）・c ドリフトの OPEN 特性化
  （c ≈ +5.07e-9・4 条件で非代数・非 π 誤差・非パイプラインと
  判定・10 次キットで判別予定）。
  検証: engine9 回帰（x⁰..x⁸ 完全一致）+ 60 桁 7 mode + mech9 +
  stiff8 mode A-D ALL OK・決定性 3 スクリプト 2 回 byte 一致。
- **方法**: engine8.py の ORD=10 化（回帰: x⁰..x⁸ 全係数が engine8 と
  完全一致）+ 交差方程式 j⁻⁹ 係数比較 + 独立機械的反転（mech9）+
  60 桁 Decimal 検証（census + HP パイプライン prec 140）+
  Sturm 認証（stiff8・L₈ と実根カウント）。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003 進行中（無関係）。push 直前 HEAD
  再取得・K2786 番号の空きを items で再確認済み。
- HEAD at stake: 5461b059 (n11-27514 ck24 (1415z): +484117/404470/104142 all LOSS(2) two-impl @15M (57/59), 0 WIN, 0 legal mismatch)
