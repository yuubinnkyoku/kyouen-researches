# 2026-12-20 0630z fast lane s11 (task 4): s=10 ep- 全 364 候補形式の box_q0 符号構造 [PROVED] (K2698)

claim: 2026-12-20-0630z-s10-epminus-formscan-claim (OPEN → CLOSED、
stake commit 4e03cf1a)。
0630z task 3 (K2697, ep+ formscan) の直接の続き・姉妹実験。
formscan kit (s10epminus-formscan-0630z-20261220)・K2698 として反映。

## やったこと

1. **全 364 形式の符号構造全称確定 [PROVED]** (formscan10m.js =
   K2697 kit の修正済み移植): always-below 320 / never-below 37 /
   conditional-1 ちょうど 6 / identical-to-box 1 (+g2+g12 自身)。
   **box_q0 (+g2+g12) と開窓内で交差する形式は 363 中ちょうど 6 つで、
   すべて高 t 側 below (below ⟺ t > t_cross)**。
   - 既知 (prescan b40 条件付き) 3 本: +f10+1, +g4+f8, +g6+f8。
   - **新発見 3 本: +2f10, +21, +f10+g10** (K2697 の +2g10 と同型:
     B≤40 の below-set に一度も現れない未達成交差。below としては
     B≤40 spot の 98 / 4 / 12 個で成立)。
2. **交差 6 本の 1e-15 精密化** (refine10m.js、signAt exact 二分):
   - +2f10 ∈ (6433653617762498, 6433653617762499)·10⁻¹⁵
   - +f10+1 ∈ (6486054846776653, 6486054846776654)·10⁻¹⁵
   - +g4+f8 ∈ (6548211459234561, 6548211459234562)·10⁻¹⁵
     (**prescan float 6.5482114592345635 から ~2.5e-15 修正**。
     dense-scan float64 の限界。本 bracket が正)
   - +g6+f8 ∈ (6571333056963856, 6571333056963857)·10⁻¹⁵
   - +f10+g10 ∈ (6608842052199753, 6608842052199754)·10⁻¹⁵
   - +21 ∈ (6625151965965637, 6625151965965638)·10⁻¹⁵
   すべて無理点 (全形式とも開窓内有理根なし)。6 交点は相異なる
   (共通因子 3 ペアを検査、窓内共有根 0)。
3. **境界縮退 8 形式の確定** (m4 | P_h、根は t0 = cot(π/20) ちょうど):
   -f2+g2, -f2+g8, -f2+f12, +g2+f8, +f8+g8, +f8+f12, +g8+g12,
   +f12+g12 (always 7 / never 1 / conditional 0)。**at-t2 縮退 0**
   (右端 = cot(π/21) は全形式無交差)。at-t0 ⟺ m4 | reduced 8/8。
   ep+ (K2697) と 7 形式共通 (ep+ の +g2+g12 ↔ ep− の +f12+g12
   = box 自身の違い)。
4. **有理一致排除 (全称)**: 全 363 形式が開窓内有理根なし
   (box_q0 と有理 spot で同値になる形式なし)。below-somewhere
   326 形式 52,975 ペアの有理一致 0 (below-set の値はすべて相異なる)。
5. **有限突合 (exact)**: B≤40 spot を Sturm 厳密列挙 (156 個、
   prescan b40 と集合完全一致)、364×156 = 56,784 の exact
   ゲーム整数差符号が分類予測と全一致。prescan always 26 ⊆
   always-below 320 (追加分 294)。per-spot below ≤ 全称
   below-somewhere (違反 0)。決定性: formscan 2 回・refine 2 回
   とも byte 一致 (timestamp 除く)。

## ep+ (K2697) との構造比較

- 交差本数: ep+ 2 本 (+2g10 低 t 側・新規, -f2+g8 高 t 側) vs
  ep− 6 本 (すべて高 t 側、うち 3 本新規)。
- always-below: ep+ 315 vs ep− 320。never-below: 46 vs 37。
- m4 | P (t0 縮退) は両側 8 形式で 7 形式共通。t0 = cot(π/20) は
  両窓の共有境界で、両側の formscan が独立に m4 判定を検証。
- もう一方の端 (ep+ の左端 cot(π/19), ep− の右端 cot(π/21)) は
  両側とも 0 形式。

## 移植で直した実装ポイント (formscan10p.js → formscan10m.js)

- 窓定数 (T0/T2 bracket)、I20/I21 への置換、boxq0 cvec
  ({i=1: 1, i=11: 1})、境界根分類の左右反転、spot 列挙の
  Re(z^10) > 0 条件、crossChecks の prescan always 26・条件付き 3
  リスト、startup check (I20 有理根 {0,±1} は bracket 上方 0・
  I21 有理根なし・t0/t2 の 1e-12 囲いの Sturm 検証)。
- BR 宣言順バグ (startup check が BR.lo を宣言前に参照) を
  リテラル置換で修正。初回実行で allOK・unclassified 0 を確認。
- refine10m.js 新規作成: 条件付き 6 本の 1e-15 二分。初版で
  +2f10/+f10+g10 の 1e-12 bracket 推定を外れた (belowSubs の
  bracket[1] から幅 1 と誤推定。実際は幅 3) のを formout の
  実 bracket で修正。

## 限界 (正確な記載)

- 符号構造は 364 候補多項式に対する機械的全称確定。**below-値が
  すべて support≤2 形式で書けるという完全性は別課題**で、
  rank (27..30, B≤40 観測) の全称化 (certify) には達成可能性の
  一般論がさらに必要。ep− は条件付き 6 本で ep+ (2 本) より重い。
- 新規 3 本の大 B での達成可能性は未調査。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 次回レジューム候補

1. **certify (rank exactly 全称化)**: ep+ 側 (条件付き 2 本で軽い)
   から。below-set 完全性 (達成値がすべて support≤2 形式) +
   box_q0 達成の全称化。K2697/K2698 で候補外延と値の相異性は
   両側確定済み。
2. **新規条件付きの達成可能性調査 (両側)**: ep+ +2g10
   (t < 6.00361, spot 6/1 で未達成)、ep− +2f10 (t > 6.43365,
   B≤40 98 spot で below だが未達成)・+f10+g10 (t > 6.60884,
   12 spot)・+21 (t > 6.62515, 4 spot)。B を上げて C(26,5) 列挙で
   達成されるか。達成されれば rank 上昇の初観測。
3. **s=10 残窓**: ep± 以外の窓 (φ が π/19 以下など) の prescan・
   formscan。box_q0 が変わる窓では QG (K2685) の pin からやり直し。
