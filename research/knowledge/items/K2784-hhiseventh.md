---
id: K2784
title: "命題 七次展開 P_hi(c)・P_lo(c)・交差の j⁻⁷ 係数 e6_hi・e6_lo・m_hi·j の j⁻⁶ 係数 R₆(D, parity) 閉形式・認証付き L₆ = sup|R₆| [PROVED級導出+60桁検証+独立機械的反転+Sturm認証]: K2782 次課題2・K2783 次課題2を解決。engine7.py（engine6.py の七次版・ORD=8・幾何級数 B⁷ 項・sin −d⁷/5040・sinw −w⁷/5040・x⁰..x⁶ 係数は engine6 と辞書単位完全一致の回帰検証）で P_hi(b)（7 次多項式 70 項）・P_lo(b)（77 項）を機械導出し、交差方程式の j⁻⁷ 係数比較 **G′h+H′g+H″(de−Γf)+K′f+K″(d²−2Γe)/2+K‴Γ²d/2+L′e−L″Γd−L‴Γ³/6+M′d+M″Γ²/2−N′Γ+P* = 0**（G′ = −C_step）から **e6_hi = [C·e5_hi+H″(γ_hi·d3_hi−γ_hi·e4_hi)+Kc1·e4_hi+Kc2·(γ_hi²−2γ_hi·d3_hi)/2+Kc3·γ_hi³/2+Lc1·d3_hi−Lc2·γ_hi²−Lc3·γ_hi³/6+M_hi′(chi0)·γ_hi+M_hi″(chi0)·γ_hi²/2−N_hi′(chi0)·γ_hi+P_hi(chi0)]/C = +4.948274891920456549382067705188372461000347323130490785852543 [EXACT]**（K2782 Newton 観測 +4.948 の閉形式化・x_hi = α*j+chi0−γ_hi/j+…+e6_hi/j⁶+O(j⁻⁷)）・**e6_lo = [Hlo1·e5_lo+Hlo2·(D2·d3_lo−γ·e4_lo)+Klo1·e4_lo+Klo2·(D2²−2γ·d3_lo)/2+Klo3·γ²·D2/2+Llo1·d3_lo−Llo2·γ·D2−Llo3·γ³/6+Mlo1·D2+Mlo2·γ²/2−Nlo1·γ+P_lo(c₀)]/C = +9.472127500279982554967859060418285814060094692605124242576788 [EXACT]**（観測 +9.472 の閉形式化）を確定。**R₆(D,parity) = −W(parity,D)−S₇**（W_even = 2τw₅+w₁w₄+w₂w₃−(4/3)τ³w₃−2τ²w₁w₂−(1/3)τw₁³+(4/15)τ⁵w₁・W_odd = τw₅/2+w₁w₄/4+w₂w₃/4−(1/12)τ³w₃−(1/8)τ²w₁w₂−(1/48)τw₁³+(1/240)τ⁵w₁・w₅ = 2τ(−x₄+2x₀x₃+2x₁x₂−3x₀²x₂−3x₀x₁²+4x₀³x₁−x₀⁵)・x₃ = e4_lo 由来の x₀ 多項式が新規・τ⁸ 項は R₇ 側に帰属し R₆ には入らない）で m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+R₅/j⁵+R₆/j⁶+O(j⁻⁷) が確定。R₆ は全サンプル点で正: R₆(1.697) = +5.4270 偶/+2.8040 奇（K2782 dR5·j 観測と一致）・R₆(2.697) = +11.6272/+6.8615。30 イベント（census 18+random-j 12）全件で R6_obs と一致・dR6·j ∈ [−21.21, −5.39] で有界 → R₇ 有限・経験的上限 |R₇| ≤ 21.21。**認証付き L₆ = sup|R₆(D,parity)| = 11.627219690853996541797903947964**（D_max・偶・Sturm 孤立化・認証 bracket 幅 0・K2783 の倍々外挿 ≈11-12 が確定・L₅/L₆ 比 2.03）・奇 6.861467566588553992174232706517。**組立 6 項評価** m_hi·j ≥ C_step·D−Σ_{k≤6} L_k/j^k−K₇/j⁷（L₁..L₅ = K2783 認証値・L₆ = 本項目）で sup 台帳 R₁..R₆ が閉じ、残る未定は O(j⁻⁷) 剰余の明示定数 K₇ のみ。margin: j ≥ 5013 で +0.050934308 → K₇ ≤ 4.052e24・j ≥ 375 では 6 項のみではまだ負（−0.8857・L₁/j 支配・非自明化は j₀ ≈ 3000-5000）。mech7.py の独立機械的級数反転（交差方程式不使用）が a₆(hi) = E6_HI と 4.45e-68・a₆(lo) = E6_LO と 7.16e-62・R6_mech = R6_closed 全 7 点 diff 0 で二重導出（a₇ は 7 次展開では不決定 — R₆ が j⁻⁶ 残差である構造の反映）。検証: engine7 回帰（x⁰..x⁶ 完全一致）+ 60 桁 Decimal 7 mode + mech7 + stiff6 mode A-D ALL OK・決定性 md5（hhiseventh 30e135208473c85c71ad9991f2c59bdf・mech7 de44c6eb4b80677e8338187900d553ad・stiff6 c0245ce72811db8cff98a85959e1aed4）"
kind: proposition
status: computed
aliases:
- hhiseventh
- seventh-order-expansion
- r6-closed-form
- e6-hi-e6-lo-crossing
- certified-l6
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2782
  note: 次課題2（a₆/R₆・七次展開）を解決。e6_hi = +4.94827…・e6_lo = +9.47213…（Newton 観測 +4.948/+9.472 の閉形式化）・R₆ 閉形式（R₆(1.697) = +5.4270 偶/+2.8040 奇 = dR5·j 観測と一致）
- type: extends
  target: K2783
  note: 次課題2（R₆ の閉形式・sup|R₆| 外挿の確認）を解決。L₆ = 11.6272…（D_max・偶・認証 bracket 幅 0）で倍々外挿が確定・6 項評価まで組立（残る未定は K₇ のみ）
- type: related
  target: K2763
  note: 次課題1（剛性不等式の明示定数化）の後半前進: sup 台帳 R₁..R₆ が閉じ・j ≥ 5013 で K₇ ≤ 4.05e24。全称命題化には K₇ の明示導出が残る
artifacts:
- path: research/experiments/hhiseventh-1400z-20261221/README.md
  role: writeup
  note: 主結果・ファイル一覧・検証モード・エピステミック表・技術 lesson
- path: research/experiments/hhiseventh-1400z-20261221/PROOF.md
  role: proof
  note: §0 設定・§1 七次展開（機械導出・回帰）・§2 交差 j⁻⁷ 係数比較（e6_hi・e6_lo）・§3 R₆ 組立（W・w₅・S₇・τ⁸ 帰属）・§4 認証付き L₆（Sturm）・§5 組立 6 項評価と margin・§6 エピステミック状態・§7 次課題
- path: research/experiments/hhiseventh-1400z-20261221/engine7.py
  role: derivation-script
  note: 純 Python 記号級数エンジン七次版（ORD=8・x⁰..x⁶ 係数は engine6 と完全一致の回帰検証済み）
- path: research/experiments/hhiseventh-1400z-20261221/hhiseventh.py
  role: verification-script
  note: 60 桁 Decimal 検証スクリプト（mode0 回帰・mode1 定数・mode2 P Richardson・mode3 Newton 両側・mode4 18 census・mode5 random-j・mode6 構造・決定的）
- path: research/experiments/hhiseventh-1400z-20261221/mech7.py
  role: verification-script
  note: 独立機械的級数反転検証器（交差方程式不使用・a₁..a₆ 再導出・機械的 R₆・R₅ 再チェック）
- path: research/experiments/hhiseventh-1400z-20261221/stiff6.py
  role: verification-script
  note: R₆ D-多項式組立 + 厳密有理数 Sturm 孤立化による認証付き sup L₆ + 組立 6 項評価 + margin 解析（mode A-D・決定的）
- path: research/experiments/hhiseventh-1400z-20261221/engine6.py
  role: derivation-script
  note: K2782 kit と同一（依存・sha256 3b0ee808…）
- path: research/experiments/hhiseventh-1400z-20261221/hhisixth.py
  role: verification-script
  note: K2782 kit と同一（依存・R₅ 閉形式・census 機構・sha256 ca3f9d30…）
- path: research/experiments/hhiseventh-1400z-20261221/stiff.py
  role: verification-script
  note: K2783 kit と同一（依存・Sturm 機構・sha256 ee1cd74b…）
- path: research/experiments/hhiseventh-1400z-20261221/outputs/hhiseventh-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・md5 30e135208473c85c71ad9991f2c59bdf）
- path: research/experiments/hhiseventh-1400z-20261221/outputs/hhiseventh-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
- path: research/experiments/hhiseventh-1400z-20261221/outputs/mech7-run1.txt
  role: verification-output
  note: mech7 出力（md5 de44c6eb4b80677e8338187900d553ad・run2 と byte 一致）
- path: research/experiments/hhiseventh-1400z-20261221/outputs/stiff6-run1.txt
  role: verification-output
  note: stiff6 出力（ALL MODES: ALL OK・md5 c0245ce72811db8cff98a85959e1aed4・run2 と byte 一致）
---

## 概要

K2782 次課題2（七次展開・a₆/R₆）と K2783 次課題2（R₆ の閉形式と
sup|R₆| の認証付き確定）をクローズした。T_hi・T_lo の七次漸近展開
係数 P_hi(c)・P_lo(c) を機械導出し、(a) 交差方程式の j⁻⁷ 係数比較に
よる e6_hi・e6_lo の閉形式、(b) m_hi·j の j⁻⁶ 係数 R₆(D, parity)
の閉形式、(c) 認証付き L₆ = sup|R₆|、を 60 桁検証 + 独立機械的
反転 + Sturm 認証付きで確定した。sup 台帳 R₁..R₆ が閉じ、剛性不等式
の全称命題化に残る未定は O(j⁻⁷) 剰余の明示定数 K₇ のみとなった。

## 主結果

    T_hi(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M/j⁵+N/j⁶+P_hi(c)/j⁷+O(j⁻⁸)
    T_lo(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M/j⁵+N/j⁶+P_lo(c)/j⁷+O(j⁻⁸)
    交差 j⁻⁷ 式: G′h+H′g+H″(de−Γf)+K′f+K″(d²−2Γe)/2+K‴Γ²d/2
                +L′e−L″Γd−L‴Γ³/6+M′d+M″Γ²/2−N′Γ+P* = 0
    e6_hi = +4.948274891920456549382067705188372461000347323130490785852543
    e6_lo = +9.472127500279982554967859060418285814060094692605124242576788
    m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+R₅/j⁵+R₆/j⁶+O(j⁻⁷)
    R₆(D,parity) = −W(parity,D)−S₇
    W_even = 2τw₅+w₁w₄+w₂w₃−(4/3)τ³w₃−2τ²w₁w₂−(1/3)τw₁³+(4/15)τ⁵w₁
    W_odd = τw₅/2+w₁w₄/4+w₂w₃/4−(1/12)τ³w₃−(1/8)τ²w₁w₂
            −(1/48)τw₁³+(1/240)τ⁵w₁
    w₅ = 2τ(−x₄+2x₀x₃+2x₁x₂−3x₀²x₂−3x₀x₁²+4x₀³x₁−x₀⁵)
         （x₀=(chi0+D−1)/α*・x₁=−γ/α*・x₂=D2/α*
           ・x₃=d3_lo/α*・x₄=e4_lo/α*）

- P_hi(chi0) = 0.5253225122635479592382179634188513231214837033883062268283779477・
  P_lo(c₀) = 2.3971800567928914733610125475005711935121840256285252704631011151・
  M_hi″(chi0) = −0.033454263633944600881247909757497024062013683129295999592937414・
  N_hi′(chi0) = −0.335369342277039816471455614431790445446854014983294120339174092・
  L_lo3(c₀) = 0.1162160529369840146808747818758222234037435662277014645622810380・
  M_lo2(c₀) = −0.338264694288013684648375029870003247167453611151567206640290674・
  N_lo′(c₀) = −0.399567145867340657496624768202177438724794326886878761327614851。
- R₆ は全サンプル点で正（R₅ と逆符号）:
  R₆(1.697) = +5.4270 偶/+2.8040 奇・R₆(2.000) = +6.8079/+3.6523・
  R₆(2.697) = +11.6272/+6.8615・R₆(2.550) = +10.3752/+5.9998。
  K2782 の dR5·j 観測（+5.43 偶/+2.80 奇 at D=1.697）と K2783 の
  30 イベント窓 [2.804, 10.430] が完全に説明された。
- τ⁸ 項は R₇ 側に帰属し R₆ には入らない（K2782 の Z で (4/45)τ⁶ が
  R₅ に入った対応関係の 1 次上げ）。
- 30 イベント全件で R6_obs と R6_closed が一致（j ≥ 5013 で
  |dR6| ≤ 2.1e-3）・dR6·j ∈ [−21.21, −5.39] で有界 → R₇ 有限・
  経験的上限 |R₇| ≤ 21.21（全イベントで負）。
- **認証付き L₆**:
  L₆ = 11.627219690853996541797903947964（D_max・偶）・
  奇 6.861467566588553992174232706517。argmax は両パリティとも
  D* = D_max = 2.697373051497 — L₁..L₅ と同じ達成点。認証 bracket
  幅 0（端点達成）・grid 20001 点交差検証。K2783 の倍々外挿
  （sup|R₆| ≈ 11-12）が確定（L₅/L₆ 比 2.03）。
- **組立 6 項評価**:
  m_hi·j ≥ C_step·D−L₁/j−…−L₅/j⁵−L₆/j⁶−K₇/j⁷
  （全 frac・両パリティ・j ≥ j₀・L₁..L₅ = K2783 認証値）。
  sup 台帳 R₁..R₆ が閉じ、未定は K₇ のみ。
- margin: j ≥ 5013 で C_step·D_min−Σ_{k≤6} L_k/j^k = +0.050934308
  → K₇ ≤ 4.052e24・j ≥ 1e6 で +0.125899856 → 1.259e41。
  j ≥ 375 では −0.885721043（6 項のみでは不十分・L₁/j 支配）。
  6 項評価の非自明化は j₀ ≈ 3000-5000（L₁/j < C_step·D_min =
  0.1263 となる j）。
- mech7.py（独立機械的級数反転・交差方程式不使用）:
  a₆(hi) = E6_HI と 4.45e-68・a₆(lo) = E6_LO と 7.16e-62 一致・
  a₁..a₅ は K2782 出版値と 1e-60 台で一致（回帰）・
  R6_mech = R6_closed 全 7 点 diff 0.000000。
  a₇ は 7 次展開では不決定（8 次で決まる）— R₆ が j⁻⁶ 残差で
  あることの構造的反映。

## エピステミック状態

- P_hi・P_lo 多項式・e6_hi・e6_lo・R₆ 閉形式: **PROVED級導出**
  （明示的剰余付き Taylor・機械展開（engine7.py・mode 0 回帰付き）+
  手証明可能な交差方程式 j⁻⁷ 係数比較・c コンパクト上一様・
  j ≥ j₀ 全称）+ 60 桁 COMPUTED 検証（30 イベント + Newton 4 点 +
  Richardson 10 点）+ 独立機械的反転（mech7.py）による二重導出。
  O(j⁻⁸) 剰余の明示定数は非明示。
- L₆: **COMPUTED-certified**（K2783 と同じ枠組み・厳密有理数 Sturm
  孤立化 + 端点厳密評価・認証 bracket 幅 0・真の超越定数との差は
  係数の 72 桁内部精度由来 ~1e-70）。
- R₇ 推定・margin・j₀ 観察: COMPUTED。
- 組立不等式の R_k ≥ −L_k（点別・k ≤ 6）: PROVED級。
  K₇ の明示値: 残件（全称命題化の本丸）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. **K₇ の明示定数化**（O(j⁻⁷) 剰余・K2763 次課題1 の本丸）:
   八次展開（engine8）で R₇ 閉形式 → L₇ = sup|R₇| 認証 → K₈ のみ
   残る階段を 1 段進める。経験的 R₇ は全イベントで負（m_hi·j の
   下側に効く）なので L₇ は評価に使える向き。margin は j ≥ 5013
   で +0.0509 → K₇ ≤ 4.05e24（経験的 |R₇| ≤ 21.21 なので 22 桁
   以上の余裕）。
   **進捗 (K2785・hhieighth・1430z): クローズ** — 八次展開
   （engine8・Q_hi 88 項/Q_lo 96 項）で e7_hi = −8.01142…・
   e7_lo = −17.32581…（Newton 観測 −8.011/−17.325 の閉形式化）・
   R₇ = −W₇−S₈ 閉形式（τ⁸ 項が W に初登場・x₅ = e5_lo が
   cos 側に初進入・R₇ は定義域全体で負 = R₆ と逆符号）・
   認証付き L₇ = sup|R₇| = 23.78742176785671068927（D_max・偶・
   bracket 幅 0・L₆ 再認証で K2784 出版値と完全一致）まで完了。
   組立 7 項評価で sup 台帳 R₁..R₇ が閉じ、残る未定は K₈ のみ
   （j ≥ 5013 で margin +0.0509 → K₈ ≤ 2.031e28・経験的
   |R₈| ≤ 43.41）。詳細は K2785・
   research/experiments/hhieighth-1430z-20261221/ 参照。
2. **h_lo 側の剛性評価**（K2763 次課題2・cos 側のみ残り）。
3. **j₀ の明示化**: L₁/j = C_step·D_min の厳密有理数解。
   5 項/6 項評価の適用下限を確定する軽作業。
4. e18 閉形式（K2777 次課題1・着手前に claims listing で stake 確認）。
