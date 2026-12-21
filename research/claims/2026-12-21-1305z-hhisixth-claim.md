# Claim 2026-12-21-1305z — 六次展開 N_hi/N_lo・e5_hi/e5_lo・R₅ 閉形式（fast lane）

- **status: CLOSED (published as K2782)**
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
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003 進行中（無関係・push 直前 HEAD 再取得）。

## Results (closure)

- **K2782 として出版**（research/knowledge/items/K2782-hhisixth.md）。
  K2781 次課題1をクローズ。
- **e5_hi = −3.16173487970241534058225651568642060701514029786291943080822
  [EXACT]**（観測 −3.162 と一致）・**e5_lo =
  −5.33786813822061014871079799263873245415174504251404361598728 [EXACT]**
  （観測 −5.338 と一致）。j⁻⁶ 交差方程式
  G′g+H′f+H″(d²−2Γe)/2+K′e−K″Γd−K‴Γ³/6+L′d+L″Γ²/2−M′Γ+N* = 0
  の係数比較。
- **R₅(D,parity) 閉形式**（R₅ = −Z(parity,D)−S₆・Z_even/Z_odd・
  w₄ = 2τ(−x₄+2x₀x₂+x₁²−3x₀²x₁+x₀⁴)・x₄ = d3_lo/α* が cos 側に
  新規進入・cos Taylor の w⁶/720 項が初寄与）。R₅ は全サンプル点で
  負（R₄ と逆符号・絶対値単調増大）。K2781 の 5 つの R₅ 推定が
  すべて確認。
- **符号バグの発見と自己相殠の教訓**: ε² の j⁻⁴ 係数は d²−2Γe
  （ε の j⁻¹ 係数は −Γ）であり d²+2Γe ではない。誤りは E5_HI/E5_LO
  と S₆ に入ったが R₅ = −S₆−Z では −C_step·E5_LO 経由で自己相殠し、
  census/random-j の有限観測では検出不能だった。独立機械的級数反転
  mech.py が捕捉（pre-fix 残差 X_hi = −0.136・X_lo = −0.134）。
  修正後 mech は a₁..a₄ 既出版値と 1e-60 内・a₅ = E5_HI/E5_LO と
  1e-68/1e-62 内・機械的 R₅ = R₅_closed 全 5 点 diff 0。
- 検証 6 mode + mech ALL OK・決定性 2 回 byte 一致
  （hhisixth.py md5 aa63e657033310016549591d5965051d・mech 出力
  md5 d39a9b0943a561a9892f29a02cf21192）・18 census + 12 random-j
  全件 |dR5| ≤ 0.0144・dR5·j 有界 [+2.80, +10.43]・Newton
  (e5est−e5)·j → +4.948/+9.472（一定・a₆ 次オーダー観測）。
- 副産物 [COMPUTED]: N_hi(chi0)・N_lo(c₀)・M_hi′(chi0)・K_lo‴/L_lo″/
  M_lo′(c₀) の 60 桁値・a₆ 推定（+4.948/+9.472）・R₆ 推定
  （dR5·j: +5.43 偶/+2.80 奇 at D=1.697）。
- kit: research/experiments/hhisixth-1225z-20261221/（fetch-back 全件
  byte-exact）・log: research/log/2026-12-21-hhisixth-1225z.md。
  11×11 空盤 UNKNOWN 不変。
