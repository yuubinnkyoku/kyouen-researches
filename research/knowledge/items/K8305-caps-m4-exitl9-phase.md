---
id: K8305
title: "CAPS クロス除数問題 m=4 行: d=2 側 L(9)=(9,1) は2例目の有限 v 位相転移 — v ∈ [2,7] で有限退出 e(v)=15,27,51,102,249,2180、v ≥ 8 で永不退出 (定理EXITL9-P)、位相境界 v=8 は v*(a) 則と一致"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, phase-transition, never-exit, ladder-family, critical-growth]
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
artifacts:
  - research/experiments/caps-m4row-exitL9-20261231/README.md
  - research/experiments/caps-m4row-exitL9-20261231/scripts/verify_exitL9_phase.py
  - research/experiments/caps-m4row-exitL9-20261231/output/exitL9_verification.json
  - research/experiments/caps-m4row-exitL9-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal, 手証明 + 機械対照): 定理EXITL9-P — L(9)=(9,1) は
  t ≥ 4, w ≥ 4 (v := w−2 ≥ 2) で below-Φ(5) ⟺ 4 ≤ t ≤ e(v) (v ∈ [2,7])、
  **v ≥ 8 では below-Φ(5) が全 t ≥ 4 で成立 (退出なし・永不退出)**。
  **e(v) = 15, 27, 51, 102, 249, 2180 (v = 2..7)**。L(8) (K8303) に続く
  2例目の有限 v 位相転移で、位相境界 v=8 は K8303 の観測則
  v*(a) = 12, 8, 6, 6, 5, ... の2点目 (a=9) と一致 — v*(a) 単調減少則を
  2例で裏付け。有限類は L(8) の10個から6個に縮小。
  生閉形式は3基底レベル形状 V = 20+4C(N−4,t)+2(t−1)C(N−4,t−1)
  −2C(N−1,t)−(t−9)C(N−1,t−1)−2C(N−9,t)−(t−1)C(N−9,t−1)。
  有理 Pascal 形 V·D* = C(N−9,t−1)·NumL9+20·D*、
  D* = t(tv)(tv−1)..(tv−7)、NumL9 は t の10次式、**t¹⁰ 係数
  A10(v) = 2v³(v+1)⁵−(v+1)⁸−v⁸ = 2v⁷−8v⁶−36v⁵−60v⁴−54v³−28v²−8v−1**
  (= K8303 一般ラダー主導係数補題の A_a(v), a=9)、A10(7) = −63169 < 0、
  A10(8) = +642239 > 0、Δ¹⁰NumL9 = 10!·A10(v) (t 定数)。ハードコード
  閉形式表は独立構成子 build_NumL_a(9) と係数完全一致で相互検証。
  証明 (L(8) と同一機械、4部、全機械検証): (a) 補題U9-up v ≥ 8 —
  d_k(v) := ΔᵏNumL9(4,v) > 0 for k=0..10 (支配和境界 nb ≤ 21 + grid
  v ≤ 2000) + Δ¹⁰ = 10!A10 > 0 ⟹ 上昇帰納 ⟹ NumL9 増加・正 ⟹
  V ≥ 20 (below) ∀t ≥ 4 (永不退出)。(b) 補題U9-down v ∈ [2,7] —
  m(v) = 5 (v=2), 7 (v=3), 8 (v=4), 9 (v∈{5,6,7})、k > m で Δᵏ < 0 全称
  (下降帰納)、Δ^m 単調減少・先頭 −|A10|(10)_m t^{10−m} ⟹ 単一交叉、
  k < m 単峰 ⟹ 単一交叉 ⟹ NumL9 ≥ 0 ⟺ [4, e(v)] (per-v 支配和負尾部
  nbNum ≤ 2190)。(c) 組立 — 符号移転鎖: R(t) = C(N−9,t−1)/D* は
  H9(t,v) = (tv−8)t⁸−(t+1)(t+2)⁸ ≥ 0 (t ≥ nbH ≤ 30、先頭 (v−1)t⁹) で
  非減少、基底 t₀(v) = max(e+1, nbH) で C > 19D* 直接検証 (v ≥ 4 では
  t₀ = e+1 ちょうど) ⟹ not below ∀t ≥ t₀、窓 [e+1, t₀) 直接走査 ⟹
  below ⟺ [4, e(v)]。(d) 主導構造 — A10(2) = −11·3⁵−2⁸ = −2929、
  A10(3) = −10·4⁵−3⁸ (閉形式、全称)、v⁸ 係数 0・v⁷ 係数 +2 (= a−7)。
  観察 (grade: observation、定理の外): e(v) 逐次比 1.80, 1.89, 2.00,
  2.44, 8.76 — 消滅直前の臨界増大が L(8) の 3.20 を超え激化
  (位相転移型の臨界挙動として行内で最も鮮明)。有限類の縮小
  (L(8): 10個 → L(9): 6個) は v*(a) 減少則と整合。
  スコープ外: t=3、行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、
  d=1/d ≥ 3 側、L(10)+ の完全分類と v*(a) 全称値 (次標的、L(10) は
  v* = 6 予測)、K8287 残課題①④、11×11 巨大探索。
evidence: |
  検証器 verify_exitL9_phase.py (標準ライブラリのみ、fail-closed、
  @gate 構成、2.8秒): G1 engine回帰+生3レベル形式一致 (t=4..35×w=4..24)
  4,032 / G2 補題P_L9 (ハードコード表==独立構成子 build_NumL_a(9) 係数
  完全一致 + Pascal恒等式 grid t=9..40×w=4..15 厳密整数 + t¹⁰係数 =
  A10(v) 構造形 + Δ¹⁰定数 = 10!·A10 + t⁰係数0) 841 / G3 U9-up (d_k恒等式
  grid v=2..40 + 支配和境界 nb≤21 + 直接grid v≤2000 + ステップ恒等式 +
  NumL9増加対照 v=8..40×t≤300 + V≥20 grid + engine end-to-end v=8..20)
  30,247 / G4 U9-down (m(v)構造 + k>m で Δᵏ<0 grid t≤400 + per-v支配和
  負尾部 nbNum≤2190・nbDm≤214 + NumL9単一交叉=e(v)表 + Δ^m・中間Δᵏ
  単一交叉 + H9支配和境界 nbH≤30 + 鎖基底 C>19D* at t₀ + 比ステップ恒等式
  + 窓直接走査 + V-level境界スポット) 9,026 / G5 組立 (e表assert +
  engine end-to-end 境界点 v=2..7×t∈{e−2..e+2} + B-level掃引 t=4..40×
  w=4..16 + 位相境界対照 v=7退出 vs v=8永不退出 t=2181/21810/218100 +
  v≥8 engine grid) 2,144 / G6 主導構造 (A10符号grid v≤2000 + A10(2)/
  A10(3)閉形式値 + v⁸係数0・v⁷係数2) 2,002。計 48,292 チェック・
  0 失敗・ALL GATES PASS。半直線符号判定は支配和境界 (浮動小数点なし)。
  check.py / build.py は未実行 (PC 到達不可)。
---

# K8305: CAPS m=4 行 L(9)=(9,1) は2例目の有限 v 位相転移 — v ≥ 8 で退出が消滅

d=2 側9図形目。L(8) (K8303) に続く2例目の位相転移: v ∈ [2,7] では有限退出 e(v) = 15, 27, 51, 102, 249, 2180、**v ≥ 8 では退出が存在しない**。位相境界 v=8 は K8303 の観測則 v*(a) (a=9 → 8) と正確に一致し、v*(a) 単調減少則 (12, 8, 6, 6, 5, ...) を2例目で裏付ける。t¹⁰ 主導係数 A10(v) = 2v³(v+1)⁵−(v+1)⁸−v⁸ の正負反転 (A10(7) = −63,169 → A10(8) = +642,239) が転移の本体。

L(8) との構造対照が2点新しい: (1) **有限類の縮小** (10個 → 6個)、(2) **臨界増大の激化** — e(v) の最終逐次比が 3.20 (L(8)) → 8.76 (L(9)) と増大 (grade: observation)。証明は同一機械 (上昇11層カスケード・下降カスケード m(v) = 5/7/8/9・H9 鎖・組立)。検証器 48,292 チェック・ALL GATES PASS。ハードコード閉形式は独立構成子と係数完全一致で相互検証。

次標的: L(10) 完全分類 (v* = 6 予測、有限類 v ∈ [2,5])、v*(a) 全称決定、K8287 残課題① (d=2 側ラダー部品が L(6)〜L(9) で4つ揃った)。
