---
id: K2706
title: "定理 S8-FORMSCAN (s=8 両窓全 264 候補形式の box_q0 符号構造) [PROVED]: k-ladder 最下段 k=5 (s=8、NA=11、264 形式) の両窓 (ep−: t ∈ (cot(π/16), cot(π/17))、box_q0 = +g2+g10、ep+: t ∈ (cot(π/15), cot(π/16))、box_q0 = +f10+g10 = 2Im(z^10)/(1+t²)^5、ともに K2685 定理 QG) において、全 264 原子線形候補形式 (単原子 ±1/±2 44 + 2 原子 ±1±1 220) の差 h = form − box_q0 (P_h = (1+t²)^5·h ∈ Z[t], deg ≤ 10, B^10·P_h(A/B) === ゲーム整数差・固定スケール) の開窓上符号構造を全称確定: ep− は always-below 231 / never-below 29 / conditional-1 ちょうど 3 / identical-to-box 1、ep+ は always-below 225 / never-below 37 / conditional-1 ちょうど 1 / identical-to-box 1。ep− の 3 条件付き (+2f8 ∈ (5173368361048, 5173368361051)·10⁻¹²、+g4+f6 ∈ (5174450414007, 5174450414009)·10⁻¹²、+f8+1 ∈ (5235481030174, 5235481030177)·10⁻¹²) はすべて高 t 側 below で、後者 2 本は K2693 達成条件付き candA/crossF の 1e-15 bracket を包含。ep+ の唯一の条件付きは +f6+f8 ∈ (4713122332701, 4713122332704)·10⁻¹² (高 t 側 below、新規・既存 k-ladder に平行なし)。**GEN-2GS 予想 (K2705 次の接続) の ep+ 半分は s=8 で反証**: +2g8 は ep+ 開窓内で box_q0 と一度も交差せず never-below (+2g8 − box ≥ +4.8·10⁻²) ⟹ 「偶数 s の ep+ 窓で +2·g_s が条件付き」は一般には偽 (支持は s=10/12 のみ、残存形は s ≥ 10 への制限)。ep− 半分 (+2·f_s 高 t 側条件付き) は s=8 で支持され 3/3 (s=8/10/12)。**K2704 の反証可能予言は s=8 両窓で完全的中**: m16 = t⁴−4t³−6t²+4t+1 (cot(π/16) の minpoly、little-endian [1,4,−6,−4,1]) 整除 8 形式 = GEN-K-ATT0 の 9 形式縮退族 − 各窓 box (missing 0・extras 0、atT0/atT2 根計数とも 8/8 一致)、at-cot(π/15)・at-cot(π/17) 縮退は 0 形式 — 縮退の K2704 点 cot(π/(2s)) = cot(π/16) への集中が s=8 でも成立 (s=8/10/12 両窓 6/6)。全 263×2 形式とも開窓内有理根なし ⟹ box_q0 と有理 spot で同値になる形式は存在せず、below-somewhere 234 (ep−)・226 (ep+) 形式の全ペア 27,261 + 25,425 が開窓内有理一致 0 ⟹ below-set 内の値はすべて相異なる。検証: B≤40 spot 166 (ep−)・150 (ep+) が K2693/K2694 enum と完全一致、264×166 = 43,824・264×150 = 39,600 個の exact ゲーム整数差符号が分類予測と全一致、K2693 always 15 + 条件付き 2 本・K2694 always 11 (正規名 +g6−g10・+f10−g10 を含む) の prescan 照合 PASS、決定性 2 回 byte 一致 (timestamp 除く)。派生: +2f8 (ep−)・+f6+f8 (ep+) は K2693/K2694 の達成 below-set に現れない ⟹ 未達成 (ep+ の達成 below-set は always 11 + box で完結、K2694 R12-UNIV rank 12 一定の基礎付け)"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s8-special
- rational-spot
- irrationality
- rational-root-theorem
- sturm-count
- window-degenerate-endpoint
- universal-scan
relations:
- type: extends
  target: K2697
  note: S10-EP+-FORMSCAN の k-ladder 下方向 (k=6 → k=5) 拡張。ep+ 窓の比較: +2·g_s 族は s=10 (+2g10)・s=12 (+2g12) で条件付きだが s=8 では never-below (GEN-2GS ep+ 半分の反例)。代わりに s=8 固有の +f6+f8 が条件付き (高 t 側)
- type: extends
  target: K2698
  note: S10-EP--FORMSCAN の s=8 版 (ep− 窓)。条件付き 3 本すべて高 t 側 below は s=10 (6 本)・s=12 (5 本) ep− と同型。+2f8 で GEN-2GS ep− 半分の s=8 支持、+f8+1 は s=10 の +f10+1 と平行 (+f_s+1 族)
- type: depends_on
  target: K2685
  note: 定理 QG (全偶数 s で [PROVED]) により両窓の box_q0 (ep−: +g2+g10、ep+: +f10+g10) を pin
- type: depends_on
  target: K2701
  note: 一般 k 座標-原子同一性により 264 形式宇宙 (support≤2・係数 {±1,±2}) が有限で完備な候補集合であることが保証される
- type: depends_on
  target: K2693
  note: ep− prescan (S8-PRESCAN/R11) の達成 always 15 形式・条件付き 2 本 (candA=+g4+f6・crossF=+f8+1 の 1e-15 bracket)・166 spot enum を入力として使用。本項はその 264 形式全称化
- type: depends_on
  target: K2694
  note: ep+ prescan (R12-UNIV) の達成 always 11 形式 (spot 不変)・150 spot enum を入力として使用。K2694 の表記 g6−g10/f10−g10 は本項の正規名 +g6−g10/+f10−g10 と同一形式
- type: confirms
  target: K2704
  note: GEN-K-ATT0 の s=8 両窓予言 (m16div 8 形式 = 9 形式縮退族 − 各窓 box) が完全的中 (missing 0・extras 0)。at-cot(π/15)・at-cot(π/17) 縮退 0 も K2704 点 (cot(π/(2s))) への縮退集中を支持。s=8/10/12 両窓 6/6 で K2704 予言は一度も外れていない
artifacts:
- path: research/experiments/s8-formscan-0730z-20261220/formscan8m.js
  role: verification-script
  note: ep− (K2693 窓) 264 形式の符号構造全称確定 (Sturm 二分 10^12 scale・有理根定理・gcd 共因子境界根判定・pairwise 有理一致・166 spot 突合・prescan 照合・K2704 予言照合・startup 検査)
- path: research/experiments/s8-formscan-0730z-20261220/formscan8p.js
  role: verification-script
  note: ep+ (K2694 窓) 版。GEN-2GS ep+ 予想の +2g8 テスト (結果: never-below = 反証) を crossChecks に記録
- path: research/experiments/s8-formscan-0730z-20261220/outputs/formout8m.json
  role: verification-output
  note: allOK true・分類 231/29/3/1・m16div 8 = K2704 予言どおり・at-t2 (cot(π/17)) 0・pairwise 27,261 対有理一致 0・166 spot × 264 = 43,824 一致・prescan 照合 PASS (always 15 ⊆ 231・条件付き 2 本整合)・決定性 2 回 byte 一致
- path: research/experiments/s8-formscan-0730z-20261220/outputs/formout8p.json
  role: verification-output
  note: allOK true・分類 225/37/1/1・m16div 8 = K2704 予言どおり・at-t0 (cot(π/15)) 0・pairwise 25,425 対有理一致 0・150 spot × 264 = 39,600 一致・prescan 照合 PASS・gen2gs crossCheck に +2g8 never-below (反証) 記録・決定性 2 回 byte 一致
- path: research/experiments/s8-formscan-0730z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s8-formscan-0730z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s8-formscan-0730z.md
  role: session-log
---

# 定理 S8-FORMSCAN (s=8 両窓全 264 候補形式の box_q0 符号構造) [PROVED]

## 主張の範囲

s = 8 (k = 5、NA = 11)。両窓: ep− は t ∈ (cot(π/16), cot(π/17))、
ep+ は t ∈ (cot(π/15), cot(π/16))。全 264 原子線形候補形式
(K2701 の有限形式宇宙、原子 {f2,g2,f4,g4,f6,g6,f8,g8,f10,g10,1})
に対する**機械的全称確定**。box_q0 は K2685 (定理 QG) から
(ep−: +g2+g10、ep+: +f10+g10)。証明手段は Sturm の厳密根計数 +
BigInt exact 多項式演算で、有限個 (264×2 窓) の多項式に対する
全称命題として完全。

## 結果

### ep− 窓 (K2693 窓)

1. **分類**: always-below 231 / never-below 29 / conditional-1 3 /
   identical-to-box 1 (+g2+g10 自身)。3 条件付きはすべて
   **below ⟺ t > t_cross (高 t 側 below)**:
   - +2f8 ∈ (5173368361048, 5173368361051)·10⁻¹² (新規、
     GEN-2GS ep− 半分 +2·f_s 族の s=8 支持観測)
   - +g4+f6 ∈ (5174450414007, 5174450414009)·10⁻¹²
     (K2693 candA の 1e-15 bracket を包含)
   - +f8+1 ∈ (5235481030174, 5235481030177)·10⁻¹²
     (K2693 crossF の 1e-15 bracket を包含)
   交差はすべて無理点 (開窓内有理根なし)。
2. **K2704 予言の完全的中**: at-t0 (= cot(π/16)、LEFT 端点、
   minpoly m16 = t⁴−4t³−6t²+4t+1) で box と同値になる形式は
   ちょうど 8: −f2+g2, −f2+g6, −f2+f10, +g2+f6, +f6+g6, +f6+f10,
   +g6+g10, +f10+g10 = 9 形式縮退族 − ep− box (+g2+g10)。
   missing 0・extras 0。**at-t2 (cot(π/17)) では 0 形式**。
3. **有理一致排除 (全称)**: 全 263 形式とも開窓内有理根なし ⟹
   box_q0 と有理 spot で同値になる形式は存在しない。
   below-somewhere 234 形式の全 27,261 ペアが開窓内有理一致 0 ⟹
   below-set 内の値はすべて相異なる。
4. **有限突合 (exact)**: B≤40 spot 166 個 (K2693 enum と完全一致)
   × 264 = 43,824 個の exact ゲーム整数差符号が分類予測と全一致。
   prescan always 15 ⊆ always-below 231、prescan 条件付き
   {+g4+f6, +f8+1} は universal scan でも条件付き (高 t 側) で整合。

### ep+ 窓 (K2694 窓)

1. **分類**: always-below 225 / never-below 37 / conditional-1 1 /
   identical-to-box 1 (+f10+g10 自身)。**263 形式中ちょうど 1 本だけ
   が box_q0 と開窓内で交差**: +f6+f8 ∈ (4713122332701,
   4713122332704)·10⁻¹²、below ⟺ t > cross (高 t 側 below)。
   新規で、既存 k-ladder (s=10 ep+ の +2g10/−f2+g8、s=12 ep+ の
   +2g12) に平行なし (s=12 では +f10+f12 が K2704 縮退族に属して
   always-below、s=10 では +f8+f10 は条件付きでない)。
   交差は無理点。
2. **K2704 予言の完全的中**: at-t2 (= cot(π/16)、RIGHT 端点) で
   box と同値になる形式はちょうど 8: −f2+g2, −f2+g6, −f2+f10,
   +g2+f6, +g2+g10, +f6+g6, +f6+f10, +g6+g10 = 9 形式縮退族 −
   ep+ box (+f10+g10)。missing 0・extras 0。**at-t0 (cot(π/15))
   では 0 形式**。s=8 両窓で縮退は K2704 点 cot(π/(2s)) =
   cot(π/16) にちょうど 8 形式集中し、他端に存在しない
   (s=8/10/12 両窓 6/6)。
3. **有理一致排除 (全称)**: 全 263 形式とも開窓内有理根なし。
   below-somewhere 226 形式の全 25,425 ペアが開窓内有理一致 0。
4. **有限突合 (exact)**: B≤40 spot 150 個 (K2694 enum と完全一致)
   × 264 = 39,600 個の exact ゲーム整数差符号が分類予測と全一致。
   prescan always 11 (K2694、正規名 +g6−g10・+f10−g10 を含む) ⊆
   always-below 225、prescan 条件付き候補 0 本と整合。

## GEN-2GS 反証 (本項の新規知見)

K2705「次の接続」の GEN-2GS 予想 (偶数 s の ep+ 窓で +2·g_s が
条件付き・低 t 側 below、ep− 窓で +2·f_s が条件付き・高 t 側 below)
は s=8 で**半分が反証**された:

- **ep+ 半分: 反証**。+2g8 は ep+ 開窓 (4.7046, 5.0273) で
  box_q0 と一度も交差しない (never-below。独立 float 検証でも
  +2g8 − box ≥ +4.8·10⁻² が全窓で成立)。+2·g_s 族の条件付き交差は
  s=10 (+2g10) と s=12 (+2g12) でのみ観測され、一般偶数 s の主張は
  偽。残存形は「s ≥ 10 で条件付き」への制限 (未証明)。
- **ep− 半分: s=8 で支持** (+2f8 条件付き・高 t 側 below)。
  s=8/10/12 で 3/3 支持 (こちらは引き続き一般化候補)。

反証は 264 形式宇宙内の機械検証済み全称観測 (形式宇宙の完備性は
K2701 による)。s=8 ep+ の実際の条件付きは +f6+f8 (+f_{s−2}+f_s)
で、k-ladder 最下段固有。s=8 が例外的な理由 (次数低下・縮退族の
吸収構造) は未解明で次課題。

## 帰結 (条件付き全称)

below-値がすべて support≤2 原子線形形式で書けるなら (K2701):

- ep− 窓の任意の有理 spot の below-set は {always-below 231} ∪
  {+2f8, +g4+f6, +f8+1 (t > 各 t_cross)} の部分集合で値は相異なる。
  達成 below-set はさらに K2693 の always 15 + candA/crossF + box
  に制限される (+2f8 は未達成)。
- ep+ 窓の任意の有理 spot の below-set は {always-below 225} ∪
  {+f6+f8 (t > 4.713122332704…)} の部分集合で値は相異なる。
  達成 below-set は always 11 + box で完結 (+f6+f8 は未達成、
  K2694 R12-UNIV の rank 12 一定の基礎付け)。

## 限界

- 264 形式宇宙内での全称。support ≥ 3、|係数| ≥ 3 は別途。
- 達成 (achieved) 概念への依存は prescan 照合のみ。formscan 自体は
  264 形式×2 窓の代数的全称。
- cot(π/15)・cot(π/17) の最小多項式の既約性は主張せず、
  at-cot(π/15) (ep+ の t0)・at-cot(π/17) (ep− の t2) には整除要件を
  課していない (nT0/nT2 = 0 は gcd 共因子判定に基づく観測)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 次の接続

- GEN-2GS ep− 半分 (+2·f_s) の一般偶数 s 証明 (3/3 支持)。
- GEN-2GS ep+ 残存形「s ≥ 10」の s=14 での反証可能テスト。
- s=8 ep+ 固有の +f6+f8 交差の機構解明 (k-ladder 最下段だけ
  +f_{s−2}+f_s が交差する理由)。
- K2704 の s=14 予言 (m28div 8 形式) は s=14 formscan で反証可能
  テストになる。
