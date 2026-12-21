---
id: K2786
title: "命題 九次展開 U_hi(c)・U_lo(c)・交差の j⁻⁹ 係数 e8_hi・e8_lo・m_hi·j の j⁻⁸ 係数 R₈(D, parity) 閉形式・認証付き L₈ = sup|R₈|・符号交互 R₆>0・R₇<0・R₈>0 の Sturm 認証 [PROVED級導出+60桁検証+独立機械的反転+Sturm認証]: K2785 次課題1・次課題2を解決。engine9.py（engine8.py の九次版・ORD=10・幾何級数 B⁹ 項・sin +d⁹/362880・cos +d⁸/40320・x⁰..x⁸ 係数は engine8 と辞書単位完全一致の回帰検証）で U_hi(b)・U_lo(b) を機械導出し、交差方程式の j⁻⁹ 係数比較 **G′k₈+H′k+H″(dg+ef−Γh)+K′h+K″(df+e²/2−Γg)+K‴(Γ²f/2−Γde+d³/6)+L′g+L″(de−Γf)+L‴(Γ²e−Γd²)/2−L⁗Γ³d/6+M′f+M″(d²−2Γe)/2+M‴Γ²d/2+M⁗Γ⁴/24+N′e−N″Γd−N‴Γ³/6+P′d+P″Γ²/2−Q′Γ+U = 0**（G′ = −C_step）から **e8_hi = +13.308136346119760962440545381481713408523630093727853479752 [EXACT]**（K2785 Newton 観測 +13.308 の閉形式化・x_hi = α*j+chi0−γ_hi/j+…+e8_hi/j⁸+O(j⁻⁹)）・**e8_lo = +32.45049447913338615975516765177756497278272239626535848993467 [EXACT]**（観測 +32.450 の閉形式化）を確定。**R₈(D,parity) = −W₈(parity,D)−S₉**（W₈_even = 2τw₇+w₁w₆+w₂w₅+w₃w₄−(4/3)τ³w₅−2τ²w₁w₄−2τ²w₂w₃−τw₁²w₃−τw₁w₂²−w₁³w₂/6+(4/15)τ⁵w₃+(2/3)τ⁴w₁w₂+(2/9)τ³w₁³−8τ⁷w₁/315・W₈_odd = (2τw₇+w₁w₆+w₂w₅+w₃w₄)/4−[(4/3)τ³w₅+2τ²w₁w₄+2τ²w₂w₃+τw₁²w₃+τw₁w₂²+w₁³w₂/6]/16+[(4/15)τ⁵w₃+(2/3)τ⁴w₁w₂+(2/9)τ³w₁³]/64−τ⁷w₁/10080・w₇ = 2τ(−x₆+2x₀x₅+2x₁x₄+2x₂x₃−3x₀²x₄−6x₀x₁x₃−3x₀x₂²−3x₁²x₂+4x₀³x₃+12x₀²x₁x₂+4x₀x₁³−5x₀⁴x₂−10x₀³x₁²+6x₀⁵x₁−x₀⁷)・x₆ = e6_lo が cos 側に初進入・τ⁹ 純定数項は cos(w)−1 が w の偶数次のみで w⁹ 項を持たないため現れない（w₁ 線形項 −8τ⁷w₁/315（偶）/−τ⁷w₁/10080（奇）は cos の +w⁸/40320 の x⁹ 係数 8(2τ)⁷w₁ 由来）で m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+R₅/j⁵+R₆/j⁶+R₇/j⁷+R₈/j⁸+O(j⁻⁹) が確定。R₈ は定義域全体・両パリティで正（R₇ の全負と符号反転）: R₈(1.697) = +21.5143 偶/+10.5293 奇・R₈(2.697) = +48.9457/+25.7215（K2785 の 30 イベント dR7·j 窓 [+10.38, +43.41] 全正と整合）。**認証付き L₈ = sup|R₈(D,parity)| = 48.945679023617132702196869491206**（D_max・偶・Sturm 孤立化・認証 bracket 幅 0・L₇/L₈ 比 2.058 で倍々構造が継続・L₇/L₆ は stiff7/stiff6 多項式から再認証で K2785/K2784 出版値と完全一致）・奇 25.721482721697040263302791113743。**符号交互の Sturm 認証（K2785 次課題2）**: R₆/R₇/R₈ の D 多項式の実根を [D_min, D_max]（両パリティ）で Sturm 孤立化（tol 1e-40）し 0 個を明示出力 → R₆ > 0・R₇ < 0・R₈ > 0 が定義域全体・両パリティで COMPUTED-certified（grid min|R_k| = 5.43/2.80・10.76/5.39・21.51/10.53 ≫ 係数誤差 1e-60・符号交互則 R₅<0・R₆>0・R₇<0・R₈>0 まで確定）。**組立 8 項評価** m_hi·j ≥ C_step·D−Σ_{k≤8} L_k/j^k−K₉/j⁹（L₁..L₅ = K2783 認証値・L₆/L₇ = 再認証・L₈ = 本項目）で sup 台帳 R₁..R₈ が閉じ、残る未定は O(j⁻⁹) 剰余の明示定数 K₉ のみ。margin: j ≥ 5013 で +0.050934308 → K₉ ≤ 1.018e32・j ≥ 375 では 8 項でもまだ負（−0.8857・L₁/j 支配・不変）。**9 次ノイズフロアの完全特性化（本項目固有の発見）**: census prec-72 丸め ~1e-72·j⁹（j=1e8 で ~2.9）と census π 誤差 6.435e-68 の j⁰ ブラケット定数コンボ C_STEP·(C0−χ0+1−frac) 混入（frac=0.7229 で +8.48e-69・j⁸ 増幅で dR8 に −8.5e-5・mode 3 α 項は j⁹ 増幅で +143897 パターン）の 2 経路を特定し、**HP パイプライン**（localcontext prec 140・π を 1e-135 で再計算・真 π の α/χ0/C0/C_STEP を j⁰/j⁹ 位に使用・Newton/ブラケット/R_k 評価すべてをコンテキスト内で実行）で両方を除去: 全 12 random-j イベントで |dR8| ≤ 7.2e-4（R9(frac)/j 支配）・j=1e8 で |e8est−e8| ≤ 2.3e-9・frac 一致トリオ（j=2.4e7/4.9e7/1e8・frac≈0.722）で R9 観測 −25.95/−26.01/−25.98・spread 0.055（j 比 4.17）→ R8_closed の正確性と R9(frac) の j 非依存性を確認。**e9 ウィンドウ（COMPUTED）**: (e8est−e8)·j = e9+c·j の 6 点フィットで e9_hi = −22.556・e9_lo = −61.938・R9(frac) 観測は全負（even −89..−48・odd −50..−26・30 イベント）。**c ドリフトは CLOSED（corrigendum）**: 初版が OPEN として開示した線形 j ドリフト c_hi = +5.079e-9・c_lo = +5.071e-9 は engine9 の sin d⁹ 符号バグによる e8 定数誤差 δ の偽装だった（(e8est−e8)·j ウィンドウでは c = −δ と等価・δ ≈ −5.07e-9 ≈ e8 汚染量）。修正後 6 点フィットは c_hi = −1.384e-12・c_lo = −1.595e-11（フィットノイズのゼロ）・mode 2 残差は 3.7e-10 → 7.9e-12 に 47 倍改善。非ラッダー j⁻⁸ 構造・交差方程式ギャップの疑いは撤回。mech9.py の独立機械的級数反転（交差方程式不使用）が a₈(hi) = E8_HI と 2.11e-67・a₈(lo) = E8_LO と 8.53e-64・R8_mech = R8_closed 全 7 点 diff 0 で二重導出（a₁..a₇ は K2782-K2785 出版値と 1e-60 台で一致・R7 回帰再現・ただし engine9 の x⁹ poly を入力に使うため sin 展開自体の誤りは検出できず交差方程式代数の検証として有効・sin 展開の検証は mode 2 + sign guard が担う）。検証: engine9 回帰（x⁰..x⁸ 完全一致）+ 60 桁 Decimal 7 mode + mech9 + stiff8 mode A-D ALL OK・決定性 md5（hhininth 1e33bc747efac7532af22d2d13998f6c・mech9 59d10c4042b5c41f2698d5edf4966c87・stiff8 4fa270a3ff228581075cdab87947ecd1・engine9 は修正版）"
kind: proposition
status: computed
corrigendum: "2026-12-21 同日: engine9.py sin 展開 d⁹ 項の符号バグ（−1/362880 → 正しく +1/362880・x⁹ 係数のみ汚染・x⁰..x⁸ と K2778-K2785 は無事）を修正。e8_hi/e8_lo が −4.9e-9/−5.1e-9 シフト・L₈ が +1.26e-10 シフト。初版の c ドリフト OPEN は本バグによる e8 定数誤差の偽装と判明し CLOSED（修正後 c_hi = −1.384e-12・c_lo = −1.595e-11 でゼロ・mode 2 残差は 3.7e-10 → 7.9e-12 に 47 倍改善）。mode 1 に sin d⁹ sign guard を恒久追加。本 item は修正後の値で in-place 更新"
aliases:
- hhininth
- ninth-order-expansion
- r8-closed-form
- e8-hi-e8-lo-crossing
- certified-l8
- sign-alternation-certified
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2785
  note: 次課題1（K₈ への道・九次展開）と次課題2（符号交互の全称形式化）を解決。e8_hi = +13.30814…・e8_lo = +32.45049…（Newton 観測の閉形式化）・R₈ 閉形式（R₈ は定義域全体で正 = R₇ と符号反転）・L₈ = 48.9457…・R₆>0・R₇<0・R₈>0 の Sturm 認証
- type: related
  target: K2763
  note: 次課題1（剛性不等式の明示定数化）の sup 台帳 R₈ まで拡張。L₈ = 48.9457…（D_max・偶・認証 bracket 幅 0）・8 項評価まで組立（残る未定は K₉ のみ）
- type: related
  target: K2783
  note: Sturm 認証枠組み（stiff.py）の九次適用 + 実根カウントへの拡張（符号交互の認証）。L₇/L₆ 再認証で K2785/K2784 出版値と完全一致（回帰）
artifacts:
- path: research/experiments/hhininth-1500z-20261221/README.md
  role: writeup
  note: 主結果・ファイル一覧・検証モード・エピステミック表・技術 lesson
- path: research/experiments/hhininth-1500z-20261221/PROOF.md
  role: proof
  note: §0 設定・§1 九次展開（機械導出・回帰）・§2 交差 j⁻⁹ 係数比較（e8_hi・e8_lo）・§3 R₈ 組立（W₈・w₇・S₉・τ⁹ 相殺）・§4 ノイズフロア特性化と HP パイプライン・§5 e9 ウィンドウと c ドリフト（CLOSED・corrigendum）・§6 mech9・§7 L₈ と符号交互の Sturm 認証・§8 組立 8 項評価と margin・§9 エピステミック状態・§10 次課題
- path: research/experiments/hhininth-1500z-20261221/engine9.py
  role: derivation-script
  note: 純 Python 記号級数エンジン九次版（ORD=10・x⁰..x⁸ 係数は engine8 と完全一致の回帰検証済み）
- path: research/experiments/hhininth-1500z-20261221/hhininth.py
  role: verification-script
  note: 60 桁 Decimal 検証スクリプト（mode1 回帰・mode2 U Richardson・mode3 Newton+e9 ウィンドウ+c ドリフト・mode4 18 census・mode5 HP 12 イベント・mode5b frac 一致トリオ・mode6 構造・決定的）
- path: research/experiments/hhininth-1500z-20261221/mech9.py
  role: verification-script
  note: 独立機械的級数反転検証器（交差方程式不使用・a₁..a₈ 再導出・機械的 R₈・R₇ 再チェック）
- path: research/experiments/hhininth-1500z-20261221/stiff8.py
  role: verification-script
  note: R₈ D-多項式組立 + 厳密有理数 Sturm 孤立化による認証付き sup L₈ + L₇/L₆ 再認証 + R₆/R₇/R₈ 実根カウント（符号交互認証） + 組立 8 項評価 + margin 解析（mode A-D・決定的）
- path: research/experiments/hhininth-1500z-20261221/engine6.py
  role: derivation-script
  note: K2782 kit と同一（依存・sha256 3b0ee808…）
- path: research/experiments/hhininth-1500z-20261221/engine7.py
  role: derivation-script
  note: K2784 kit と同一（依存・sha256 63db8acc…）
- path: research/experiments/hhininth-1500z-20261221/engine8.py
  role: derivation-script
  note: K2785 kit と同一（依存・sha256 db617542…）
- path: research/experiments/hhininth-1500z-20261221/hhisixth.py
  role: verification-script
  note: K2782 kit と同一（依存・R₅ 閉形式・census 機構・sha256 ca3f9d30…）
- path: research/experiments/hhininth-1500z-20261221/hhiseventh.py
  role: verification-script
  note: K2784 kit と同一（依存・R₆ 閉形式・e6・sha256 962987ea…）
- path: research/experiments/hhininth-1500z-20261221/hhieighth.py
  role: verification-script
  note: K2785 kit と同一（依存・R₇ 閉形式・e7・sha256 cc7797e9…）
- path: research/experiments/hhininth-1500z-20261221/mech7.py
  role: verification-script
  note: K2784 kit と同一（依存・7 次機械的反転・sha256 5603bffc…）
- path: research/experiments/hhininth-1500z-20261221/mech8.py
  role: verification-script
  note: K2785 kit と同一（依存・8 次機械的反転・sha256 0c7b1693…）
- path: research/experiments/hhininth-1500z-20261221/stiff.py
  role: verification-script
  note: K2783 kit と同一（依存・Sturm 機構・sha256 ee1cd74b…）
- path: research/experiments/hhininth-1500z-20261221/stiff6.py
  role: verification-script
  note: K2784 kit と同一（依存・L₆ 認証・sha256 fe5e4532…）
- path: research/experiments/hhininth-1500z-20261221/stiff7.py
  role: verification-script
  note: K2785 kit と同一（依存・L₇ 認証・sha256 172719a3…）
- path: research/experiments/hhininth-1500z-20261221/outputs/hhininth-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・修正版・run2 と byte 一致）
- path: research/experiments/hhininth-1500z-20261221/outputs/hhininth-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
- path: research/experiments/hhininth-1500z-20261221/outputs/mech9-run1.txt
  role: verification-output
  note: mech9 出力（md5 59d10c4042b5c41f2698d5edf4966c87・run2 と byte 一致）
- path: research/experiments/hhininth-1500z-20261221/outputs/mech9-run2.txt
  role: verification-output
  note: mech9 出力 run2（run1 と byte 一致・決定性）
- path: research/experiments/hhininth-1500z-20261221/outputs/stiff8-run1.txt
  role: verification-output
  note: stiff8 出力（ALL MODES: ALL OK・md5 4fa270a3ff228581075cdab87947ecd1・run2 と byte 一致）
- path: research/experiments/hhininth-1500z-20261221/outputs/stiff8-run2.txt
  role: verification-output
  note: stiff8 出力 run2（run1 と byte 一致・決定性）
---

## 概要

K2785 次課題1（九次展開・R₈ 閉形式・L₈ 認証による sup 台帳の R₈ まで
の拡張）と次課題2（符号交互の全称形式化）をクローズした。T_hi・T_lo
の九次漸近展開係数 U_hi(c)・U_lo(c) を機械導出し、(a) 交差方程式の
j⁻⁹ 係数比較による e8_hi・e8_lo の閉形式、(b) m_hi·j の j⁻⁸ 係数
R₈(D, parity) の閉形式、(c) 認証付き L₈ = sup|R₈|、(d) R₆>0・R₇<0・
R₈>0 の Sturm による符号交互認証、を 60 桁検証 + 独立機械的反転 +
Sturm 認証付きで確定した。sup 台帳 R₁..R₈ が閉じ、剛性不等式の
全称命題化に残る未定は O(j⁻⁹) 剰余の明示定数 K₉ のみとなった。

## CORRIGENDUM（2026-12-21 同日・in-place）

初版出版後、engine9.py の sin 展開に符号バグを発見した:
`sin_cos_of_small` と両 `sinw` builder の d⁹ 項が −1/362880
（正しくは **+1/362880**・d⁷ 行コピー時の符号反転忘れ）。
汚染は x⁹ 係数のみで、x⁰..x⁸ は engine8 と完全一致のまま
（K2778-K2785 は無事）。影響と解決:

- e8_hi: 13.308136341038884… → **13.308136346119760…**（−4.92e-9）
- e8_lo: 32.450494474046163… → **32.450494479133386…**（−5.09e-9）
- U_hi(χ0): 0.672135887706771… → **0.672135888084767…**
- U_lo(c₀): 6.331172235001136… → **6.331172235379604…**
- L₈: 48.945679023491227… → **48.945679023617132…**（+1.26e-10）・
  奇 25.721482721571135… → **25.721482721697040…**
- 符号交互 R₆>0・R₇<0・R₈>0・R9 範囲・margin・e9_hi/e9_lo は不変
  （min|R_k| は 4 桁表示で同一・K₉ マージンは j ≥ 5013 で同一）
- **初版の「c ドリフト OPEN」は本バグによる e8 定数誤差 δ の偽装**
  （(e8est−e8)·j ウィンドウでは c = −δ と等価）。修正後
  c_hi = −1.384e-12・c_lo = −1.595e-11 でゼロ → CLOSED。
  非ラッダー j⁻⁸ 構造・交差方程式ギャップの疑いは撤回。
- 検出経路: mode 2 の poly-vs-numerical 残差 3.7e-10 がバグの署名
  （初版では j⁻¹⁰ 打ち切り誤差と誤読）→ 修正後 7.9e-12 に 47 倍改善
  → 純線形 delta の x⁹ 係数直接テスト（+t⁹/362880）で確定。
- 恒久対策: mode 1 に sin d⁹ sign guard を追加。mech9 は engine9 の
  x⁹ poly を入力に使うため本バグを検出できなかった（独立性の範囲:
  交差方程式代数に対しては有効・sin 展開は mode 2 が担う）。

## 主結果

    T_hi(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M/j⁵+N/j⁶+P/j⁷+Q_hi(c)/j⁸+U_hi(c)/j⁹+O(j⁻¹⁰)
    T_lo(j, α*j+c) = 1+G/j+H/j²+K/j³+L/j⁴+M/j⁵+N/j⁶+P/j⁷+Q_lo(c)/j⁸+U_lo(c)/j⁹+O(j⁻¹⁰)
    交差 j⁻⁹ 式: G′k₈+H′k+H″(dg+ef−Γh)+K′h+K″(df+e²/2−Γg)
              +K‴(Γ²f/2−Γde+d³/6)+L′g+L″(de−Γf)+L‴(Γ²e−Γd²)/2
              −L⁗Γ³d/6+M′f+M″(d²−2Γe)/2+M‴Γ²d/2+M⁗Γ⁴/24
              +N′e−N″Γd−N‴Γ³/6+P′d+P″Γ²/2−Q′Γ+U = 0
    e8_hi = +13.308136346119760962440545381481713408523630093727853479752
    e8_lo = +32.45049447913338615975516765177756497278272239626535848993467
    m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+R₅/j⁵+R₆/j⁶+R₇/j⁷+R₈/j⁸+O(j⁻⁹)
    R₈(D,parity) = −W₈(parity,D)−S₉
    W₈_even = 2τw₇+w₁w₆+w₂w₅+w₃w₄−(4/3)τ³w₅−2τ²w₁w₄−2τ²w₂w₃
              −τw₁²w₃−τw₁w₂²−w₁³w₂/6+(4/15)τ⁵w₃+(2/3)τ⁴w₁w₂
              +(2/9)τ³w₁³−8τ⁷w₁/315
    W₈_odd = (2τw₇+w₁w₆+w₂w₅+w₃w₄)/4
            −[(4/3)τ³w₅+2τ²w₁w₄+2τ²w₂w₃+τw₁²w₃+τw₁w₂²+w₁³w₂/6]/16
            +[(4/15)τ⁵w₃+(2/3)τ⁴w₁w₂+(2/9)τ³w₁³]/64−τ⁷w₁/10080
    w₇ = 2τ(−x₆+2x₀x₅+2x₁x₄+2x₂x₃−3x₀²x₄−6x₀x₁x₃−3x₀x₂²
              −3x₁²x₂+4x₀³x₃+12x₀²x₁x₂+4x₀x₁³−5x₀⁴x₂−10x₀³x₁²
              +6x₀⁵x₁−x₀⁷)
         （x₀=(chi0+D−1)/α*・x₁=−γ/α*・x₂=D2/α*・x₃=d3_lo/α*・
           x₄=e4_lo/α*・x₅=e5_lo/α*・x₆=e6_lo/α*）

- U_hi(χ0) = 0.6721358880847671755281386771467167923606658052683973562488169792・
  U_lo(c₀) = 6.3311722353796047613760274080733401095331919655523885395353471251・
  M_hi⁗(χ0) = −0.099995741977425375877039311711261696666443551966565992829893857・
  N_hi‴(χ0) = +0.1358620768462864614028160508154852788216150279888413302119004098・
  P_hi″(χ0) = +0.3405850743157347162440653124249464390677441209269224201805896780・
  Q_hi′(χ0) = −0.764435675564221345072312631516884238651668329242669793157871357・
  M_lo4(c₀) = −0.145460833149248862214303644946713385702754563151413022886342518・
  N_lo3(c₀) = +0.6821745161572676360236585880143474493929724302090030869782204899・
  P_lo2(c₀) = −0.231867346912375413887362226002673256130800754400942626601033324・
  Q_lo′(c₀) = −2.727233371675447254284742881493251821377832898548894602956467627。
- **R₈ は定義域全体・両パリティで正**（R₇ の全負と符号反転）:
  R₈(1.697) = +21.5143 偶/+10.5293 奇・R₈(2.000) = +27.3428/+13.5431・
  R₈(2.550) = +43.1594/+22.3361・R₈(2.697) = +48.9457/+25.7215。
  K2785 の 30 イベント dR7·j 窓 [+10.38, +43.41]（全正）と整合。
- x₆ = e6_lo が cos 側に初進入（w₇ の構造変化）・τ⁹ 純定数項は
  cos(w)−1 が w の偶数次のみで w⁹ 項を持たないため現れない
  （K2785 で τ⁸ が初登場した純定数系列は τ⁹ で途切れる）。
  w₁ 線形項 −8τ⁷w₁/315（偶）/−τ⁷w₁/10080（奇）は cos の
  +w⁸/40320 の x⁹ 係数 8(2τ)⁷w₁ 由来。
- **認証付き L₈**:
  L₈ = 48.945679023617132702196869491206（D_max・偶）・
  奇 25.721482721697040263302791113743。argmax は両パリティとも
  D* = D_max = 2.697373051497 — L₁..L₇ と同じ達成点。認証 bracket
  幅 0（端点達成）・grid 20001 点交差検証。L₇/L₈ 比 2.058
  （倍々構造の継続）。L₇/L₆ は stiff7/stiff6 多項式から同一手続き
  で再認証（K2785/K2784 出版値と完全一致・回帰）。
- **符号交互の Sturm 認証（K2785 次課題2）**:
  R₆/R₇/R₈ の D 多項式の実根を [D_min, D_max]（両パリティ）で
  Sturm 孤立化（tol 1e-40）すると 0 個。端点符号と合わせて
  **R₆ > 0・R₇ < 0・R₈ > 0 が定義域全体・両パリティで
  COMPUTED-certified**。grid min|R_k| = 5.43/2.80（R₆）・
  10.76/5.39（R₇）・21.51/10.53（R₈）で係数誤差 ~1e-60 より
  60 桁以上大きい。符号交互則は R₅<0・R₆>0・R₇<0・R₈>0 まで確定。
- **組立 8 項評価**:
  m_hi·j ≥ C_step·D−L₁/j−…−L₇/j⁷−L₈/j⁸−K₉/j⁹
  （全 frac・両パリティ・j ≥ j₀・L₁..L₅ = K2783 認証値・
  L₆/L₇ = 再認証・L₈ = 本項目）。sup 台帳 R₁..R₈ が閉じ、
  未定は K₉ のみ。
- margin: j ≥ 5013 で C_step·D_min−Σ_{k≤8} L_k/j^k = +0.050934308
  → K₉ ≤ 1.018e32・j ≥ 1e6 で +0.125899856 → 1.259e53。
  j ≥ 375 では −0.885721043（8 項でも不十分・L₁/j 支配・不変）。
- **9 次ノイズフロアの完全特性化**（本項目固有の発見）:
  失敗原因は 2 経路 — (a) census prec-72 丸めノイズ ~1e-72·j⁹
  （j=1e8 で ~2.9・K2785 の 8 次フロアは同点で <5e-5）、
  (b) census π 誤差 6.435e-68 が j⁰ ブラケット定数コンボ
  C_STEP·(C0−χ0+1−frac) に入る（frac=0.7229 で測定 +8.48e-69・
  j⁸ 増幅で j=1e8 の dR8 に −8.5e-5・mode 3 の α 項は j⁹ 増幅で
  +143897 パターン）。HP パイプライン（prec 140・π を 1e-135 で
  再計算・真 π の α/χ0/C0/C_STEP を j⁰/j⁹ 位に使用・全評価を
  コンテキスト内で実行）で両方を除去: 12 random-j イベント全件で
  |dR8| ≤ 7.2e-4（R9(frac)/j 支配）・j=1e8 で |e8est−e8| ≤ 2.3e-9。
  frac 一致トリオ（j=2.4e7/4.9e7/1e8・frac≈0.722）で R9 観測
  −25.95/−26.01/−25.98・spread 0.055（j 比 4.17）。
- **e9 ウィンドウ（COMPUTED）**: (e8est−e8)·j = e9+c·j の 6 点
  フィットで e9_hi = −22.556・e9_lo = −61.938。R9(frac) 観測は
  30 イベントで全負（even −89..−48・odd −50..−26）。
- **c ドリフトは CLOSED（corrigendum）**: 初版が OPEN として開示した
  c_hi = +5.079e-9・c_lo = +5.071e-9 は engine9 の sin d⁹ 符号バグ
  （−1/362880 → +1/362880）による e8 定数誤差 δ の偽装
  （(e8est−e8)·j ウィンドウでは c = −δ と等価）。修正後は
  c_hi = −1.384e-12・c_lo = −1.595e-11 でフィットノイズのゼロ・
  mode 2 残差は 3.7e-10 → 7.9e-12 に 47 倍改善（初版で j⁻¹⁰
  打ち切りと誤読した残差がバグの署名だった）。非ラッダー j⁻⁸
  構造・交差方程式ギャップの疑いは撤回。
- mech9.py（独立機械的級数反転・交差方程式不使用）:
  a₈(hi) = E8_HI と 2.11e-67・a₈(lo) = E8_LO と 8.53e-64 一致・
  a₁..a₇ は K2782-K2785 出版値と 1e-60 台で一致（回帰）・
  R8_mech = R8_closed 全 7 点 diff 0・R7 回帰再現。

## エピステミック状態

- U_hi・U_lo 多項式・e8_hi・e8_lo・R₈ 閉形式: **PROVED級導出**
  （明示的剰余付き Taylor・機械展開（engine9.py・mode 1 回帰付き）+
  手証明可能な交差方程式 j⁻⁹ 係数比較・c コンパクト上一様・
  j ≥ j₀ 全称）+ 60 桁 COMPUTED 検証（census 18 + random-j 12 +
  Newton 4×2 + Richardson 10）+ 独立機械的反転（mech9.py）による
  二重導出。O(j⁻¹⁰) 剰余の明示定数は非明示。
- R₆>0・R₇<0・R₈>0（定義域・両パリティ）: **COMPUTED-certified**
  （Sturm 実根非存在の明示出力・min|R_k| = O(1) ≫ 係数誤差 1e-60）。
- L₈: **COMPUTED-certified**（K2783-K2785 と同じ枠組み・厳密有理数
  Sturm 孤立化 + 端点厳密評価・認証 bracket 幅 0・真の超越定数との
  差は係数の 72 桁内部精度由来 ~1e-70）。
- e9_hi/e9_lo・R9(frac) 範囲・margin・j₀ 観察: COMPUTED。
- c ドリフト: **CLOSED**（初版 OPEN は engine9 sin d⁹ 符号バグの
  偽装と判明・corrigendum。非ラッダー構造の疑いは撤回）。
- 組立不等式の R_k ≥ −L_k（点別・k ≤ 8）: PROVED級。
  K₉ の明示値: 残件（全称命題化の次の本丸）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. ~~**K₉ の明示定数化**（O(j⁻⁹) 剰余・K2763 次課題1 の次の本丸）~~ **CLOSED（K2787・2026-12-21 1600z セッション）**: e9_hi = −22.55618110715414603516910834489043597182346301092936498450・e9_lo = −61.93929822263516607797241012621323914152827976191401872039・R₉ 閉形式（定義域全体・両パリティで負・τ¹⁰ 純定数 4τ¹⁰/14175 復帰）・L₉ = 101.193720484687224578436192579613（D_max・偶・Sturm 認証 bracket 幅 0）・符号交互 R₇<0・R₈>0・R₉<0 の Sturm 認証・sup 台帳 R₁..R₉ 完了・組立 9 項評価まで実施（残る未定は K₁₀ のみ）。以下は解決時の見通しの記録:
   十次展開（engine10）で R₉ 閉形式 → L₉ = sup|R₉| 認証 → K₁₀ のみ
   残る階段を 1 段進める。c ドリフトは corrigendum で解決済み
   （障害なし）。経験的 R₉ は全イベントで負（|R₉| ≤ 89.32）なので
   L₉ は評価に使える向き。margin は j ≥ 5013 で +0.0509 →
   K₉ ≤ 1.018e32（経験的 |R₉| ≤ 89.32 なので 30 桁以上の余裕）。
   準備済み: eng10prep kit（engine10.py の x⁰..x⁹ 回帰・sign guard・
   V_hi/V_lo 数値検証 ALL OK・`research/experiments/eng10prep-1530z-20261221/`）。
   engine10 で新規なのは cos の −d¹⁰/3628800 のみ・sin は d⁹ まで
   不変（d¹¹ = O(x¹¹) は十次では不要）。
2. ~~c ドリフトの正体~~ **CLOSED**（engine9 sin d⁹ 符号バグと判明・
   corrigendum）。
3. **h_lo 側の剛性評価**（K2763 次課題2・cos 側のみ残り・引き継ぎ）。
4. e18 閉形式（K2777 次課題1・着手前に claims listing で stake 確認）。
