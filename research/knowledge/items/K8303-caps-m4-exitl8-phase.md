---
id: K8303
title: "CAPS クロス除数問題 m=4 行: d=2 側 L(8)=(8,1) はラダー族初の有限 v 位相転移 — v ∈ [2,11] で有限退出 e(v)=12,20,32,51,79,123,198,336,659,2109、v ≥ 12 で永不退出 (定理EXITL8-P)、v^{a−5} 予想を反証"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, phase-transition, never-exit, ladder-family, lead-coefficient-lemma]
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
artifacts:
  - research/experiments/caps-m4row-exitL8-20261231/README.md
  - research/experiments/caps-m4row-exitL8-20261231/scripts/verify_exitL8_phase.py
  - research/experiments/caps-m4row-exitL8-20261231/output/exitL8_verification.json
  - research/experiments/caps-m4row-exitL8-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal, 手証明 + 機械対照): 定理EXITL8-P — L(8)=(8,1) は
  t ≥ 4, w ≥ 4 (v := w−2 ≥ 2) で below-Φ(5) ⟺ 4 ≤ t ≤ e(v) (v ∈ [2,11])、
  **v ≥ 12 では below-Φ(5) が全 t ≥ 4 で成立 (退出なし・永不退出)**。
  **e(v) = 12, 20, 32, 51, 79, 123, 198, 336, 659, 2109 (v = 2..11)**。
  ラダー族 L(a)=(a,1) で初の有限 v 位相転移 (有限退出相 → 永不退出相)、
  m=4 行で (2,7) K8299 に次ぐ2例目の永不退出、単一図形の v 位相転移としては
  行内初。K8301 の家族級予想「L(a) の退出オーダーは v^{a−5}」を反証
  (退出は成長せず v=12 で消滅)。
  生閉形式は3基底レベル形状 V = 19+4C(N−4,t)+2(t−1)C(N−4,t−1)
  −2C(N−1,t)−(t−8)C(N−1,t−1)−2C(N−8,t)−(t−1)C(N−8,t−1)。
  有理 Pascal 形 V·D* = C(N−8,t−1)·NumL8+19·D*、
  D* = t(tv)(tv−1)..(tv−6)、NumL8 は t の9次式、**t⁹ 係数
  A9(v) = 2v³(v+1)⁴−(v+1)⁷−v⁷ = v⁶−9v⁵−27v⁴−33v³−21v²−7v−1**
  (2−1−1 相殺が v⁷ で止まり v⁶ 係数 +1 が残る)、A9(11) = −119747 < 0、
  A9(12) = +126491 > 0、Δ⁹NumL8 = 9!·A9(v) (t 定数)。
  証明 (4部、全機械検証): (a) 補題U8-up v ≥ 12 — d_k(v) := ΔᵏNumL8(4,v) > 0
  for k=0..8 (支配和境界 nb ≤ 16 + grid v ≤ 2000) + Δ⁹ = 9!A9 > 0 ⟹
  上昇帰納で全 Δᵏ > 0 が [4,∞) で永続 ⟹ NumL8 増加・正 ⟹ V ≥ 19 (below)
  ∀t ≥ 4 (永不退出)。(b) 補題U8-down v ∈ [2,11] — m(v) = max{k ≤ 8: d_k > 0}
  = 4 (v=2), 6 (v=3), 7 (v∈{4,5}), 8 (v∈[6,11])、k > m で Δᵏ < 0 全称
  (下降帰納)、Δ^m 単調減少で先頭 −|A9|(9)_m t^{9−m} ⟹ 単一交叉、
  k < m は単峰 ⟹ 単一交叉 ⟹ NumL8 ≥ 0 ⟺ [4, e(v)] (per-v 支配和負尾部
  nbNum ≤ 2114)。(c) 組立 — Num ≥ 0 ⟹ V ≥ 19 (below)、t > e では
  符号移転鎖: R(t) = C(N−8,t−1)/D* は H8(t,v) = (tv−7)t⁷−(t+1)(t+2)⁷ ≥ 0
  (t ≥ nbH ≤ 27、先頭 (v−1)t⁸) で非減少、基底 t₀(v) = max(e+1, nbH) で
  C > 18D* 直接検証 ⟹ C > 18D* ∀t ≥ t₀ ⟹ not below ∀t ≥ t₀、窓
  [e+1, t₀) は直接走査 ⟹ below ⟺ [4, e(v)]。(d) 一般ラダー主導係数補題
  (grade: universal for a=6..14 by construction) — L(a) の Pascal 形分子
  NumL_a の t^{a+1} 係数は **A_a(v) = 2v³(v+1)^{a−4}−(v+1)^{a−1}−v^{a−1}**、
  v^{a−1} 係数 0、v^{a−2} 係数 a−7 (A_a ~ (a−7)v^{a−2})、a=6 は
  −(v⁴+8v³+10v²+5v+1) (K8300 再現)、a=7 は −(3v²+3v+1)² (K8301 再現)、
  A_a(2) = −11·3^{a−4}−2^{a−1} < 0・A_a(3) = −10·4^{a−4}−3^{a−1} < 0 (全 a)。
  **a ≤ 7 は A_a < 0 ∀v (有限退出のみ)、a ≥ 8 は A_a > 0 for v ≥ v*(a)
  (永不退出相が存在)** — 位相転移が a=8 で初めて現れる構造的理由。
  観察 (grade: observation、定理の外): v*(a) = 12, 8, 6, 6, 5, 5, 5, 5,
  5, 5, 5, 5, 4, 4 (a=8..19、単調減少)。e(v) 逐次比 1.67, 1.60, 1.59,
  1.55, 1.56, 1.61, 1.70, 1.96, 3.20 — 位相境界直前で臨界増大
  (K8299 (2,7) と同傾向)。a=7 が「最後の安定した有限退出図形」。
  スコープ外: t=3、行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、
  d=1/d ≥ 3 側、L(9)+ の完全分類と v*(a) 全称値 (次標的)、
  K8287 残課題①④、11×11 巨大探索。
evidence: |
  検証器 verify_exitL8_phase.py (標準ライブラリのみ、fail-closed、
  @gate 構成、2.6秒): G1 engine回帰+生3レベル形式一致 (t=4..35×w=4..24)
  4,032 / G2 補題P_L8 (Pascal恒等式 grid t=8..40×w=4..15 厳密整数 +
  NumL8 9次閉形式 + t⁹係数 = A9(v) 構造形 + Δ⁹定数 = 9!·A9 + t⁰係数0)
  858 / G3 U8-up (d_k恒等式 grid v=2..40 + 支配和境界 nb≤16 + 直接grid
  v≤2000 + ステップ恒等式 + NumL8増加対照 v=12..40×t≤300 + V≥19 grid +
  engine end-to-end v=12..20) 24,435 / G4 U8-down (m(v)構造 + k>m で
  Δᵏ<0 grid t≤400 + per-v支配和負尾部 nbNum≤2114・nbDm≤231 + NumL8
  単一交叉=e(v)表 + Δ^m・中間Δᵏ単一交叉 + H8支配和境界 nbH≤27 + 鎖基底
  C>18D* at t₀ + 比ステップ恒等式 + 窓直接走査 + V-level境界スポット)
  8,837 / G5 組立 (e表assert + engine end-to-end 境界点 v=2..11×
  t∈{e−2..e+2} + B-level掃引 t=4..40×w=4..16 + 位相境界対照 v=11退出 vs
  v=12永不退出 t=2110/21090/210900 + v≥12 engine grid) 1,960 / G6
  一般主導係数補題 (NumL_a構成 a=6..14 + Pascal恒等式grid + t^{a+1}係数=
  A_a(v) + v^{a−1}係数0・v^{a−2}係数a−7 + A_a(2),A_a(3)<0 + a=6/7既存
  再現 + v*(a)観測 a=8..19) 555。計 40,677 チェック・0 失敗・
  ALL GATES PASS。半直線符号判定は支配和境界 (浮動小数点なし)。
  check.py / build.py は未実行 (PC 到達不可)。
---

# K8303: CAPS m=4 行 L(8)=(8,1) は有限 v 位相転移 — v ≥ 12 で退出が消滅

d=2 側8図形目。ラダー族3図形目にして**初の位相転移**: v ∈ [2,11] では有限退出 e(v) = 12, 20, 32, 51, 79, 123, 198, 336, 659, 2109 を持つが、**v ≥ 12 では全 t ≥ 4 で below-Φ(5) が成立し退出が存在しない**。転移の本体は t⁹ 主導係数 A9(v) = 2v³(v+1)⁴−(v+1)⁷−v⁷ の正負反転 (A9(11) = −119,747 → A9(12) = +126,491): L(6)・L(7) では 2−1−1 相殺が t^{a+1} 先頭を v の4次の負多項式に落としていたが、a=8 では相殺が v⁷ 項で止まり v⁶ 係数 +1 が残る。

一般ラダー主導係数補題 (a=6..14 で機械検証、構成による証明) はこの構造を族全体に一般化する: **A_a(v) = 2v³(v+1)^{a−4}−(v+1)^{a−1}−v^{a−1}、A_a ~ (a−7)v^{a−2}**。よって a ≤ 7 は常に負 (有限退出のみ)、**a ≥ 8 は大きな v で正 (永不退出相が存在)** — 位相転移が a=8 で初めて現れること、そして K8301 の v^{a−5} 予想が L(8) で反証されることが、単一の閉形式から読み取れる。観測 v*(a) = 12, 8, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 4, 4 (a=8..19) は単調減少 (grade: observation)。

証明は L(7) (K8301) と同一の機械: (a) 上昇カスケード (v ≥ 12、9層)、(b) 下降カスケードと単一交叉 (v ∈ [2,11]、m(v) = 4/6/7/8 の4段階)、(c) 符号移転鎖 (H8(t,v) = (tv−7)t⁷−(t+1)(t+2)⁷ ≥ 0 で比 R = C(N−8,t−1)/D* が非減少)、(d) 組立。検証器 40,677 チェック・ALL GATES PASS。

次標的: L(9) 完全分類 (同一機械、v* = 6、有限類 v ∈ [2,5] のみ)、v*(a) の全称決定、K8287 残課題① (d=2 側部品が L(6)/L(7)/L(8) で揃った)。
