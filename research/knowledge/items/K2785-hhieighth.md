---
id: K2785
title: "命題 八次展開 Q_hi(c)・Q_lo(c)・交差の j⁻⁸ 係数 e7_hi・e7_lo・m_hi·j の j⁻⁷ 係数 R₇(D, parity) 閉形式・認証付き L₇ = sup|R₇| [PROVED級導出+60桁検証+独立機械的反転+Sturm認証]: K2784 次課題1を解決。engine8.py（engine7.py の八次版・ORD=9・幾何級数 B⁸ 項・cos +d⁸/40320・cosw +w⁸/40320・x⁰..x⁷ 係数は engine7 と辞書単位完全一致の回帰検証）で Q_hi(b)（8 次多項式 88 項）・Q_lo(b)（96 項）を機械導出し、交差方程式の j⁻⁸ 係数比較 **G′k₇+H′h+H″(df+e²/2−Γg)+K′g+K″(de−Γf)+K‴(Γ²e−Γd²)/2+L′f+L″(d²−2Γe)/2+L‴Γ²d/2+L⁗Γ⁴/24+M′e−M″Γd−M‴Γ³/6+N′d+N″Γ²/2−P′Γ+Q = 0**（G′ = −C_step）から **e7_hi = −8.01141801946729184799257989504676168185619573239641453191023 [EXACT]**（K2784 Newton 観測 −8.011 の閉形式化・x_hi = α*j+chi0−γ_hi/j+…+e7_hi/j⁷+O(j⁻⁸)）・**e7_lo = −17.3258085787445917024710473426541159195191519249943892891339 [EXACT]**（観測 −17.325 の閉形式化）を確定。**R₇(D,parity) = −W₇(parity,D)−S₈**（W₇_even = 2τw₆+w₁w₅+w₂w₄+w₃²/2−(4/3)τ³w₄−2τ²w₁w₃−τ²w₂²−τw₁²w₂−w₁⁴/24+(4/15)τ⁵w₂+(1/3)τ⁴w₁²−(2/315)τ⁸・W₇_odd = τw₆/2+w₁w₅/4+w₂w₄/4+w₃²/8−(1/12)τ³w₄−(1/8)τ²w₁w₃−(1/16)τ²w₂²−(1/16)τw₁²w₂−w₁⁴/384+(1/240)τ⁵w₂+(1/192)τ⁴w₁²−τ⁸/40320・w₆ = 2τ(−x₅+2x₀x₄+2x₁x₃+x₂²−3x₀²x₃−6x₀x₁x₂−x₁³+4x₀³x₂+6x₀²x₁²−5x₀⁴x₁+x₀⁶)・x₅ = e5_lo が cos 側に初進入・τ⁸ 純定数項が W に初登場）で m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+R₅/j⁵+R₆/j⁶+R₇/j⁷+O(j⁻⁸) が確定。R₇ は定義域全体・両パリティで負（R₆ の全正と符号反転）: R₇(1.697) = −10.7555 偶/−5.3944 奇（K2784 dR6·j 窓の下端と一致）・R₇(2.697) = −23.7874/−13.2354。30 イベント（census 18+random-j 12）全件で R7_obs と一致・dR7·j ∈ [+10.38, +43.41] で有界 → R₈ 有限・経験的範囲 [+10.381, +43.412]（全正）。**認証付き L₇ = sup|R₇(D,parity)| = 23.787421767856710689265160770003**（D_max・偶・Sturm 孤立化・認証 bracket 幅 0・L₆/L₇ 比 2.046 で倍々構造が継続・L₆ は stiff6 多項式から再認証で K2784 出版値と完全一致）・奇 13.235359128637881274603718401003。**組立 7 項評価** m_hi·j ≥ C_step·D−Σ_{k≤7} L_k/j^k−K₈/j⁸（L₁..L₅ = K2783 認証値・L₆ = K2784 認証値（再認証）・L₇ = 本項目）で sup 台帳 R₁..R₇ が閉じ、残る未定は O(j⁻⁸) 剰余の明示定数 K₈ のみ。margin: j ≥ 5013 で +0.050934308 → K₈ ≤ 2.031e28・j ≥ 375 では 7 項のみでもまだ負（−0.8857・L₁/j 支配・不変）。mech8.py の独立機械的級数反転（交差方程式不使用）が a₇(hi) = E7_HI と 9.97e-68・a₇(lo) = E7_LO と 6.59e-62・R7_mech = R7_closed 全 7 点 diff 0 で二重導出（a₈ は 8 次展開では不決定 — R₇ が j⁻⁷ 残差である構造の反映）。e8 推定 (e7est−e7)·j → +13.308（hi）/+32.450（lo）（j ≤ 1e7・COMPUTED・j=1e8 は精度限界）。検証: engine8 回帰（x⁰..x⁷ 完全一致）+ 60 桁 Decimal 7 mode + mech8 + stiff7 mode A-D ALL OK・決定性 md5（hhieighth bcb4722b06268f4bec5c41a7f0f540aa・mech8 599110cd19966069a0c9c4b1bfe6e785・stiff7 7a03bea6eba9f477b3e41110787431b5）"
kind: proposition
status: computed
aliases:
- hhieighth
- eighth-order-expansion
- r7-closed-form
- e7-hi-e7-lo-crossing
- certified-l7
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2784
  note: 次課題1（K₇ への道・八次展開）を解決。e7_hi = −8.01142…・e7_lo = −17.32581…（Newton 観測 −8.011/−17.325 の閉形式化）・R₇ 閉形式（R₇(1.697) = −10.7555 偶/−5.3944 奇 = dR6·j 窓の下端と一致）
- type: related
  target: K2763
  note: 次課題1（剛性不等式の明示定数化）の sup 台帳 R₇ まで拡張。L₇ = 23.7874…（D_max・偶・認証 bracket 幅 0）・7 項評価まで組立（残る未定は K₈ のみ）
- type: related
  target: K2783
  note: Sturm 認証枠組み（stiff.py）の八次適用。L₆ 再認証で K2784 出版値 11.6272… と完全一致（回帰）
artifacts:
- path: research/experiments/hhieighth-1430z-20261221/README.md
  role: writeup
  note: 主結果・ファイル一覧・検証モード・エピステミック表・技術 lesson
- path: research/experiments/hhieighth-1430z-20261221/PROOF.md
  role: proof
  note: §0 設定・§1 八次展開（機械導出・回帰）・§2 交差 j⁻⁸ 係数比較（e7_hi・e7_lo）・§3 R₇ 組立（W₇・w₆・S₈・τ⁸ 項）・§4 認証付き L₇（Sturm・L₆ 再認証）・§5 組立 7 項評価と margin・§6 エピステミック状態・§7 次課題
- path: research/experiments/hhieighth-1430z-20261221/engine8.py
  role: derivation-script
  note: 純 Python 記号級数エンジン八次版（ORD=9・x⁰..x⁷ 係数は engine7 と完全一致の回帰検証済み）
- path: research/experiments/hhieighth-1430z-20261221/hhieighth.py
  role: verification-script
  note: 60 桁 Decimal 検証スクリプト（mode0 回帰・mode1 定数・mode2 Q Richardson・mode3 Newton 両側・mode4 18 census・mode5 random-j・mode6 構造・決定的）
- path: research/experiments/hhieighth-1430z-20261221/mech8.py
  role: verification-script
  note: 独立機械的級数反転検証器（交差方程式不使用・a₁..a₇ 再導出・機械的 R₇・R₆ 再チェック）
- path: research/experiments/hhieighth-1430z-20261221/stiff7.py
  role: verification-script
  note: R₇ D-多項式組立 + 厳密有理数 Sturm 孤立化による認証付き sup L₇ + L₆ 再認証 + 組立 7 項評価 + margin 解析（mode A-D・決定的）
- path: research/experiments/hhieighth-1430z-20261221/engine6.py
  role: derivation-script
  note: K2782 kit と同一（依存・sha256 3b0ee808…）
- path: research/experiments/hhieighth-1430z-20261221/engine7.py
  role: derivation-script
  note: K2784 kit と同一（依存・sha256 63db8acc…）
- path: research/experiments/hhieighth-1430z-20261221/hhisixth.py
  role: verification-script
  note: K2782 kit と同一（依存・R₅ 閉形式・census 機構・sha256 ca3f9d30…）
- path: research/experiments/hhieighth-1430z-20261221/hhiseventh.py
  role: verification-script
  note: K2784 kit と同一（依存・R₆ 閉形式・e6・sha256 962987ea…）
- path: research/experiments/hhieighth-1430z-20261221/mech7.py
  role: verification-script
  note: K2784 kit と同一（依存・7 次機械的反転・sha256 5603bffc…）
- path: research/experiments/hhieighth-1430z-20261221/stiff.py
  role: verification-script
  note: K2783 kit と同一（依存・Sturm 機構・sha256 ee1cd74b…）
- path: research/experiments/hhieighth-1430z-20261221/stiff6.py
  role: verification-script
  note: K2784 kit と同一（依存・L₆ 認証・sha256 fe5e4532…）
- path: research/experiments/hhieighth-1430z-20261221/outputs/hhieighth-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・md5 bcb4722b06268f4bec5c41a7f0f540aa）
- path: research/experiments/hhieighth-1430z-20261221/outputs/hhieighth-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
- path: research/experiments/hhieighth-1430z-20261221/outputs/mech8-run1.txt
  role: verification-output
  note: mech8 出力（md5 599110cd19966069a0c9c4b1bfe6e785・run2 と byte 一致）
- path: research/experiments/hhieighth-1430z-20261221/outputs/mech8-run2.txt
  role: verification-output
  note: mech8 出力 run2（run1 と byte 一致・決定性）
- path: research/experiments/hhieighth-1430z-20261221/outputs/stiff7-run1.txt
  role: verification-output
  note: stiff7 出力（ALL MODES: ALL OK・md5 7a03bea6eba9f477b3e41110787431b5・run2 と byte 一致）
- path: research/experiments/hhieighth-1430z-20261221/outputs/stiff7-run2.txt
  role: verification-output
  note: stiff7 出力 run2（run1 と byte 一致・決定性）
---

## 概要

K2784 次課題1（八次展開・R₇ 閉形式・L₇ 認証による sup 台帳の R₇ まで
の拡張）をクローズした。T_hi・T_lo の八次漸近展開係数 Q_hi(c)・
Q_lo(c) を機械導出し、(a) 交差方程式の j⁻⁸ 係数比較による e7_hi・
e7_lo の閉形式、(b) m_hi·j の j⁻⁷ 係数 R₇(D, parity) の閉形式、
(c) 認証付き L₇ = sup|R₇|、を 60 桁検証 + 独立機械的反転 +
Sturm 認証付きで確定した。sup 台帳 R₁..R₇ が閉じ、剛性不等式の
全称命題化に残る未定は O(j⁻⁸) 剰余の明示定数 K₈ のみとなった。

## 主結果

    T_hi(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M/j⁵+N/j⁶+P/j⁷+Q_hi(c)/j⁸+O(j⁻⁹)
    T_lo(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M/j⁵+N/j⁶+P/j⁷+Q_lo(c)/j⁸+O(j⁻⁹)
    交差 j⁻⁸ 式: G′k₇+H′h+H″(df+e²/2−Γg)+K′g+K″(de−Γf)+K‴(Γ²e−Γd²)/2
                +L′f+L″(d²−2Γe)/2+L‴Γ²d/2+L⁗Γ⁴/24+M′e−M″Γd−M‴Γ³/6
                +N′d+N″Γ²/2−P′Γ+Q = 0
    e7_hi = -8.01141801946729184799257989504676168185619573239641453191023
    e7_lo = -17.3258085787445917024710473426541159195191519249943892891339
    m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+R₅/j⁵+R₆/j⁶+R₇/j⁷+O(j⁻⁸)
    R₇(D,parity) = −W₇(parity,D)−S₈
    W₇_even = 2τw₆+w₁w₅+w₂w₄+w₃²/2−(4/3)τ³w₄−2τ²w₁w₃−τ²w₂²
              −τw₁²w₂−w₁⁴/24+(4/15)τ⁵w₂+(1/3)τ⁴w₁²−(2/315)τ⁸
    W₇_odd = τw₆/2+w₁w₅/4+w₂w₄/4+w₃²/8−(1/12)τ³w₄−(1/8)τ²w₁w₃
            −(1/16)τ²w₂²−(1/16)τw₁²w₂−w₁⁴/384+(1/240)τ⁵w₂
            +(1/192)τ⁴w₁²−τ⁸/40320
    w₆ = 2τ(−x₅+2x₀x₄+2x₁x₃+x₂²−3x₀²x₃−6x₀x₁x₂−x₁³+4x₀³x₂
              +6x₀²x₁²−5x₀⁴x₁+x₀⁶)
         （x₀=(chi0+D−1)/α*・x₁=−γ/α*・x₂=D2/α*・x₃=d3_lo/α*・
           x₄=e4_lo/α*・x₅=e5_lo/α*）

- Q_hi(chi0) = −0.601601774472323601081419304950779643021445734351682926801624751・
  Q_lo(c₀) = −3.940303505527910799674339481351148493138137448550300541961105067・
  M_hi‴(chi0) = −0.133244484411536562448868232944504947377536991686245832661760583・
  N_hi″(chi0) = −0.098896962231240881118068963323742087428216208289745291280200569・
  P_hi′(chi0) = 0.5336101057396671219060084316786855266327192551887238256445985580・
  M_lo3(c₀) = −0.319228241407264876764470738244536972960099840067599120291735055・
  N_lo2(c₀) = 0.4044215007683564516611600786817903651228824091783608322150971405・
  P_lo′(c₀) = 1.1846649410268674132235783570630967461285028323360072632007260699・
  L_lo4(c₀) = 0.0249989354943563439692598279278154241666108879916414982074734644。
- **R₇ は定義域全体・両パリティで負**（R₆ の全正と符号反転）:
  R₇(1.697) = −10.7555 偶/−5.3944 奇・R₇(2.000) = −13.5859/−6.9855・
  R₇(2.697) = −23.7874/−13.2354・R₇(2.550) = −21.0935/−11.5247。
  K2784 の dR6·j 窓 [−21.21, −5.39] の下端（−5.39 = D_min 奇）と
  整合し、30 イベント全件で R7_obs と一致（j ≥ 5013 で
  |dR7| ≤ 4.3e-3）。
- τ⁸ 純定数項が W に初登場（偶 −2τ⁸/315・奇 −τ⁸/40320・
  cos(w)−1 の w⁸ 展開の x⁸ 係数そのもの）・x₅ = e5_lo が
  cos 側に初進入（w₆ の構造変化）。
- **認証付き L₇**:
  L₇ = 23.787421767856710689265160770003（D_max・偶）・
  奇 13.235359128637881274603718401003。argmax は両パリティとも
  D* = D_max = 2.697373051497 — L₁..L₆ と同じ達成点。認証 bracket
  幅 0（端点達成）・grid 20001 点交差検証。L₆/L₇ 比 2.046
  （L₅/L₆ 比 2.03 と整合・倍々構造の継続）。L₆ は stiff6
  多項式から同一手続きで再認証（K2784 出版値と完全一致・回帰）。
- **組立 7 項評価**:
  m_hi·j ≥ C_step·D−L₁/j−…−L₆/j⁶−L₇/j⁷−K₈/j⁸
  （全 frac・両パリティ・j ≥ j₀・L₁..L₅ = K2783 認証値・
  L₆ = K2784 認証値（再認証））。sup 台帳 R₁..R₇ が閉じ、
  未定は K₈ のみ。
- margin: j ≥ 5013 で C_step·D_min−Σ_{k≤7} L_k/j^k = +0.050934308
  → K₈ ≤ 2.031e28・j ≥ 1e6 で +0.125899856 → 1.259e47。
  j ≥ 375 では −0.885721043（7 項でも不十分・L₁/j 支配・不変）。
- e8 推定: (e7est−e7)·j → +13.308（hi）/+32.450（lo）・
  j=1e5..1e7 安定（COMPUTED・j=1e8 は Newton 点の精度限界で開示）。
  R₈ 推定は 30 イベントで [+10.381, +43.412] に有界（全正）。
- mech8.py（独立機械的級数反転・交差方程式不使用）:
  a₇(hi) = E7_HI と 9.97e-68・a₇(lo) = E7_LO と 6.59e-62 一致・
  a₁..a₆ は K2784 出版値と 1e-60 台で一致（回帰）・
  R7_mech = R7_closed 全 7 点 diff 0.000000・R6 再チェックも
  K2784 と一致。a₈ は 8 次展開では不決定（9 次で決まる）—
  R₇ が j⁻⁷ 残差であることの構造的反映。

## エピステミック状態

- Q_hi・Q_lo 多項式・e7_hi・e7_lo・R₇ 閉形式: **PROVED級導出**
  （明示的剰余付き Taylor・機械展開（engine8.py・mode 0 回帰付き）+
  手証明可能な交差方程式 j⁻⁸ 係数比較・c コンパクト上一様・
  j ≥ j₀ 全称）+ 60 桁 COMPUTED 検証（30 イベント + Newton 4 点 +
  Richardson 10 点）+ 独立機械的反転（mech8.py）による二重導出。
  O(j⁻⁹) 剰余の明示定数は非明示。
- L₇: **COMPUTED-certified**（K2783/K2784 と同じ枠組み・厳密有理数
  Sturm 孤立化 + 端点厳密評価・認証 bracket 幅 0・真の超越定数との
  差は係数の 72 桁内部精度由来 ~1e-70）。
- R₈/e8 推定・margin・j₀ 観察: COMPUTED。
- R₇ < 0（定義域・両パリティ）: COMPUTED（Sturm 認証の副産物・
  全孤立区間で符号確認。全称形式化は次課題2）。
- 組立不等式の R_k ≥ −L_k（点別・k ≤ 7）: PROVED級。
  K₈ の明示値: 残件（全称命題化の次の本丸）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. **K₈ の明示定数化**（O(j⁻⁸) 剰余・K2763 次課題1 の次の本丸）:
   九次展開（engine9）で R₈ 閉形式 → L₈ = sup|R₈| 認証 → K₉ のみ
   残る階段を 1 段進める。経験的 R₈ は全イベントで正（m_hi·j の
   上側に効く）なので R₈ 閉形式の符号確認が先決。margin は
   j ≥ 5013 で +0.0509 → K₈ ≤ 2.031e28（経験的 |R₈| ≤ 43.41
   なので 26 桁以上の余裕）。
   **進捗 (K2786・hhininth・1500z): クローズ** — 九次展開
   （engine9・U_hi/U_lo）で e8_hi = +13.30814…・e8_lo = +32.45049…
   （Newton 観測 +13.308/+32.450 の閉形式化・mech9 独立反転と
   2.11e-67/8.53e-64 一致）・R₈ = −W₈−S₉ 閉形式（x₆ = e6_lo が
   cos 側に初進入・τ⁹ 純定数項は cos(w)−1 が偶数次のみのため
   現れない）・認証付き
   L₈ = sup|R₈| = 48.94567902361713270220（D_max・偶・bracket 幅 0・
   L₇/L₈ 比 2.058・L₇/L₆ 再認証で出版値と完全一致）まで完了
   （corrigendum: K2786 初版の engine9 sin d⁹ 符号バグ修正で
   e8/L₈ は微シフト・上記は修正後の値）。
   R₈ は定義域全体・両パリティで正（R₇ と符号反転）。組立 8 項
   評価で sup 台帳 R₁..R₈ が閉じ、残る未定は K₉ のみ
   （j ≥ 5013 で margin +0.0509 → K₉ ≤ 1.018e32・経験的
   |R₉| ≤ 89.32）。詳細は K2786・
   research/experiments/hhininth-1500z-20261221/ 参照。
2. **R₇ < 0 の全称形式化**（Sturm 実根非存在の明示出力）と
   R₆ > 0・R₇ < 0 の符号交互構造（R₈ 閉形式化後に符号則が判定可能）。
   **進捗 (K2786・hhininth・1500z): クローズ** — stiff8 mode C が
   R₆/R₇/R₈ の D 多項式の実根を [D_min, D_max]（両パリティ）で
   Sturm 孤立化（tol 1e-40）し 0 個を明示出力。端点符号と合わせて
   R₆ > 0・R₇ < 0・R₈ > 0 が定義域全体・両パリティで
   COMPUTED-certified（grid min|R_k| = 5.43/2.80・10.76/5.39・
   21.51/10.53 ≫ 係数誤差 1e-60）。符号交互則は R₅<0・R₆>0・
   R₇<0・R₈>0 まで確定。詳細は K2786・
   research/experiments/hhininth-1500z-20261221/ 参照。
3. **h_lo 側の剛性評価**（K2763 次課題2・cos 側のみ残り・引き継ぎ）。
4. e18 閉形式（K2777 次課題1・着手前に claims listing で stake 確認）。
