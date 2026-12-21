# hhininth kit — 九次展開 U_hi(c)/U_lo(c)・交差 j⁻⁹ 係数 e8_hi/e8_lo・R₈(D, parity) 閉形式・認証付き L₈・符号交互 R₆>0, R₇<0, R₈>0 の Sturm 認証

K2785（hhieighth）次課題1・次課題2をクローズする高速レーンセッション
（2026-12-21 1500z）の成果物一式。K2785 の sup 台帳 R₁..R₇ を R₈ まで
拡張し、組立 8 項評価まで完了。残る未定は O(j⁻⁹) 剰余の明示定数 K₉ のみ。

## 主結果

- **e8_hi = +13.30813634103888422255669894245278463962942360880130655226852**
  （K2785 Newton 観測 (e7est−e7)·j → +13.308 の閉形式化・EXACT）
- **e8_lo = +32.45049447404616359787103471675229997406262428961107958165852**
  （観測 +32.450 の閉形式化・EXACT）
- **R₈(D,parity) = −W₈(parity,D)−S₉** 閉形式（w₇ = 2τ(−x₆+…)・
  x₆ = e6_lo が cos 側に初進入・τ⁹ 純定数項は cos(w)−1 で相殺され
  W には w₁ 線形項 −8τ⁷w₁/315（偶）/−τ⁷w₁/10080（奇）として現れる）
- **R₈ は定義域全体・両パリティで正**（R₇ の全負と符号反転）:
  R₈(1.697) = +21.5143 偶/+10.5293 奇・R₈(2.697) = +48.9457/+25.7215
- **認証付き L₈ = sup|R₈(D,parity)| = 48.945679023491227714619755067753**
  （D_max・偶・Sturm 孤立化・認証 bracket 幅 0）・奇
  25.721482721571135275725676690291。L₇/L₈ 比 2.058（倍々構造継続）
- **符号交互 R₆>0, R₇<0, R₈>0 の Sturm 認証**（K2785 次課題2）:
  R₆/R₇/R₈ の D 多項式の実根が定義域 [D_min, D_max] に 0 個
  （両パリティ・厳密有理数 Sturm）・grid min|R_k| = 2.80/5.39/10.53 ≫
  係数誤差 1e-60
- **組立 8 項評価** m_hi·j ≥ C_step·D−Σ_{k≤8} L_k/j^k−K₉/j⁹ で
  sup 台帳 R₁..R₈ が閉じ、未定は K₉ のみ。
  margin: j ≥ 5013 で +0.050934308 → K₉ ≤ 1.018e32
- **ノイズフロアの完全特性化**（9 次固有の新発見）:
  census prec-72 丸めノイズ ~1e-72·j⁹（j=1e8 で ~2.9）と
  census π 誤差 6.435e-68 の j⁰ ブラケット定数コンボ混入
  （C_STEP·(C0−χ0+1−frac) に +8.48e-69・j⁸ 増幅で j=1e8 の dR8 に
  −8.5e-5・mode 3 の α 項は j⁹ 増幅で +143897 パターン）。
  HP パイプライン（prec 140・π を 1e-135 で再計算・真 π の
  α/χ0/C0/C_STEP を j⁰/j⁹ 位に使用）で両方を除去:
  全 12 random-j イベントで |dR8| ≤ 7.2e-4（R9(frac)/j 支配）・
  j=1e8 で |e8est−e8| ≤ 2.3e-9
- **e9 ウィンドウ（COMPUTED）**: (e8est−e8)·j = e9 + c·j で
  e9_hi = −22.556・e9_lo = −61.938（6 点フィット）。R9(frac) 観測は
  全負（even −89..−48・odd −50..−26）・frac 一致 3 点検証
  （j=2.4e7/4.9e7/1e8 で frac≈0.722 → −25.95/−26.01/−25.98・
  spread 0.055・j 比 4.17）
- **OPEN 現象の開示**: 線形 j ドリフト c_hi = +5.079e-9・
  c_lo = +5.071e-9（6 点/レーダーで ±2e-4 フィット）。
  パイプライン非依存（census==HP at j≤1e6）・π 誤差チャネルでは
  説明不能（≤1e-57）・R 側に類似なし（≤7e-10）・mech9 の結果より
  代数誤差でもない → 非ラッダー j⁻⁸ 構造か 9 次交差方程式の
  微小ギャップ。10 次キット用に OPEN として記録

## ファイル一覧

| ファイル | 役割 |
|---|---|
| engine9.py | 純 Python 記号級数エンジン九次版（ORD=10・x⁰..x⁸ 係数は engine8 と完全一致の回帰検証済み） |
| hhininth.py | 60 桁 Decimal 検証スクリプト（mode1 回帰・mode2 U Richardson・mode3 Newton+e9 ウィンドウ+c ドリフト・mode4 18 census・mode5 HP 12 イベント・mode5b frac 一致トリオ・mode6 構造） |
| mech9.py | 独立機械的級数反転検証器（交差方程式不使用・a₁..a₈ 再導出・機械的 R₈・R₇ 再チェック） |
| stiff8.py | R₈ D-多項式組立 + 厳密有理数 Sturm 孤立化による認証付き sup L₈ + L₇/L₆ 再認証 + R₆/R₇/R₈ 実根カウント（符号交互認証） + 組立 8 項評価 + margin 解析（mode A-D） |
| engine6/7/8.py, hhisixth.py, hhiseventh.py, hhieighth.py, mech7.py, mech8.py, stiff.py, stiff6.py, stiff7.py | 依存（K2782-K2785 kit と byte 同一・sha256 は MANIFEST 参照） |
| outputs/ | 全検証出力 run1/run2（byte 一致・決定性） |

## 検証モード

- hhininth.py: mode 1（engine9 回帰 + K2785 定数回帰 + e8 閉形式 vs
  Newton 観測）・mode 2（U_hi/U_lo 多項式 vs 数値 Richardson 10 点）・
  mode 3（Newton 交差 4 点 × 2 側・census j≤1e6 + HP j=1e7/1e8・
  e9 ウィンドウ+c ドリフト開示）・mode 4（18 census イベントで
  R8_obs vs R8_closed）・mode 5（random-j 12 イベント・HP・
  assert |dR8|<0.002）・mode 5b（frac 一致トリオ・spread<0.5）・
  mode 6（R8 構造値） — ALL MODES: ALL OK
- mech9.py: 機械的反転 a₈(hi) = E8_HI と 2.11e-67・a₈(lo) = E8_LO と
  8.53e-64・R8_mech = R8_closed 全 7 点 diff 0・R7 回帰再現 — ALL OK
- stiff8.py: mode A（R8_poly vs R8_closed・W8_poly vs W8_closed・
  出版サンプル 6 点）・mode B（30 イベント R9 推定・範囲
  [−89.32, −20.79] 全負）・mode C（L₈ 認証 + L₇/L₆ 再認証 +
  R₆/R₇/R₈ Sturm 実根 0 個 + grid 20001 点交差検証）・
  mode D（8 項不等式 + margin） — ALL MODES: ALL OK
- 決定性: 3 スクリプト × 2 回実行で byte 一致
  （md5: hhininth 164506587301b402f59c797dc32f1c21・
  mech9 59d10c4042b5c41f2698d5edf4966c87・
  stiff8 4fa270a3ff228581075cdab87947ecd1）

## エピステミック表

| 主張 | 状態 |
|---|---|
| U_hi/U_lo 多項式・e8_hi/e8_lo・R₈ 閉形式 | PROVED級導出（機械展開+交差方程式 j⁻⁹ 係数比較+独立機械的反転の二重導出+60 桁検証） |
| R₆>0, R₇<0, R₈>0（定義域・両パリティ） | COMPUTED-certified（厳密有理数 Sturm 実根非存在・min|R_k| = O(1) ≫ 係数誤差 1e-60） |
| L₈ = sup|R₈| | COMPUTED-certified（Sturm 孤立化・認証 bracket 幅 0） |
| e9_hi/e9_lo・R9(frac) 範囲・margin | COMPUTED |
| c ドリフト（c_hi/c_lo ≈ +5.07e-9） | OPEN（10 次キット用・非ラッダー構造か微小ギャップ） |
| K₉ の明示定数 | 残件（次の本丸） |
| 11×11 空盤 | UNKNOWN（不変） |

## 技術 lesson

1. **次数を上げるほどノイズフロアが 1 桁早く来る**: 9 次検証は
   定数誤差を j⁹ で増幅するため、census（prec 72）の限界は
   K2785 の 8 次より 1 桁早い j=1e7-1e8 で現れる。HP パイプラインは
   「π を高精度で再計算する」だけでなく「j⁰ ブラケット定数コンボに
   真 π の定数を使う」まで必要（α 項と χ0/C0/C_STEP 項の両方）。
2. **localcontext は呼び出し点まで包む**: Newton 反復・ブラケット・
   R_k 評価のすべてを prec 140 コンテキスト内で実行しないと
   prec-72 丸めが残る（mode 3 の j=1e8 が −2.27e8 に爆発した
   失敗から修正）。
3. **W₈ 組立の係数バグは項別比で特定**: stiff8 の W₈_odd で
   w₁³w₂ の係数を −1/384 と誤植（正しく −1/96 = −(1/6)/16）した際、
   even OK/odd のみ 1.5e-3 失敗で odd 専用項を特定できた
   （K2785 の w₃² 項と同型の教訓）。
4. **τ⁹ は純定数として現れない**: cos(w)−1 の w⁹ 展開は x⁹ で
   相殺し、sin(w) の −w⁹/362880 は w₁⁹ = (2τ)⁹ なので W₈ には
   w₁ 線形項として入る（τ⁸ で純定数項が初登場した K2785 との
   対応関係の変化）。
5. **符号交互は Sturm で全称化できる**: R_k > 0/<0 の観察を
   「D 多項式の実根が定義域に 0 個 + 端点符号」で認証付きに
   昇格できる。min|R_k| が O(1) なら 72 桁係数誤差 (1e-60) は
   符号判定に影響しない。R₆/R₇/R₈ の 3 元に拡張したのが本 kit。
