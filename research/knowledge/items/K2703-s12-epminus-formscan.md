---
id: K2703
title: "定理 S12-EP--FORMSCAN (s=12 ep- 全 480 候補形式の box_q0 符号構造) [PROVED]: s=12 ep- (φ ∈ (π/25, π/24)) において box_q0 = +g2+g14 (K2685 定理 QG) と全 480 原子線形候補形式 (単原子 ±1/±2 60 + 2 原子 ±1±1 420) の差 h = form − box_q0 (P_h = (1+t²)^7·h ∈ Z[t], deg ≤ 14, B^14·P_h(A/B) === ゲーム整数差・固定スケール) の開窓 (cot(π/24), cot(π/25)) 上の符号構造を全称確定: always-below 424 / never-below 50 / conditional-1 ちょうど 5 / identical-to-box 1 (box 自身)。すなわち 479 形式中ちょうど 5 つだけが box_q0 と開窓内で交差し、**すべて below ⟺ t > t_cross (高 t 側 below)** で、交差点は窓内で t0 < 7.697445311… (+2f12) < 7.742758718… (+f12+1) < 7.853627024… (+f12+g12) < 7.864458960… (+21) < 7.889503903… (+g4+f10) < t2 の順 (すべて無理点、1e-12 bracket は本文参照)。うち既知 (K2702 prescan 条件付き) は +f12+1 ∈ (7742758718020, 7742758718022)·10⁻¹² と +g4+f10 ∈ (7889503902908, 7889503902911)·10⁻¹² の 2 本 (prescan rankByT 格子区間 (7.7368, 7.7692) / (7.8889, 7.9091) を精密化)。**新発見 3 本は +2f12 ∈ (7697445311083, 7697445311086)·10⁻¹²、+21 ∈ (7864458959652, 7864458959654)·10⁻¹²、+f12+g12 ∈ (7853627024018, 7853627024021)·10⁻¹²** で、s=10 ep− の新規条件付き (+2f10, +21, +f10+g10) と指数を 2 つずらした完全平行 (k-ladder)、達成 93 形式 (K2702) に現れない (未達成)。境界縮退 (m24 | P_h、根は t0 = cot(π/24) ちょうど、m24 = t⁴−8t³+2t²+8t+1) は 8 形式 (-f2+g2, -f2+g10, -f2+f14, +g2+f10, +f10+g10, +f10+f14, +g10+g14, +f14+g14; always-below 7 / never-below 1 (+g10+g14) / conditional 0)、at-t2 縮退は 0 形式 (右端 = cot(π/25) は全形式無交差)。この 8 形式族は一般 k で三角恒等式により証明済み (K2704: s=10 の m4div 8 形式と指数 {2k−4, 2k} を共有する同一族)。全 479 形式が開窓内有理根を持たない (有理根を持つ 357 形式もすべて窓外) ⟹ どの形式も box_q0 と有理 spot で同値にならない。below-somewhere 429 形式の全 91,806 ペアが開窓内有理一致 0 ⟹ どの 2 形式も有理 spot で同値にならず below-set の値はすべて相異なる (条件付き 5 本の交差点も +g4+f10 × +f12+g12 の deg 3 共通因子を検査して窓内共有根 0、5 点すべて相異なる)。検証: B≤40 の 156 spot (Sturm 厳密列挙) × 480 形式 = 74,880 個の exact ゲーム整数差符号が分類予測と全一致、prescan always 40 形式 ⊆ always-below 424、決定性 2 回 byte 一致。実装バグ 2 件を発見・修正 (m24 little-endian 逆順格納、prescan 条件付き照合の格子中点 vs 区間; s=10 の m4 は回文多項式のため K2697/K2698 は無影響)。帰結 (条件付き全称): below-値がすべて support≤2 原子線形形式で書けるなら、任意の有理 spot の below-set は {always-below 424} ∪ {5 条件付き (t > 各交差)} の部分集合で値は相異なる。rank の値 (41..43, B≤20 観測) と below-set 完全性 (達成可能性) は引き続き [COMPUTED] (certify は別課題)"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s12-special
- rational-spot
- irrationality
- rational-root-theorem
- sturm-count
- window-degenerate-endpoint
- universal-scan
relations:
- type: extends
  target: K2698
  note: S10-EP--FORMSCAN の s=12 (k=7) 版。手法 (Sturm 厳密窓内判定・gcd 共因子境界根判定・pairwise 有理一致排除・B≤40 spot 突合) は同一で、形式宇宙 364 → 480、m4 → m24 (cot(π/24) の最小多項式)、条件付き 6 → 5、新規条件付きも (+2f10, +21, +f10+g10) → (+2f12, +21, +f12+g12) と指数 +2 の平行
- type: depends_on
  target: K2702
  note: prescan (S12-PRESCAN) の box_q0 pin (+g2+g14)・達成 93 形式・always 40・条件付き 2 本 (+f12+1, +g4+f10)・rankByT 格子区間を入力として使用。本項はその全称化 (480 形式宇宙) で、条件付き bracket を格子区間から 1e-12 に精密化
- type: depends_on
  target: K2685
  note: 定理 QG (全偶数 s で [PROVED]) により ep− の box_q0 = +g2+g14 = 2·Im(z²)+2·Im(z^{14}) を pin
- type: depends_on
  target: K2701
  note: 一般 k 座標-原子同一性 (u/v 座標 multiset = 符号付き 2(2k+1) 原子) により 480 形式宇宙 (support≤2・係数 {±1,±2}) が有限で完備な候補集合であることが保証される
- type: related
  target: K2704
  note: m24div 8 形式族は K2704 (一般 k at-t0 縮退族の三角恒等式証明) の k=7 インスタンス。s=10 の m4div 8 形式 (K2697/K2698) と指数 {2k−4, 2k} を共有
artifacts:
- path: research/experiments/s12-epminus-formscan-0730z-20261220/formscan12m.js
  role: verification-script
  note: 480 形式の符号構造全称確定 (Sturm 二分 10^12 scale・有理根定理・gcd 共因子境界根判定・pairwise 有理一致・156 spot 突合・prescan 照合・startup 検査)。m24 は little-endian [1,8,2,−8,1]
- path: research/experiments/s12-epminus-formscan-0730z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (K2702 kit と verbatim)
- path: research/experiments/s12-epminus-formscan-0730z-20261220/outputs/formscan12m.json
  role: verification-output
  note: allOK true・分類 424/50/5/1・m24div 8 (at-t0 根計数と 8/8 一致)・atT2 0・pairwise 91,806 対有理一致 0・156 spot × 480 形式 = 74,880 一致・prescan 照合 PASS・決定性 2 回 byte 一致 (timestamp 除く)
- path: research/experiments/s12-epminus-formscan-0730z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s12-epminus-formscan-0730z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s12-epminus-formscan-0730z.md
  role: session-log
---

# 定理 S12-EP--FORMSCAN (s=12 ep- 全 480 候補形式の box_q0 符号構造) [PROVED]

## 主張の範囲

s = 12 (k = 7)。ep− 窓 t ∈ (cot(π/24), cot(π/25))。全 480 原子線形
候補形式 (K2701 の有限形式宇宙: 15 原子、support≤2、係数 {±1,±2}) に
対する**機械的全称確定**。box_q0 = +g2+g14 は K2685 (定理 QG) から。
証明手段は Sturm の厳密根計数 + BigInt exact 多項式演算で、
有限個 (480) の多項式に対する全称命題として完全。

## 結果

1. **分類**: always-below 424 / never-below 50 / conditional-1 5 /
   identical-to-box 1。**479 形式中ちょうど 5 本だけが box_q0 と
   開窓内で交差、すべて高 t 側 below**:
   - +2f12 ∈ (7697445311083, 7697445311086)·10⁻¹² (新)
   - +f12+1 ∈ (7742758718020, 7742758718022)·10⁻¹² (prescan 既知)
   - +f12+g12 ∈ (7853627024018, 7853627024021)·10⁻¹² (新)
   - +21 ∈ (7864458959652, 7864458959654)·10⁻¹² (新)
   - +g4+f10 ∈ (7889503902908, 7889503902911)·10⁻¹² (prescan 既知)
   新規 3 本は達成 93 形式 (K2702) に非現出 (未達成)。
2. **境界縮退**: m24 | P_h は 8 形式 (always 7 / never 1 (+g10+g14))、
   at-t2 は 0 形式。8 形式族は K2704 の一般 k 族の k=7 例で、
   s=10 の m4div 8 形式と指数 {2k−4, 2k} を共有する同一構造。
3. **有理一致排除**: 全形式とも開窓内有理根なし。below-somewhere
   429 形式 91,806 ペアの開窓内有理一致 0。5 交点は相異なる
   (+g4+f10 × +f12+g12 の deg 3 共通因子は窓内根なし)。
4. **検証**: 156 spot (B≤40, Sturm 厳密列挙) × 480 形式 =
   74,880 exact 符号一致。prescan always 40 ⊆ always-below 424。
   条件付き bracket は prescan 格子区間に含まれ位相一致。
   決定性 2 回 byte 一致。

## 実装バグ (発見・修正・影響評価)

1. **m24 little-endian 逆順**: 初回実装は m24 を [1,−8,2,8,1] (これは
   t⁴+8t³+2t²−8t+1 = 相互多項式) と格納し、7 形式が
   「at-t0 根 1 本 vs m24div=false」の不整合で未分類になった。
   exact 有理点評価 (t0 enclosure 内外で符号反転) と gcd(P, m24fix)
   の次数 4 判定で逆順と確定、[1,8,2,−8,1] に修正。
   **s=10 の m4 = [1,−4,−14,−4,1] は回文 (palindromic) のため
   逆順でも同一多項式** ⟹ K2697/K2698 の m4div 8 形式リストは
   正しく、既存成果への影響なし。
2. **prescan 条件付き照合**: K2702 の条件付き情報は rankByT 格子
   区間であり点推定ではない。「exact bracket ⊆ 格子区間 + 位相方向」
   に修正して PASS。

## 帰結 (条件付き全称)

below-値がすべて support≤2 形式で書けるなら (K2701 系の完全性は
別課題)、任意の有理 spot の below-set は
{always-below 424} ∪ {5 条件付き: t > 各交差} の部分集合で、
値はすべて相異なる。rank(t) = 41 + #{5 条件付き: t > cross} ∈
{41..46} が従う (B≤20 観測は 41/42/43、達成集合の制約により
44..46 は未観測)。rank の全称化には達成可能性の一般論が必要
(certify は別課題)。

## 限界

- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
