---
id: K2705
title: "定理 S12-EP+-FORMSCAN (s=12 ep+ 全 480 候補形式の box_q0 符号構造) [PROVED]: s=12 ep+ (φ ∈ (π/24, π/23)) において box_q0 = +f14+g14 (K2685 定理 QG、prescan K2702) と全 480 原子線形候補形式 (単原子 ±1/±2 60 + 2 原子 ±1±1 420) の差 h = form − box_q0 (P_h = (1+t²)^7·h ∈ Z[t], deg ≤ 14, B^14·P_h(A/B) === ゲーム整数差・固定スケール) の開窓 (cot(π/23), cot(π/24)) 上の符号構造を全称確定: always-below 420 / never-below 58 / conditional-1 ちょうど 1 / identical-to-box 1 (box 自身)。すなわち 479 形式中**ちょうど 1 つだけ**が box_q0 と開窓内で交差: **+2g12、cross ∈ (7361541009022, 7361541009025)·10⁻¹²、below ⟺ t < cross (低 t 側 below)** (ep− の条件付き 5 本がすべて高 t 側だったのと対照的)。交差は無理点 (開窓内有理根なし)。s=10 ep+ の条件付き +2g10 (低 t 側) と平行的 (**+2·g_s 族**: s=10 → +2g10、s=12 → +2g12; 一般偶数 s 予想 GEN-2GS 候補、未証明)。s=10 ep+ の第 2 条件付き −f2+g8 (高 t 側) の s=12 対応候補 −f2+g10 は K2704 縮退族に属して always-below (開窓内交差なし) — k-ladder のここだけ破綻 (縮退族参加による吸収)。**K2704 の反証可能予言が完全的中**: at-t2 (= cot(π/24)、RIGHT 端点) の m24 整除 8 形式は GEN-K-ATT0 の 9 形式縮退族 − ep+ box (+f14+g14) = {−f2+g2, −f2+g10, −f2+f14, +g2+f10, +g2+g14, +f10+g10, +f10+f14, +g10+g14} にちょうど一致 (missing 0・extras 0、atT2Forms も同一の 8)。**at-t0 (= cot(π/23)) 縮退は 0 形式** (全形式 nT0 = 0)。すなわち s=12 両窓で、K2704 点 cot(π/(2s)) = cot(π/24) にちょうど 8 形式が縮退し、他端 (cot(π/23), cot(π/25)) には 1 つも縮退しない (縮退の K2704 点集中)。全 479 形式が開窓内有理根を持たない ⟹ どの形式も box_q0 と有理 spot で同値にならない。below-somewhere 421 形式の全 C(421,2) = 88,410 ペアが開窓内有理一致 0 ⟹ どの 2 形式も有理 spot で同値にならず below-set の値はすべて相異なる。検証: B≤40 の 158 spot (Sturm 厳密列挙、Re((A+Bi)^12) < 0 が ep+ 条件) × 480 形式 = 75,840 個の exact ゲーム整数差符号が分類予測と全一致、prescan always 37 形式 ⊆ always-below 420、prescan 条件付き候補 0 本と整合、決定性 2 回 byte 一致 (timestamp 除く)。派生: +2g12 は未達成 (prescan の B≤20 spot は交差の両側にあるため、達成形式なら prescan 条件付き候補に出ていたはず) ⟹ ep+ の達成 below-set の全称構造は always 37 + box で完結し、prescan rank 38 一定 (K2702) が基礎付けられる。rank の全称化 (order invariance・selection structure) は certify として別課題 (別 claim 進行中)"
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
  target: K2697
  note: S10-EP+-FORMSCAN の s=12 (k=7) 版。手法は同一で、形式宇宙 364 → 480、条件付き 2 → 1 (+2g10 → +2g12 の平行、−f2+g8 は s=12 では縮退族に吸収され消滅)
- type: extends
  target: K2703
  note: S12-EP--FORMSCAN の姉妹実験 (同一 480 形式宇宙、窓を反転)。m24 整除整合の対応づけが t0 → t2 に交換 (ep+ 窓では cot(π/24) が右端点)
- type: depends_on
  target: K2702
  note: prescan (S12-PRESCAN) の ep+ box_q0 pin (+f14+g14)・達成 93 形式・always 37・条件付き候補 0 本を入力として使用。本項はその全称化 (480 形式宇宙)
- type: depends_on
  target: K2685
  note: 定理 QG (全偶数 s で [PROVED]) により ep+ の box_q0 = +f14+g14 を pin
- type: depends_on
  target: K2701
  note: 一般 k 座標-原子同一性により 480 形式宇宙 (support≤2・係数 {±1,±2}) が有限で完備な候補集合であることが保証される
- type: confirms
  target: K2704
  note: GEN-K-ATT0 の s=12 ep+ 予言 (m24div 8 形式 = 9 形式縮退族 − ep+ box) が完全的中 (missing 0・extras 0)。K2704 出版後初めて実行した pre-registered な反証可能テスト。at-t0 (cot(π/23)) 縮退 0 も K2704 点 (cot(π/(2s))) への縮退集中を支持
artifacts:
- path: research/experiments/s12-epplus-formscan-0730z-20261220/formscan12p.js
  role: verification-script
  note: 480 形式の符号構造全称確定 (Sturm 二分 10^12 scale・有理根定理・gcd 共因子境界根判定・pairwise 有理一致・158 spot 突合・prescan 照合・K2704 予言照合・startup 検査)。m24 は little-endian [1,8,2,−8,1] (t2 = cot(π/24) の minpoly、ep+ 窓の右端点)
- path: research/experiments/s12-epplus-formscan-0730z-20261220/outputs/formscan12p.json
  role: verification-output
  note: allOK true・分類 420/58/1/1・m24div 8 = K2704 予言どおり (at-t2 根計数と 8/8 一致)・atT0 0・pairwise 88,410 対有理一致 0・158 spot × 480 形式 = 75,840 一致・prescan 照合 PASS・K2704 予言照合 PASS (predictedAllPresent true・extras 0)・決定性 2 回 byte 一致 (timestamp 除く)
- path: research/experiments/s12-epplus-formscan-0730z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s12-epplus-formscan-0730z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s12-epplus-formscan-0730z.md
  role: session-log
---

# 定理 S12-EP+-FORMSCAN (s=12 ep+ 全 480 候補形式の box_q0 符号構造) [PROVED]

## 主張の範囲

s = 12 (k = 7)。ep+ 窓 t ∈ (cot(π/23), cot(π/24))。全 480 原子線形
候補形式 (K2701 の有限形式宇宙) に対する**機械的全称確定**。
box_q0 = +f14+g14 は K2685 (定理 QG) から。証明手段は Sturm の厳密
根計数 + BigInt exact 多項式演算で、有限個 (480) の多項式に対する
全称命題として完全。

## 結果

1. **分類**: always-below 420 / never-below 58 / conditional-1 1 /
   identical-to-box 1 (+f14+g14 自身)。
   **479 形式中ちょうど 1 本だけが box_q0 と開窓内で交差**:
   - +2g12 ∈ (7361541009022, 7361541009025)·10⁻¹²、
     **below ⟺ t < cross (低 t 側 below)**
   ep− (K2703) の条件付き 5 本がすべて高 t 側 below だったのと対照的。
   交差は無理点 (+2g12 の reduced poly の有理根は窓外)。
   s=10 ep+ (K2697) の +2g10 (低 t 側) と平行的 (**+2·g_s 族**)。
   s=10 の第 2 条件付き −f2+g8 (高 t 側) の s=12 対応 −f2+g10 は
   K2704 縮退族に属し always-below (開窓内交差なし)。
2. **K2704 予言の完全的中 (pre-registered 反証可能テスト)**:
   at-t2 (= cot(π/24)、RIGHT 端点、minpoly m24 = t⁴−8t³+2t²+8t+1)
   で box と同値になる形式はちょうど 8:
   -f2+g2, -f2+g10, -f2+f14, +g2+f10, +g2+g14, +f10+g10, +f10+f14,
   +g10+g14 = GEN-K-ATT0 の 9 形式縮退族 − ep+ box (+f14+g14)。
   missing 0・extras 0 (K2704 が予言しなかった追加縮退形式もなし)。
   **at-t0 (= cot(π/23)) では 0 形式** (全形式 nT0 = 0)。
   K2703 (ep−: at-cot(π/24) 8 形式・at-cot(π/25) 0) と合わせ、
   s=12 両窓で縮退は K2704 点 cot(π/(2s)) = cot(π/24) にちょうど 8
   形式集中し、他端には存在しない。
3. **有理一致排除 (全称)**: 全 479 形式とも開窓内有理根なし ⟹
   box_q0 と有理 spot で同値になる形式は存在しない。
   below-somewhere 421 形式の全 88,410 ペアが開窓内有理一致 0 ⟹
   below-set 内の値はすべて相異なる。
4. **有限突合 (exact)**: B≤40 spot を Sturm 厳密列挙 (158 個、
   Re((A+Bi)^12) < 0 が ep+ 条件)、480 × 158 = 75,840 個の exact
   ゲーム整数差符号が分類予測と全一致。prescan always 37 ⊆
   always-below 420。決定性 2 回 byte 一致 (timestamp 除く)。
5. **派生**: +2g12 は未達成 (prescan の B≤20 spot は交差の両側に
   あるため、達成形式なら prescan 条件付き候補に出ていたはず) ⟹
   ep+ の達成 below-set は always 37 + box で完結、prescan rank 38
   一定 (K2702) の基礎付け。

## 帰結 (条件付き全称)

below-値がすべて support≤2 原子線形形式で書けるなら (K2701)、
ep+ 窓の任意の有理 spot の below-set は {always-below 420} ∪
{+2g12 (t < 7.3615410090…)} の部分集合で値は相異なる。
達成 below-set はさらに always 37 + box に制限される。

## 限界

- 480 形式宇宙内での全称。cot(π/23) の最小多項式 (次数 11) の
  既約性は主張せず、at-t0 には整除要件を課していない (nT0 = 0 は
  gcd 共因子判定に基づく観測)。
- rank の全称化 (order invariance・selection structure) は certify
  として別課題 (別 claim 進行中、本項と無関係)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 次の接続

- **GEN-2GS 予想 (未証明)**: 偶数 s の ep+ 窓で +2·g_s が条件付き
  (低 t 側 below)、ep− 窓で +2·f_s が条件付き (高 t 側 below)。
  s=10, 12 の 4 観測で支持。s=8 (K2693/K2694)・s=14 で反証可能。
- K2704 の s=14 ep− 予言 (m28div 8 形式) は s=14 formscan で
  反証可能テストになる。
