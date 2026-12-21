# Claim 2026-12-21-1305z — 六次展開 N_hi/N_lo・e5_hi/e5_lo・R₅ 閉形式（fast lane）

- **status: OPEN**
- **target**: K2781 次課題1（R₅ の閉形式 = m_hi·j の j⁻⁵ 係数）。
  六次展開 N_hi(c)・N_lo(c) の機械導出・交差方程式 j⁻⁶ 係数比較に
  よる e5_hi・e5_lo の確定。
- **検証ターゲット（K2781 COMPUTED 観測）**: Newton (e4est−e4)·j →
  −3.162（hi）/−5.338（lo）・dR4·j → R₅: −2.77 偶/−1.49 奇 at
  D=1.697・−1.94 at D=2.0（奇）・−3.59 at D=2.697（奇）・
  −5.16 at D≈2.55（偶）。
- **方法**: engine5.py の六次版（ORD=7・B⁶ 項・cos Taylor d⁶/720・
  cos w w⁶/720）+ 60 桁 Decimal 検証（回帰・Richardson・Newton・
  census 18 + random-j 12）+ 独立機械的級数反転（mech.py）。
- **成果物（予定）**: kit research/experiments/hhisixth-1225z-20261221/・
  K item（K2782 予定・push 直前に再確認）・log・claim CLOSED。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003 進行中（無関係・push 直前 HEAD 再取得）。
