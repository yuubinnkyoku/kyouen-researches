---
id: K8306
title: "CAPS クロス除数問題 m=4 行: d=2 側 L(10)=(10,1) は3例目の有限 v 位相転移 — v ∈ [2,5] で有限退出 e(v)=18,35,78,249、v ≥ 6 で永不退出 (定理EXITL10-P)、位相境界 v=6 は v*(a) 則と一致、臨界増大単調則は反証"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, phase-transition, never-exit, ladder-family, observation-revision]
relations:
  - extends K8287
  - extends K8292
  - extends K8295
  - extends K8296
  - extends K8297
  - extends K8298
  - extends K8299
  - extends K8300
  - extends K8301
  - extends K8303
  - extends K8305
artifacts:
  - research/experiments/caps-m4row-exitL10-20261231/README.md
  - research/experiments/caps-m4row-exitL10-20261231/scripts/verify_exitL10_phase.py
  - research/experiments/caps-m4row-exitL10-20261231/output/exitL10_verification.json
  - research/experiments/caps-m4row-exitL10-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal, 手証明 + 機械対照): 定理EXITL10-P — L(10)=(10,1) は
  t ≥ 4, w ≥ 4 (v := w−2 ≥ 2) で below-Φ(5) ⟺ 4 ≤ t ≤ e(v) (v ∈ [2,5])、
  **v ≥ 6 では below-Φ(5) が全 t ≥ 4 で成立 (退出なし・永不退出)**。
  **e(v) = 18, 35, 78, 249 (v = 2..5)**。3例目の有限 v 位相転移
  (L(8) K8303 v*=12、L(9) K8305 v*=8、L(10) v*=6) で、位相境界 v=6 は
  K8303 の観測則 v*(a) = 12, 8, 6, 6, 5, ... (a=10) と3例連続で一致。
  **臨界増大単調則の反証 (正直な観察改訂)**: 最終 e(v) 逐次比は
  L(8) 3.20、L(9) 8.76、L(10) 3.19 で単調増大せず — K8305 の
  「臨界増大の激化」観察は a の非単調関数に改訂。有限類の縮小は
  一貫 (L(8) 10個 → L(9) 6個 → L(10) 4個)。
  生閉形式は3基底レベル形状 V = 21+4C(N−4,t)+2(t−1)C(N−4,t−1)
  −2C(N−1,t)−(t−10)C(N−1,t−1)−2C(N−10,t)−(t−1)C(N−10,t−1)。
  有理 Pascal 形 V·D* = C(N−10,t−1)·NumL10+21·D*、
  D* = t(tv)(tv−1)..(tv−8)、NumL10 は t の11次式、**t¹¹ 係数
  A11(v) = 2v³(v+1)⁶−(v+1)⁹−v⁹ = 3v⁸−6v⁷−44v⁶−96v⁵−114v⁴−82v³−36v²−9v−1**
  (= K8303 一般ラダー主導係数補題の A_a(v), a=10)、A11(5) = −366821 < 0、
  A11(6) = +393065 > 0、Δ¹¹NumL10 = 11!·A11(v) (t 定数)。ハードコード
  閉形式表は独立構成子 build_NumL_a(10) と係数完全一致で相互検証。
  証明 (L(8)/L(9) と同一機械、4部、全機械検証): (a) 補題U10-up v ≥ 6 —
  d_k(v) := ΔᵏNumL10(4,v) > 0 for k=0..11 (支配和境界 nb ≤ 26 + grid
  v ≤ 2000) + Δ¹¹ = 11!A11 > 0 ⟹ 上昇帰納 ⟹ NumL10 増加・正 ⟹
  V ≥ 21 (below) ∀t ≥ 4 (永不退出)。(b) 補題U10-down v ∈ [2,5] —
  m(v) = 6 (v=2), 8 (v=3), 9 (v=4), 10 (v=5)、k > m で Δᵏ < 0 全称
  (下降帰納)、Δ^m 単調減少・先頭 −|A11|(11)_m t^{11−m} ⟹ 単一交叉、
  k < m 単峰 ⟹ 単一交叉 ⟹ NumL10 ≥ 0 ⟺ [4, e(v)] (per-v 支配和負尾部
  nbNum ≤ 265)。(c) 組立 — 符号移転鎖: R(t) = C(N−10,t−1)/D* は
  H10(t,v) = (tv−9)t⁹−(t+1)(t+2)⁹ ≥ 0 (t ≥ nbH ≤ 34、先頭 (v−1)t¹⁰) で
  非減少、基底 t₀(v) = max(e+1, nbH) で C > 20D* 直接検証 (v ≥ 4 では
  t₀ = e+1 ちょうど) ⟹ not below ∀t ≥ t₀、窓 [e+1, t₀) 直接走査 ⟹
  below ⟺ [4, e(v)]。(d) 主導構造 — A11(2) = −11·3⁶−2⁹ = −8531、
  A11(3) = −10·4⁶−3⁹ (閉形式、全称)、v⁹ 係数 0・v⁸ 係数 +3 (= a−7)。
  スコープ外: t=3、行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、
  d=1/d ≥ 3 側、L(11)+ の完全分類と v*(a) 全称値 (次標的、L(11) は
  v* = 6 予測で v*(a) の停滞を検証できる)、K8287 残課題①④、
  11×11 巨大探索。
evidence: |
  検証器 verify_exitL10_phase.py (標準ライブラリのみ、fail-closed、
  @gate 構成、0.9秒): G1 engine回帰+生3レベル形式一致 (t=4..35×w=4..24)
  4,032 / G2 補題P_L10 (ハードコード表==独立構成子 build_NumL_a(10) 係数
  完全一致 + Pascal恒等式 grid t=10..40×w=4..15 厳密整数 + t¹¹係数 =
  A11(v) 構造形 + Δ¹¹定数 = 11!·A11 + t⁰係数0) 816 / G3 U10-up (d_k恒等式
  grid v=2..40 + 支配和境界 nb≤26 + 直接grid v≤2000 + ステップ恒等式 +
  NumL10増加対照 v=6..40×t≤300 + V≥21 grid + engine end-to-end v=6..20)
  33,484 / G4 U10-down (m(v)構造 + k>m で Δᵏ<0 grid t≤400 + per-v支配和
  負尾部 nbNum≤265・nbDm≤19 + NumL10単一交叉=e(v)表 + Δ^m・中間Δᵏ
  単一交叉 + H10支配和境界 nbH≤34 + 鎖基底 C>20D* at t₀ + 比ステップ恒等式
  + 窓直接走査 + V-level境界スポット) 5,580 / G5 組立 (e表assert +
  engine end-to-end 境界点 v=2..5×t∈{e−2..e+2} + B-level掃引 t=4..40×
  w=4..16 + 位相境界対照 v=5退出 vs v=6永不退出 t=250/2500/25000 +
  v≥6 engine grid) 2,236 / G6 主導構造 (A11符号grid v≤2000 + A11(2)/
  A11(3)閉形式値 + v⁹係数0・v⁸係数3) 2,002。計 48,150 チェック・
  0 失敗・ALL GATES PASS。半直線符号判定は支配和境界 (浮動小数点なし)。
  check.py / build.py は未実行 (PC 到達不可)。
---

# K8306: CAPS m=4 行 L(10)=(10,1) は3例目の有限 v 位相転移 — v ≥ 6 で退出が消滅、臨界増大単調則は反証

d=2 側10図形目。3例目の位相転移: v ∈ [2,5] では有限退出 e(v) = 18, 35, 78, 249、**v ≥ 6 では退出が存在しない**。位相境界 v=6 は K8303 の観測則 v*(a) (a=10 → 6) と3例連続で一致 (12, 8, 6)。t¹¹ 主導係数 A11(v) = 2v³(v+1)⁶−(v+1)⁹−v⁹ の正負反転 (A11(5) = −366,821 → A11(6) = +393,065) が転移の本体。

**K8305 の観察改訂**: 最終 e(v) 逐次比は L(8) 3.20 → L(9) 8.76 → L(10) 3.19 で、「臨界増大は a とともい単調増大」は反証。一方、有限類の縮小 (10個 → 6個 → 4個) と v*(a) 減少一致は3例で頑健。証明は同一機械 (上昇12層カスケード・下降カスケード m(v) = 6/8/9/10・H10 鎖・組立)。検証器 48,150 チェック・ALL GATES PASS、ハードコード閉形式は独立構成子と係数完全一致。

次標的: L(11) 完全分類 (v* = 6 予測、v*(a) の停滞検証)、v*(a) 全称決定、K8287 残課題① (d=2 側ラダー部品 L(6)〜L(10) で5つ揃った)。
