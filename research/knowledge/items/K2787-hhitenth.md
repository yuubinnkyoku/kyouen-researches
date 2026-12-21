---
id: K2787
title: "命題 十次展開 V_hi(c)・V_lo(c)・交差の j⁻¹⁰ 係数 e9_hi・e9_lo・m_hi·j の j⁻⁹ 係数 R₉(D, parity) 閉形式・認証付き L₉ = sup|R₉|・符号交互 R₇<0・R₈>0・R₉<0 の Sturm 認証 [PROVED級導出+60桁検証+独立機械的反転+Sturm認証]: K2786 次課題1を解決。engine10.py（eng10prep kit で回帰済み・x⁰..x⁹ は engine9 と辞書単位完全一致・sin d⁹ sign guard と cos d¹⁰ = −t¹⁰/3628800 guard 付き）で V_hi(b)/V_lo(b) を機械導出し、交差方程式の j⁻¹⁰ 係数比較（新ブロック M⁵・N⁗・P‴・Q″・U′・V）から **e9_hi = −22.55618110715414603516910834489043597182346301092936498450 [EXACT]**（K2786 Newton 観測 −22.556 の閉形式化・x_hi = α*j+chi0−γ_hi/j+…+e9_hi/j⁹+O(j⁻¹⁰)）・**e9_lo = −61.93929822263516607797241012621323914152827976191401872039 [EXACT]**（観測 −61.938 の閉形式化）を確定。**R₉(D,parity) = −W₉(parity,D)−S₁₀**（W₉_even = [w²]₁₀/2−[w⁴]₁₀/24+[w⁶]₁₀/720−[w⁸]₁₀/40320+4τ¹⁰/14175・W₉_odd = 同式の /4,/16,/64,/256,/1024 スケーリング・**τ¹⁰ 純定数 4τ¹⁰/14175 が復帰**（τ⁸（W₇）→ τ⁹ 欠落（W₈）→ τ¹⁰（W₉）・cos(w)−1 が偶数次のみで W の次数が偶のときちょうど純定数が現れる・eng10prep mode D の予告どおり）・w₈ に x₇ = e7_lo が cos 側に進入）で m_hi·j = C_step·D+R/j+R₂/j²+…+R₉/j⁹+O(j⁻¹⁰) が確定。R₉ は定義域全体・両パリティで負（R₈ の全正と符号反転）: R₉(1.697) = −43.3761 偶/−20.7918 奇・R₉(2.697) = −101.1937/−50.2687（K2786 の 30 イベント R9(frac) 観測 even −89..−48・odd −50..−26 と整合・18 census イベントで R9_obs vs R9_closed が HP 域 |dR9| = 0.0000）。**認証付き L₉ = sup|R₉(D,parity)| = 101.193720484687224578436192579613**（D_max・偶・Sturm 孤立化・認証 bracket 幅 0・argmax は L₁..L₈ と同じ D* = D_max = 2.697373051497）・奇 50.268679929034956542807874336973。倍々構造継続（L₆..L₉ = 11.63/23.79/48.95/101.19・比 2.046/2.058/2.068）・L₈/L₇ は stiff8/stiff7 多項式から再認証で K2786/K2785 出版値と完全一致。**符号交互の Sturm 認証**: R₇/R₈/R₉ の D 多項式の実根を [D_min, D_max]（両パリティ）で Sturm 孤立化（tol 1e-40）し 0 個を明示出力 → R₇<0・R₈>0・R₉<0 が定義域全体・両パリティで COMPUTED-certified（grid min|R_k| = 10.76/5.39・21.51/10.53・43.38/20.79 ≫ 係数誤差 1e-60・符号交互則 R₅<0・R₆>0・R₇<0・R₈>0・R₉<0 まで確定）。**組立 9 項評価** m_hi·j ≥ C_step·D−Σ_{k≤9} L_k/j^k−K₁₀/j¹⁰（L₁..L₅ = K2783 認証値・L₆/L₇/L₈ = 再認証・L₉ = 本項目）で **sup 台帳 R₁..R₉ が閉じ**、残る未定は O(j⁻¹⁰) 剰余の明示定数 K₁₀ のみ。margin: j ≥ 5013 で +0.050934308 → K₁₀ ≤ 5.105e35・j ≥ 1e6 で +0.125899856 → K₁₀ ≤ 1.259e59・j ≥ 375 では −0.885721043（L₁/j 支配・不変）。**出版前バグ2件の捕捉（本項目固有の方法論的成果）**: 手閉形式の初版は (a) U′ ブロックの微分元 pdiff_B(V_HIP)（誤）→ pdiff_B(U_HIP)（正・k 番目 poly の m=1 項には k 番目 poly の 1 階導関数）・(b) W₉ の [w⁴]₁₀/24 の w₃² 項 (τ/2)w₃²（誤）→ τ²w₃²（正・分割 (1,1,4,4) は 6·w[1]²·w[4]²/24）の 2 バグで e9_hi/e9_lo が +38.20/+205.07 だった。mech10.py の機械的級数反転（a9 = −B/A・per-(mo,m) ブロック分解・Newton 観測を仲裁者とする二分法・偶奇誤差比 16:1）で push 前に捕捉・修正（K2786 の sin d⁹ バグが出版後 corrigendum になったのとの対比）。「手閉形式の出版前に機械反転を必ず回す」を以後の標準作法とし hhitenth.py に恒久記録。**十次ノイズフロア**: census 丸め 1e-72·j¹⁰（j=5e6 で ~1e-5・j=1.9e7 で ~6）→ mode 4 は j ≤ 5e6 を census・超は HP（prec 140）。census-π R1 閉形式チャネル ~8.48e-69·j⁸ が j=1e8 の dR9 に +8.47e-5（実測）→ frac 一致トリオは j ≤ 2.4e7 に移設（5991899/11994495/23991990・frac≈0.723・j 比 4.00・R10(0.723,奇) = +51.42・spread 0.036 → R9_closed 正確・R10(frac) j 非依存）。mode 3 の census-γ π チャネル ~2.5e-68·j⁹ が j=1e8 で ~2.5e4 → e10 ウィンドウから j=1e8 点を除外。**e10 ウィンドウ（COMPUTED）**: (e9est−e9)·j = e10+O(1/j) の 3 点（j ≤ 1e7）で e10_hi = +38.855（spread 0.0007）・e10_lo = +120.064（spread 0.0024）・R10(frac) 観測 [+41.450, +184.612] 27 イベント全正（R₉ の全負と符号反転）。検証: engine10 回帰 + 60 桁 Decimal 7 mode + mech10 + stiff9 mode A-D ALL OK・二重実行 byte 一致"
kind: proposition
status: computed
aliases:
- hhitenth
- tenth-order-expansion
- r9-closed-form
- e9-hi-e9-lo-crossing
- certified-l9
- sign-alternation-r9
- k9-explicit-constant
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2786
  note: 次課題1（K₉ の明示定数化・十次展開）を解決。e9_hi = −22.55618…・e9_lo = −61.93930…（Newton 観測の閉形式化）・R₉ 閉形式（R₉ は定義域全体で負 = R₈ と符号反転）・L₉ = 101.1937…・符号交互 R₉<0 の Sturm 認証・sup 台帳 R₁..R₉ 完了（残る未定は K₁₀ のみ）
- type: related
  target: K2763
  note: 次課題1（剛性不等式の明示定数化）の sup 台帳 R₉ まで拡張。L₉ = 101.1937…（D_max・偶・認証 bracket 幅 0）・9 項評価まで組立（残る未定は K₁₀ のみ）
- type: related
  target: K2783
  note: Sturm 認証枠組み（stiff.py）の十次適用 + R₇/R₈/R₉ 実根カウント（符号交互認証の拡張）。L₈/L₇ 再認証で K2786/K2785 出版値と完全一致（回帰）
artifacts:
- path: research/experiments/hhitenth-1600z-20261221/README.md
  role: writeup
  note: 主結果・出版前バグ2件・エピステミック表・ファイル一覧・技術 lesson
- path: research/experiments/hhitenth-1600z-20261221/PROOF.md
  role: proof
  note: §0 設定・§1 十次機械展開・§2 交差 j⁻¹⁰ 係数比較（e9_hi・e9_lo）・§3 R₉ 組立（W₉・w₈・S₁₀・τ¹⁰ 純定数復帰）・§4 mech10 と出版前バグ2件（二分法）・§5 十次ノイズフロア・§6 L₉ と符号交互の Sturm 認証・§7 組立 9 項評価と margin・§8 e10 ウィンドウ・§9 エピステミック状態・§10 次課題
- path: research/experiments/hhitenth-1600z-20261221/hhitenth.py
  role: verification-script
  note: 60 桁 Decimal 検証スクリプト（mode1 回帰+sign guard・mode2 V Richardson・mode3 Newton+e10 ウィンドウ・mode4 18 census・mode5 HP random-j 12・mode5b frac 一致トリオ・mode6 構造・決定的・出版前バグ2件の教訓コメント付き）
- path: research/experiments/hhitenth-1600z-20261221/mech10.py
  role: verification-script
  note: 独立機械的級数反転検証器（交差方程式不使用・a₁..a₉ 再導出・per-(mo,m) ブロック二分法・機械的 R₉/R₈）
- path: research/experiments/hhitenth-1600z-20261221/stiff9.py
  role: verification-script
  note: R₉ D-多項式組立 + 厳密有理数 Sturm 孤立化による認証付き sup L₉ + L₈/L₇ 再認証 + R₇/R₈/R₉ 実根カウント（符号交互認証） + 組立 9 項評価 + margin（mode A-D・決定的）
- path: research/experiments/hhitenth-1600z-20261221/engine10.py
  role: derivation-script
  note: 純 Python 記号級数エンジン十次版（eng10prep kit と byte 同一・ORD=11・x⁰..x⁹ は engine9 と完全一致の回帰検証済み・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/eng10check.py
  role: verification-script
  note: engine10 検証器（eng10prep kit と byte 同一・依存・sign guard・W₉ 予告）
- path: research/experiments/hhitenth-1600z-20261221/engine9.py
  role: derivation-script
  note: K2786 kit と同一（依存・修正版・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/engine6.py
  role: derivation-script
  note: K2782 kit と同一（依存・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/engine7.py
  role: derivation-script
  note: K2784 kit と同一（依存・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/engine8.py
  role: derivation-script
  note: K2785 kit と同一（依存・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/hhisixth.py
  role: verification-script
  note: K2782 kit と同一（依存・census 機構・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/hhiseventh.py
  role: verification-script
  note: K2784 kit と同一（依存・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/hhieighth.py
  role: verification-script
  note: K2785 kit と同一（依存・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/hhininth.py
  role: verification-script
  note: K2786 kit と同一（依存・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/mech7.py
  role: verification-script
  note: K2784 kit と同一（依存・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/mech8.py
  role: verification-script
  note: K2785 kit と同一（依存・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/mech9.py
  role: verification-script
  note: K2786 kit と同一（依存・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/stiff.py
  role: verification-script
  note: K2783 kit と同一（依存・Sturm 機構・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/stiff6.py
  role: verification-script
  note: K2784 kit と同一（依存・L₆ 認証・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/stiff7.py
  role: verification-script
  note: K2785 kit と同一（依存・L₇ 認証・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/stiff8.py
  role: verification-script
  note: K2786 kit と同一（依存・L₈ 認証・sha256 は MANIFEST 参照）
- path: research/experiments/hhitenth-1600z-20261221/outputs/hhitenth-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・run2 と byte 一致・md5 537f12b5…）
- path: research/experiments/hhitenth-1600z-20261221/outputs/hhitenth-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
- path: research/experiments/hhitenth-1600z-20261221/outputs/mech10-run1.txt
  role: verification-output
  note: mech10 出力（md5 09b4380a…・run2 と byte 一致）
- path: research/experiments/hhitenth-1600z-20261221/outputs/mech10-run2.txt
  role: verification-output
  note: mech10 出力 run2（run1 と byte 一致・決定性）
- path: research/experiments/hhitenth-1600z-20261221/outputs/stiff9-run1.txt
  role: verification-output
  note: stiff9 出力（ALL MODES: ALL OK・md5 e498333e…・run2 と byte 一致）
- path: research/experiments/hhitenth-1600z-20261221/outputs/stiff9-run2.txt
  role: verification-output
  note: stiff9 出力 run2（run1 と byte 一致・決定性）
---

## 概要

K2786 次課題1（K₉ の明示定数化・十次展開・R₉ 閉形式・L₉ 認証による
sup 台帳の R₉ までの拡張）をクローズした。T_hi・T_lo の十次漸近展開
係数 V_hi(c)・V_lo(c) を機械導出し、(a) 交差方程式の j⁻¹⁰ 係数比較に
よる e9_hi・e9_lo の閉形式、(b) m_hi·j の j⁻⁹ 係数 R₉(D, parity) の
閉形式、(c) 認証付き L₉ = sup|R₉|、(d) R₇<0・R₈>0・R₉<0 の Sturm に
よる符号交互認証、を 60 桁検証 + 独立機械的反転 + Sturm 認証付きで
確定した。sup 台帳 R₁..R₉ が閉じ、剛性不等式の全称命題化に残る未定は
O(j⁻¹⁰) 剰余の明示定数 K₁₀ のみとなった。

## 出版前バグ2件（mech10 二分法で push 前に捕捉）

手閉形式の初版は 2 つの独立バグを含み、mech10.py の機械的級数反転
（Newton 観測を仲裁者とする per-(mo,m) ブロック二分法）で出版前に
捕捉・修正した（K2786 の sin d⁹ 符号バグが出版後 corrigendum に
なったのとの対比・本項目に corrigendum は不要）:

1. **U′ ブロックの微分元**: `UB1 = pdiff_B(V_HIP)` は V の導関数を
   返していた（正しくは `pdiff_B(U_HIP)`・k 番目 poly の m=1 項には
   k 番目 poly の 1 階導関数が必要・lo 側 ULO1 も同様）。
   e9_hi/e9_lo が +38.20/+205.07 ずれていた。
2. **W₉ の w₃² 項**: [w⁴]₁₀/24 の w₃² 係数を (τ/2) としていた
   （正しくは τ²・分割 (1,1,4,4) は 6·w[1]²·w[4]²/24 = (2τ)²w₃²/4）。
   偶奇誤差比 16:1 がこの項に孤立。

検出経路: mech10 の a9 = −22.556/−61.939 が Newton 観測と一致し、
手閉形式だけが矛盾 → per-(mo,m) ブロック分解で全誤差が (9,1)
ブロックに孤立 → U′ 修正 → 残差が偶奇比 16:1 で w₃² 項に孤立。
「手閉形式の出版前に機械反転を必ず回す」を以後の標準作法とし
hhitenth.py にコメント付きで恒久記録した。

## 主結果

    T_hi(j, α*j+c) = 1+G/j+…+Q_hi(c)/j⁸+U_hi(c)/j⁹+V_hi(c)/j¹⁰+O(j⁻¹¹)
    T_lo(j, α*j+c) = 1+G/j+…+Q_lo(c)/j⁸+U_lo(c)/j⁹+V_lo(c)/j¹⁰+O(j⁻¹¹)
    交差 j⁻¹⁰ 式: G′k9+H′k8+H″(dh+eg+f²/2−Γk7)+K′k7+K″(dg+ef−Γh)
              +K‴(d²e−Γe²−2Γdf+Γ²g)/2+L′h+L″(df+e²/2−Γg)
              +L‴(Γ²f/2−Γde+d³/6)+L⁗(Γ²d²/4−Γ³e/6)+M′g
              +M″(de−Γf)+M‴(Γ²e−Γd²)/2−M⁗Γ³d/6−M⁵Γ⁵/120
              +N′f+N″(d²−2Γe)/2+N‴Γ²d/2+N⁗Γ⁴/24+P′e−P″Γd
              −P‴Γ³/6+Q′d+Q″Γ²/2−U′Γ+V = 0
    e9_hi = −22.55618110715414603516910834489043597182346301092936498450
    e9_lo = −61.93929822263516607797241012621323914152827976191401872039
    m_hi·j = C_step·D+R/j+R₂/j²+…+R₉/j⁹+O(j⁻¹⁰)
    R₉(D,parity) = −W₉(parity,D)−S₁₀
    W₉_even = [w²]₁₀/2−[w⁴]₁₀/24+[w⁶]₁₀/720−[w⁸]₁₀/40320+4τ¹⁰/14175
    W₉_odd  = ([w²]₁₀/2)/4−([w⁴]₁₀/24)/16+([w⁶]₁₀/720)/64
              −([w⁸]₁₀/40320)/256+(4τ¹⁰/14175)/1024
    （[w²]₁₀/2 = 2τw₈+w₁w₇+w₂w₆+w₃w₅+w₄²/2・w₈ の x₇ = e7_lo 進入・
      純定数 (2τ)¹⁰/3628800 = 4τ¹⁰/14175 が復帰）

- V_hi(χ0) = −0.736015696111272325230067089763752542912819975972366175719529447・
  V_lo(c₀) = −9.991511796770735424338417057016383232333896845262231200675420697・
  M_hi⁵(χ0) = −0.028872106581312627810434658035840392173032387839074127928734896・
  N_hi⁗(χ0) = +0.2204901738077450120367480851330247687515820121593505188875573538・
  P_hi‴(χ0) = −0.011199598949340834138800026773327927406923979026922590795549560・
  Q_hi″(χ0) = −0.713898774831826254227408964308076625387749359980045216843665794・
  U_hi′(χ0) = +1.0234712724750560365548159434197891624922460011204882847675047504・
  M_lo5(c₀) = −0.028872106581312627810434658035840392173032387839074127928734896・
  N_lo4(c₀) = +0.5056967225868839904059079152071908787392994231365800408350459605・
  P_lo3(c₀) = −1.195719354343980738732040872743590030245259957595797173990374181・
  Q_lo2(c₀) = −0.571870471390253096933116984646307006147852001337254117868482391・
  U_lo′(c₀) = +5.5820273303803454460566096125355219421580434321157458560238708753。
  M の多項式は B について次数 5 なので M⁵ は定数 — M_hi⁵(χ0) =
  M_lo5(c0) の 60 桁一致は構造的必然。
- **R₉ は定義域全体・両パリティで負**（R₈ の全正と符号反転）:
  R₉(1.697) = −43.3761 偶/−20.7918 奇・R₉(2.000) = −55.4268/−26.5464・
  R₉(2.550) = −88.7816/−43.5943・R₉(2.697) = −101.1937/−50.2687。
  K2786 の 30 イベント R9(frac) 観測（even −89..−48・odd −50..−26）と整合。
- **τ¹⁰ 純定数の復帰**: cos(w)−1 は w の偶数次のみなので、W の次数が
  偶数のときちょうど純定数が現れる: τ⁸（W₇・K2785）→ τ⁹ 欠落
  （W₈・K2786）→ **τ¹⁰ = 4τ¹⁰/14175（W₉）**。eng10prep kit mode D の
  予告（b=0 評価で −(2τ)¹⁰/3628800 と 4e-83 一致）の組立での確定。
- **認証付き L₉**:
  L₉ = 101.193720484687224578436192579613（D_max・偶）・
  奇 50.268679929034956542807874336973。argmax は両パリティとも
  D* = D_max = 2.697373051497 — L₁..L₈ と同じ達成点。認証 bracket
  幅 0（端点達成）・grid 20001 点交差検証。倍々構造継続
  （L₆..L₉ = 11.63/23.79/48.95/101.19・比 2.046/2.058/2.068）。
  L₈/L₇ は stiff8/stiff7 多項式から同一手続きで再認証
  （K2786/K2785 出版値と完全一致・回帰）。
- **符号交互の Sturm 認証**: R₇/R₈/R₉ の D 多項式の実根を
  [D_min, D_max]（両パリティ）で Sturm 孤立化（tol 1e-40）すると
  0 個。端点符号と合わせて **R₇<0・R₈>0・R₉<0 が定義域全体・
  両パリティで COMPUTED-certified**。grid min|R_k| = 10.76/5.39（R₇）・
  21.51/10.53（R₈）・43.38/20.79（R₉）で係数誤差 ~1e-60 より 60 桁
  以上大きい。符号交互則は R₅<0・R₆>0・R₇<0・R₈>0・R₉<0 まで確定。
- **組立 9 項評価**:
  m_hi·j ≥ C_step·D−L₁/j−…−L₈/j⁸−L₉/j⁹−K₁₀/j¹⁰
  （全 frac・両パリティ・j ≥ j₀・L₁..L₅ = K2783 認証値・
  L₆/L₇/L₈ = 再認証・L₉ = 本項目）。**sup 台帳 R₁..R₉ が閉じ**、
  未定は K₁₀ のみ。
- margin: j ≥ 5013 で C_step·D_min−Σ_{k≤9} L_k/j^k = +0.050934308
  → K₁₀ ≤ 5.105e35・j ≥ 1e6 で +0.125899856 → 1.259e59。
  j ≥ 375 では −0.885721043（9 項でも不十分・L₁/j 支配・不変）。
- **十次ノイズフロア**: census 丸め 1e-72·j¹⁰（j=5e6 で ~1e-5・
  j=1.9e7 で ~6）→ mode 4 は j ≤ 5e6 を census・超は HP（prec 140）。
  census-π R1 閉形式チャネル ~8.48e-69·j⁸ が j=1e8 の dR9 に
  +8.47e-5（実測）→ frac 一致トリオは j ≤ 2.4e7 に移設
  （5991899/11994495/23991990・frac≈0.723・j 比 4.00・
  R10(0.723,奇) = +51.42・spread 0.036 → R9_closed 正確・
  R10(frac) j 非依存）。mode 3 の census-γ π チャネル
  ~2.5e-68·j⁹ が j=1e8 で ~2.5e4 → e10 ウィンドウから j=1e8 点を
  除外（j ≤ 1e7 の 3 点で一致）。
- **e10 ウィンドウ（COMPUTED）**: (e9est−e9)·j = e10+O(1/j) の
  3 点（j ≤ 1e7）で e10_hi = +38.855（spread 0.0007）・
  e10_lo = +120.064（spread 0.0024）。R10(frac) 観測
  [+41.450, +184.612]（27 イベント・全正・R₉ の全負と符号反転）。
- **mech10.py（独立機械的級数反転・交差方程式不使用）**:
  a₉(hi) = E9_HI と 4.25e-67・a₉(lo) = E9_LO と 2.21e-61 一致・
  a₁..a₈ は K2782-K2786 出版値と 1e-60 台で一致（回帰）・
  R9_mech = R9_closed 全 7 点 diff 0・R8 回帰再現。

## エピステミック状態

- V_hi・V_lo 多項式・e9_hi・e9_lo・R₉ 閉形式: **PROVED級導出**
  （明示的剰余付き Taylor・機械展開（engine10.py・mode 1 回帰 +
  sign guard）+ 手証明可能な交差方程式 j⁻¹⁰ 係数比較・c コンパクト
  上一様・j ≥ j₀ 全称）+ 60 桁 COMPUTED 検証（census 18 + random-j 12
  + Newton 3×2 + Richardson 10）+ 独立機械的反転（mech10.py・出版前
  二分法）による二重導出。O(j⁻¹¹) 剰余の明示定数は非明示。
- R₇<0・R₈>0・R₉<0（定義域・両パリティ）: **COMPUTED-certified**
  （Sturm 実根非存在の明示出力・min|R_k| = O(1) ≫ 係数誤差 1e-60）。
- L₉: **COMPUTED-certified**（K2783-K2786 と同じ枠組み・厳密有理数
  Sturm 孤立化 + 端点厳密評価・認証 bracket 幅 0）。
- e10_hi/e10_lo・R10(frac) 範囲・margin・j₀ 観察: COMPUTED。
- 組立不等式の R_k ≥ −L_k（点別・k ≤ 9）: PROVED級。
  K₁₀ の明示値: 残件（全称命題化の次の本丸）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. **K₁₀ の明示定数化**（O(j⁻¹⁰) 剰余・K2763 次課題1 の次の本丸）:
   十一次展開（engine11）で R₁₀ 閉形式 → L₁₀ = sup|R₁₀| 認証 →
   K₁₁ のみ残る階段を 1 段進める。十一次で新規なのは sin の
   −d¹¹/39916800 のみ（cos は d¹⁰ まで不変）。e10_hi = +38.855・
   e10_lo = +120.064・R10 全正観測済み・W₁₀ の次数は偶なので
   τ¹¹ 純定数は現れない予想（τ 純定数系列は偶数次のみ）。
   **mech11 を先に用意して出版前二分法を標準作法に**
   （本項目の教訓）。ノイズフロア: census-π R1 チャネルが j¹⁰
   増幅になるため mode 5b トリオは j ≤ 6e6 程度に移設。
   準備済み: eng11prep kit（engine11.py の x⁰..x¹⁰ 回帰・sign
   guard・W_hi/W_lo 数値 Richardson ALL OK・
   `research/experiments/eng11prep-1630z-20261221/`）。十一次で新規な
   のは sin の −d¹¹/39916800 のみ・cos は d¹⁰ まで不変（d¹² = O(x¹²) は
   十一次では不要）。τ¹¹ 純定数は W₁₀ に現れないことが機械確定済み
   （mode D・B 指数 {1,3,5,7,9}・W_hi(χ0) = 0.79235679…・
   W_lo(c0) = 15.53673600…）。
2. **h_lo 側の剛性評価**（K2763 次課題2・cos 側のみ残り・引き継ぎ）。
3. e18 閉形式（K2777 次課題1・着手前に claims listing で stake 確認）。
4. 符号交互則の一般形の形式化（R_k > 0 ⟺ k 偶・k ≥ 6 が観測と
   R₅..R₉ の Sturm 認証で支持される・R₁₀ > 0 の認証が次の検証点・
   全称予想の形式化は十一次展開後）。
