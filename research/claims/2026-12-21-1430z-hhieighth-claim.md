# Claim 2026-12-21-1430z — 八次展開 Q_hi(c)/Q_lo(c)・交差 j⁻⁸ 係数 e7_hi/e7_lo・R₇(D, parity) 閉形式・認証付き L₇（fast lane）

- **status: CLOSED**（Results: K2785 として出版・kit
  `research/experiments/hhieighth-1430z-20261221/`・log
  `research/log/2026-12-21-hhieighth-1430z.md`）
- **target**: K2784 次課題1（K₇ への道・八次展開）/ K2763 次課題1 の sup 台帳 R₇ までの拡張。
  T_hi/T_lo 八次展開（8 次係数 Q_hi(c)/Q_lo(c)）、出生点の e7_hi・e7_lo、
  m_hi·j の j⁻⁷ 係数 R₇(D, parity) の閉形式化・L₇ = sup|R₇| の認証付き確定・
  組立 7 項評価。
- **検証ターゲット（K2784 COMPUTED 観測）**:
  Newton j=1e5..1e8 で (e6est−e6)·j → −8.011（hi）/−17.325（lo）
  （hhiseventh mode 3）・30 イベントで dR6·j ∈ [−21.21, −5.39]
  （hhiseventh mode 4/5・R₇ は全イベントで負）。
- **結果（すべての検証ターゲットが閉形式で一致）**:
  e7_hi = −8.01141801946729184799…・e7_lo = −17.325808578744591702…
  （Newton 観測と一致・mech8 独立反転と 9.97e-68/6.59e-62 一致）・
  R₇ = −W₇−S₈ 閉形式（R₇(1.697) = −10.7555 偶/−5.3944 奇 = dR6·j 窓の
  下端と一致・30 イベント全件一致・dR7·j ∈ [+10.38, +43.41] で有界）・
  認証付き L₇ = sup|R₇| = 23.78742176785671068927（D_max・偶・Sturm・
  認証 bracket 幅 0・L₆/L₇ 比 2.046）・組立 7 項評価まで完了
  （j ≥ 5013 で margin +0.0509 → K₈ ≤ 2.031e28・残る未定は K₈ のみ）。
  検証: engine8 回帰（x⁰..x⁷ 完全一致）+ 60 桁 7 mode + mech8 +
  stiff7 mode A-D ALL OK・決定性 3 スクリプト 2 回 byte 一致。
- **方法**: engine7.py の ORD=9 化（回帰: x⁰..x⁷ 全係数が engine7 と
  完全一致）+ 交差方程式 j⁻⁸ 係数比較 + 独立機械的反転（mech8）+
  60 桁 Decimal 検証 + Sturm 認証（stiff7）。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003/12213 進行中（無関係）。
  push 直前 HEAD 再取得（dd9c5741・長期レーンコミット先行も
  claim コミット c43286af は履歴に無事・K2785 番号の空きを items で
  再確認済み）。
- **備考（出版インシデント・修復済み）**: 初回出版 cd7cce6c で
  push 経路の atob が非 ASCII ファイルを UTF-8 二重エンコードで
  破損（本パッケージ 7 ファイル + 1400z パッケージ由来 4 ファイル
  の計 11 ファイル・K2763 は 1400z 時点で無事だったが本 push で
  破損・K2784 item は 1400z で最初に破損し本 push で再破損）。
  本 claim を含む修復コミットで read_file 直接文字列経路により
  一括修復。詳細は log 2026-12-21-hhieighth-1430z.md の
  出版インシデント節。数値結果への影響なし。
- HEAD at stake: bd083683 (hhiseventh claim CLOSED (1400z fast lane): K2784 published - seventh-order P_hi/P_lo, e6_hi/e6_lo EXACT, R6(D,parity) closed)
