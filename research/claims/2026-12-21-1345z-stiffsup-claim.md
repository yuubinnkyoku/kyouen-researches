# Claim 2026-12-21-1345z — 剛性不等式 5 項評価の認証付き定数 L₁..L₅（fast lane）

- **status: OPEN**
- **target**: K2763 次課題1（剛性不等式の明示定数化）の前半 /
  K2782 次課題1。m_hi·j 展開係数 R..R₅（すべて D の多項式）の
  sup 定数 L_k = sup|R_k(D, parity)| を定義域
  D ∈ (c₀−chi0, c₀−chi0+1] で厳密有理数 Sturm 孤立化により
  認証付きで確定し、5 項評価を組立る。
- **検証ターゲット（K2778〜K2782 引用値）**: worst R = −0.3775
  （K2778）・0.7272（K2779）・1.43（K2780）・2.85（K2781）・
  L = sup|R₅|（K2782・「≈11.7」は定義域外プローブ値の疑い）。
- **方法**: D-多項式組立（engine 多項式の二項展開・Decimal 72 桁）+
  hhisixth.py R_k_closed との一致検証 + 厳密有理数（Fraction）
  Sturm 孤立化による認証付き sup + grid 20001 点交差検証 +
  census/random-j 30 イベントでの R₆ 有界性確認。
- **成果物（予定）**: kit research/experiments/stiffsup-1225z-20261221/・
  K item（K2783 予定・push 直前に再確認）・log・claim CLOSED。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003 進行中（無関係・push 直前 HEAD 再取得）。
