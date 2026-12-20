---
id: K2698
title: "定理 S10-EP--FORMSCAN (s=10 ep- 全 364 候補形式の box_q0 符号構造) [PROVED]: s=10 ep- (φ ∈ (π/21, π/20)) において box_q0 = +g2+g12 (K2685 QG) と全 364 原子線形候補形式 (単原子 ±1/±2 52 + 2 原子 ±1±1 312) の差 h = form − box_q0 (P_h = (1+t²)^6·h ∈ Z[t], deg ≤ 12, B^12·P_h(A/B) === ゲーム整数差・固定スケール) の開窓 (cot(π/20), cot(π/21)) 上の符号構造を全称確定: always-below 320 / never-below 37 / conditional-1 ちょうど 6 / identical-to-box 1 (box 自身)。すなわち 363 形式中ちょうど 6 つだけが box_q0 と開窓内で交差し、**すべて below ⟺ t > t_cross (高 t 側 below)** で、交差点は窓内で t0 < 6.4336536177624989… (+2f10) < 6.486054846776653… (+f10+1) < 6.548211459234561… (+g4+f8) < 6.571333056963856… (+g6+f8) < 6.608842052199753… (+f10+g10) < 6.625151965965637… (+21) < t2 の順 (すべて無理点、1e-15 bracket は本文参照)。うち既知 (prescan b40 条件付き) は +f10+1, +g4+f8, +g6+f8 の 3 本で、**+g4+f8 の正確な交差 (6548211459234561, 6548211459234562)·10⁻¹⁵ は prescan dense-scan float 6.5482114592345635 から ~2.5e-15 修正** (float64 限界、本 bracket が正)。**新発見 3 本は +2f10 ∈ (6433653617762498, 6433653617762499)·10⁻¹⁵、+21 ∈ (6625151965965637, 6625151965965638)·10⁻¹⁵、+f10+g10 ∈ (6608842052199753, 6608842052199754)·10⁻¹⁵** で、B≤40 の below-set (達成値) に一度も現れない (未達成、K2697 の +2g10 と同型) が below としては B≤40 spot の 98 / 4 / 12 個で成立。境界縮退 (m4 | P_h、根は t0 ちょうど) は 8 形式 (-f2+g2, -f2+g8, -f2+f12, +g2+f8, +f8+g8, +f8+f12, +g8+g12, +f12+g12; always-below 7 / never-below 1 / conditional 0)、at-t2 縮退は 0 形式 (右端 = cot(π/21) は全形式無交差)。全 363 形式が開窓内有理根を持たない ⟹ どの形式も box_q0 と有理 spot で同値にならない。below-somewhere 326 形式の全 52,975 ペアが開窓内有理一致 0 ⟹ どの 2 形式も有理 spot で同値にならず below-set の値はすべて相異なる (条件付き 6 本の交差点も共通因子 3 ペアを検査して窓内共有根 0、6 点すべて相異なる)。検証: B≤40 の 156 spot (Sturm 厳密列挙、prescan b40 と集合完全一致) × 364 形式 = 56,784 個の exact ゲーム整数差符号が分類予測と全一致、prescan always 26 形式 ⊆ always-below 320、決定性 2 回 byte 一致 (formscan・refine とも)。帰結 (条件付き全称): below-値がすべて support≤2 原子線形形式で書けるなら、任意の有理 spot の below-set は {always-below 320} ∪ {6 条件付き (t > 各交差)} の部分集合で値は相異なる。rank の値 (27..30, B≤40 観測) と below-set 完全性 (達成可能性) は引き続き [COMPUTED] (certify は別課題)"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s10-special
- rational-spot
- irrationality
- rational-root-theorem
- sturm-count
- phase-transition
- window-degenerate-endpoint
- universal-scan
relations:
- type: extends
  target: K2697
  note: K2697 (S10-EP+-FORMSCAN) の ep− 側ミラー。実装 (formscan10m.js) は K2697 kit の formscan10p.js の修正済み移植 (rnorm 修正・gcd 共因子境界根判定・Sturm 厳密窓内判定を継承)。ep+ は交差 2 本 (+2g10 低 t 側, -f2+g8 高 t 側) だったのに対し ep− は交差 6 本すべて高 t 側。両窓の境界 t0 = cot(π/20) は m4 | P_h の 8 形式で共有 (ep+ の +g2+g12 が ep− では +f12+g12 に置換 = box 自身の違い)
- type: related
  target: K2685
  note: 定理 QG により ep− の box_q0 = +g2+g12 = 2·Im(z^2)+2·Im(z^12) を pin
- type: related
  target: K2696
  note: m4 (cot(π/20) の最小多項式) の整除判定と t0 縮退の整合 (8/8) は K2696 の手法を踏襲
- type: related
  target: K2695
  note: ep− 側窓 (cot(π/20), cot(π/21)) の定義・156 spot 列挙は s10epminus-prescan-0500z (K2695 系) と照合済み
artifacts:
- path: research/experiments/s10epminus-formscan-0630z-20261220/formscan10m.js
  role: verification-script
  note: 364 形式生成・P_h 構成・Sturm 厳密窓内判定・gcd 共因子による境界根判定 (at-t0/at-t2)・probe exact 符号・pairwise 有理一致排除・B≤40 spot 厳密列挙 + 56,784 exact 符号突合
- path: research/experiments/s10epminus-formscan-0630z-20261220/refine10m.js
  role: verification-script
  note: 条件付き 6 本の交差を signAt exact 二分で 1e-15 bracket に精密化・prescan float 一致検査
- path: research/experiments/s10epminus-formscan-0630z-20261220/outputs/formscan10m.json
  role: verification-output
  note: allOK true・決定性 2 回 byte 一致 (timestamp 除く)
- path: research/experiments/s10epminus-formscan-0630z-20261220/outputs/refine10m.json
  role: verification-output
  note: 6 条件付きの 1e-15 bracket・allOK true・決定性 2 回 byte 一致
- path: research/experiments/s10epminus-formscan-0630z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s10epminus-formscan-0630z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s10epminus-formscan-0630z.md
  role: session-log
---

# 定理 S10-EP--FORMSCAN (s=10 ep- 全 364 候補形式の box_q0 符号構造) [PROVED]

## 主張

s=10, ep<0 (Re(z^10) > 0 ⟺ φ ∈ (π/21, π/20))、t = cot φ、
開窓 (t0, t2) = (cot(π/20), cot(π/21)) = (6.31375…, 6.63457…)。
box_q0 = +g2+g12 (K2685 QG)。全 364 原子線形候補形式
(単原子 13×{±1,±2} = 52、2 原子 C(13,2)×{±1±1} = 312) について
h = form − box_q0、P_h(t) = (1+t²)^6·h ∈ Z[t] (deg ≤ 12)、
B^12·P_h(A/B) === ゲーム整数差 (固定スケール 2K=12)。

**符号構造 (開窓上、全称・機械的厳密)**:

1. **always-below 320** (h < 0 on 開窓)、**never-below 37** (h > 0)、
   **conditional-1 ちょうど 6**、identical-to-box 1 (+g2+g12 自身)。
2. **box_q0 と開窓内で交差するのは 363 形式中ちょうど 6 つで、
   すべて below ⟺ t > t_cross (高 t 側 below)**。交差点 (1e-15 bracket、
   すべて無理点):
   - **+2f10 (新発見)**: t_cross ∈ (6433653617762498,
     6433653617762499)·10⁻¹⁵ = 6.433653617762498…
   - **+f10+1 (既知)**: t_cross ∈ (6486054846776653,
     6486054846776654)·10⁻¹⁵ (prescan float 6.4860548467766534 一致)
   - **+g4+f8 (既知・修正)**: t_cross ∈ (6548211459234561,
     6548211459234562)·10⁻¹⁵。**prescan dense-scan float
     6.5482114592345635 は ~2.5e-15 ずれていた** (float64 限界。
     本 bracket が正)。
   - **+g6+f8 (既知)**: t_cross ∈ (6571333056963856,
     6571333056963857)·10⁻¹⁵ (prescan float 6.571333056963857 一致)
   - **+f10+g10 (新発見)**: t_cross ∈ (6608842052199753,
     6608842052199754)·10⁻¹⁵
   - **+21 (新発見)**: t_cross ∈ (6625151965965637,
     6625151965965638)·10⁻¹⁵ (t2 = 6.63456… に近い)
   新発見 3 本 (+2f10, +21, +f10+g10) は **B≤40 の below-set
   (達成値) に一度も現れない** (未達成、K2697 の +2g10 と同型) が、
   below としては B≤40 spot の 98 / 4 / 12 個で成立 (exact 突合整合)。
3. **境界縮退 (m4 | P_h、根は t0 ちょうど) は 8 形式**:
   -f2+g2, -f2+g8, -f2+f12, +g2+f8, +f8+g8, +f8+f12, +g8+g12,
   +f12+g12 (always-below 7 / never-below 1 (+g8+g12) / conditional 0)。
   **at-t2 縮退は 0 形式** (右端 = cot(π/21) は全形式無交差)。
   at-t0 ⟺ m4 | reduced (m4 は cot(π/20) の最小多項式・K2696) が
   8/8 で成立。ep+ (K2697) と 7 形式が共通 (ep+ の +g2+g12 が
   ep− では +f12+g12 に置換。box 自身の違いによる)。
4. **有理 spot での同値排除 (全称)**:
   - 全 363 形式とも開窓内有理根なし ⟹ **どの形式も box_q0 と
     有理 spot で同値にならない**。
   - below-somewhere 326 形式の全 52,975 ペアの差多項式の有理根を
     開窓内厳密判定して **有理一致 0** ⟹ **below-set 内の値は
     すべて相異なる**。
   - 条件付き 6 本の交差点: 共通因子を持つ 3 ペア
     (+2f10×+g4+f8 deg1, +2f10×+f10+g10 deg1, +g4+f8×+f10+g10 deg2)
     を検査し窓内共有根 0 ⟹ **6 交点はすべて相異なる**。

## 手法 (厳密性の内訳)

- K2697 kit (formscan10p.js) の修正済み実装を移植。有理根は有理根定理
  で全列挙、開窓内判定は **Sturm 厳密判定** (p/q ∈ 開窓 ⟺ I20 :=
  Im((t+i)^20) が (p/q, 10^6) に根 0 個 かつ I21 := Im((t+i)^21) が
  根 ≥1。I20/I21 は bracket 上方に有理根なし。I20 の有理根 {0, ±1} は
  すべて窓の下、I21 は有理根なし)。
- 開窓内根は squarefree 化 + Sturm 二分で分離、根個数は
  sturmCount(sq, T0HI, T2LO) === k で検証。符号は根で区切られた
  各部分区間の有理 probe 点での exact 符号評価。
- **境界根 (窓端 t0/t2 ちょうど) は gcd 共因子で判定**
  (K2697 で確立した手法を踏襲)。t0 は I20 の bracket 内唯一根、
  t2 は I21 の bracket 内唯一根。
- **交差の精密化 (refine10m.js)**: 条件付き 6 本の開窓内交差を
  signAt (BigInt exact) の二分で 1e-15 bracket に精密化。
  既知 3 本は prescan float と 1e-12 一致 (+g4+f8 は 1e-15 桁で
  ~2.5e-15 修正)。
- 有限突合: B≤40 の開窓内 spot を Sturm 厳密列挙 (**156 個、
  prescan b40 の spot 集合と完全一致**)、364 形式 × 156 spot =
  **56,784 個の exact ゲーム整数差符号が分類予測と全一致**。
  prescan always 26 形式 ⊆ always-below 320。prescan per-spot
  below 個数 ≤ 全称 below-somewhere 個数 (違反 0)。
- 決定性: formscan・refine とも 2 回実行で byte 一致
  (timestamp 除く)。

## 帰結と限界

- **条件付き全称**: below-値がすべて support≤2・係数 {±1,±2} の
  原子線形形式で書けるなら (below-set 完全性、別課題)、任意の
  有理 spot の below-set は {always-below 320} ∪ {6 条件付き
  (t > 各交差)} の部分集合で、値はすべて相異なる。
- **rank の値 (27..30, B≤40 観測) と below-set 完全性は
  [COMPUTED]** のまま。全称化 (certify) には達成可能性の一般論が
  必要。ep− は条件付き形式 6 本 (ep+ の 2 本より多い) で、
  高 t 側 spot では below-set が最大 6 形式ずつ広がる。
- 新規 3 本 (+2f10, +21, +f10+g10) の達成可能性: B≤40 では
  不成立 (全 156 spot の below-set に不在)。大 B での達成は未調査。
- 実装は機械検証 (BigInt exact) だが、実装バグの可能性は通常の
  機械証明と同様に完全には排除されない。56,784 exact 突合・
  prescan float 照合・決定性で多重確認。

## 根拠

- `research/experiments/s10epminus-formscan-0630z-20261220/`
  (formscan10m.js + refine10m.js + outputs/*.json + README +
  MANIFEST)。
- 照合元: `research/experiments/s10epminus-prescan-0500z…`
  (ep− prescan b40: always 26 形式・条件付き 3 形式・156 spot
  集合)。
