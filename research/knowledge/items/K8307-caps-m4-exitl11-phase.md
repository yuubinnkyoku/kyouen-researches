---
id: K8307
title: "CAPS クロス除数問題 m=4 行: d=2 側 L(11)=(11,1) は4例目の有限 v 位相転移 — v ∈ [2,5] で有限退出 e(v)=21,44,118,2537、v ≥ 6 で永不退出 (定理EXITL11-P)、v*(a) 則の最初の停滞 (6, 6) が全称確定"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, phase-transition, never-exit, ladder-family, plateau-confirmation, observation]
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
  - extends K8306
artifacts:
  - research/experiments/caps-m4row-exitL11-20261231/README.md
  - research/experiments/caps-m4row-exitL11-20261231/scripts/verify_exitL11_phase.py
  - research/experiments/caps-m4row-exitL11-20261231/output/exitL11_verification.json
  - research/experiments/caps-m4row-exitL11-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal, 手証明 + 機械対照): 定理EXITL11-P — L(11)=(11,1) は
  t ≥ 4, w ≥ 4 (v := w−2 ≥ 2) で below-Φ(5) ⟺ 4 ≤ t ≤ e(v) (v ∈ [2,5])、
  **v ≥ 6 では below-Φ(5) が全 t ≥ 4 で成立 (退出なし・永不退出)**。
  **e(v) = 21, 44, 118, 2537 (v = 2..5)**。4例目の有限 v 位相転移
  (L(8) K8303 v*=12、L(9) K8305 v*=8、L(10) K8306 v*=6、L(11) v*=6)。
  **v*(a) 観測則 12, 8, 6, 6, 5, ... の最初の停滞 (6, 6) が2図形の完全
  分類で全称確定** — 主導係数の偶然でない構造的事実。最終 e(v) 逐次比
  2537/118 = 21.5 は4例中最大 (L(8) 3.20、L(9) 8.76、L(10) 3.19、
  L(11) 21.5) — 臨界増大は停滞点で急増する「停滞点スパイク」パターン
  (grade: observation、K8306 の非単調性観察の精緻化)。有限類の個数は
  L(10) と同数 (4個) で停滞中は保存 (10, 6, 4, 4)。
  生閉形式は3基底レベル形状 V = 22+4C(N−4,t)+2(t−1)C(N−4,t−1)
  −2C(N−1,t)−(t−11)C(N−1,t−1)−2C(N−11,t)−(t−1)C(N−11,t−1)。
  有理 Pascal 形 V·D* = C(N−11,t−1)·NumL11+22·D*、
  D* = t(tv)(tv−1)..(tv−9)、NumL11 は t の12次式、**t¹² 係数
  A12(v) = 2v³(v+1)⁷−(v+1)¹⁰−v¹⁰ = 4v⁹−3v⁸−50v⁷−140v⁶−210v⁵−196v⁴
  −118v³−45v²−10v−1** (= K8303 一般ラダー主導係数補題の A_a(v), a=11)、
  A12(5) = −247801 < 0、A12(6) = +12829151 > 0、Δ¹²NumL11 = 12!·A12(v)
  (t 定数)。ハードコード閉形式表は独立構成子 build_NumL_a(11) と係数
  完全一致で相互検証。証明 (L(8)〜L(10) と同一機械、4部、全機械検証):
  (a) 補題U11-up v ≥ 6 — d_k(v) := ΔᵏNumL11(4,v) > 0 for k=0..12
  (支配和境界 nb: d₀=10, d₁=6, d₂=3, d₃=3, d₄=4, d₅=5, d₆=6, d₇=7, d₈=9,
  d₉=12, d₁₀=17, d₁₁=31, d₁₂=6 + grid v ≤ 2000) + Δ¹² = 12!A12 > 0 ⟹
  上昇帰納 ⟹ NumL11 増加・正 ⟹ V ≥ 22 (below) ∀t ≥ 4 (永不退出)。
  (b) 補題U11-down v ∈ [2,5] — m(v) = 7 (v=2), 9 (v=3), 11 (v∈{4,5})、
  k > m で Δᵏ < 0 全称 (下降帰納)、Δ^m 単調減少・先頭
  −|A12|(12)_m t^{12−m} ⟹ 単一交叉、k < m 単峰 ⟹ 単一交叉 ⟹
  NumL11 ≥ 0 ⟺ [4, e(v)] (per-v 支配和負尾部 nbNum ≤ 2556・nbDm ≤ 207)。
  (c) 組立 — 符号移転鎖: R(t) = C(N−11,t−1)/D* は
  H11(t,v) = (tv−10)t¹⁰−(t+1)(t+2)¹⁰ ≥ 0 (t ≥ nbH ≤ 38、先頭 (v−1)t¹¹) で
  非減少、基底 t₀(v) = max(e+1, nbH) で C > 21D* 直接検証 (v=5 では
  t₀ = e+1 = 2538) ⟹ not below ∀t ≥ t₀、窓 [e+1, t₀) 直接走査 ⟹
  below ⟺ [4, e(v)]。(d) 主導構造 — A12(2) = −11·3⁷−2¹⁰ = −25081、
  A12(3) = −10·4⁷−3¹⁰ (閉形式、全称)、v¹⁰ 係数 0・v⁹ 係数 +4 (= a−7)。
  スコープ外: t=3、行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、
  d=1/d ≥ 3 側、L(12)+ の完全分類と v*(a) 全称値 (次標的、L(12) は
  v* = 5 予測で停滞 (5, 5, ...) の始点を検証できる)、K8287 残課題①④、
  11×11 巨大探索。
evidence: |
  検証器 verify_exitL11_phase.py (標準ライブラリのみ、fail-closed、
  @gate 構成、4.2秒): G1 engine回帰+生3レベル形式一致 (t=4..35×w=4..24)
  4,032 / G2 補題P_L11 (ハードコード表==独立構成子 build_NumL_a(11) 係数
  完全一致 + Pascal恒等式 grid t=11..40×w=4..15 厳密整数 + t¹²係数 =
  A12(v) 構造形 + Δ¹²定数 = 12!·A12 + t⁰係数0) 793 / G3 U11-up (d_k恒等式
  grid v=2..40 + 支配和境界 nb≤31 + 直接grid v≤2000 + ステップ恒等式 +
  NumL11増加対照 v=6..40×t≤300 + V≥22 grid + engine end-to-end v=6..20)
  36,013 / G4 U11-down (m(v)構造 + k>m で Δᵏ<0 grid t≤400 + per-v支配和
  負尾部 nbNum≤2556・nbDm≤207 + NumL11単一交叉=e(v)表 + Δ^m・中間Δᵏ
  単一交叉 + H11支配和境界 nbH≤38 + 鎖基底 C>21D* at t₀ + 比ステップ恒等式
  ×40 + 窓直接走査 + V-level境界スポット) 7,532 / G5 組立 (e表assert +
  engine end-to-end 境界点 v=2..5×t∈{e−2..e+2} + B-level掃引 t=4..40×
  w=4..16 + 位相境界対照 v=5退出 vs v=6永不退出 t=2538/25380/253800 +
  v≥6 engine grid) 2,236 / G6 主導構造 (A12符号grid v≤2000 + A12(2)/
  A12(3)閉形式値 + v¹⁰係数0・v⁹係数4) 2,002。計 52,608 チェック・
  0 失敗・ALL GATES PASS。半直線符号判定は支配和境界 (浮動小数点なし)。
  check.py / build.py は未実行 (PC 到達不可)。
---

# K8307: CAPS m=4 行 L(11)=(11,1) は4例目の有限 v 位相転移 — v ≥ 6 で退出が消滅、v*(a) の最初の停滞 (6, 6) が全称確定

d=2 側11図形目。4例目の位相転移: v ∈ [2,5] では有限退出 e(v) = 21, 44, 118, 2537、**v ≥ 6 では退出が存在しない**。位相境界 v=6 は L(10) と同一 — **K8303 の観測則 v*(a) = 12, 8, 6, 6, 5, ... の最初の停滞 (plateau) が2図形の完全分類で構造的事実として全称確定**。t¹² 主導係数 A12(v) = 2v³(v+1)⁷−(v+1)¹⁰−v¹⁰ の正負反転 (A12(5) = −247,801 → A12(6) = +12,829,151) が転移の本体。

**臨界増大の停滞点スパイク (grade: observation)**: 最終 e(v) 逐次比は L(8) 3.20 → L(9) 8.76 → L(10) 3.19 → **L(11) 21.5**。K8306 で反証された単調則に代わり、停滞境界の直前でスパイクするパターンが浮上 (L(12), L(13) の v*=5 停滞で検証可能)。有限類の個数は停滞中保存 (10, 6, 4, 4)、下降カスケード深度は a+1 に漸近 (最大深度 8, 10, 11, 12)。証明は同一機械 (上昇13層カスケード・下降カスケード m(v) = 7/9/11/11・H11 鎖・組立)。検証器 52,608 チェック・ALL GATES PASS、ハードコード閉形式は独立構成子と係数完全一致。

次標的: L(12) 完全分類 (v* = 5 予測、停滞 (5, 5, ...) の始点検証)、v*(a) 全称決定、K8287 残課題① (d=2 側ラダー部品 L(6)〜L(11) で6つ揃った)。
