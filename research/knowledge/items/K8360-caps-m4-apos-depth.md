---
id: K8360
title: "CAPS クロス除数問題 m=4 行: 補題A-POS-DEPTH (全 v ≥ 4・全 a ≥ 18 で A_a(v) > 0 の全称証明・K8356 transverse 表の一様上限 a*(v) ≤ 18 の全 v ≥ 4 拡張) + 深さ–符号ブリッジ (M ≥ 4 ∧ v ≥ 4 ⟹ a ≥ 4v+5 ≥ 21 ⟹ A > 0) + 交差二分法 (beyond 領域の +…+−…− 交差は M ≥ 4 のとき v ∈ {2,3} 現象 — K8359 センサスの交差が v=2,3 にしか現れない観測の全称説明)"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, apos-depth-lemma, top-coefficient-sign, depth-sign-bridge, uniform-threshold-bound, crossing-dichotomy, k8359-census-explained, elementary-inequality]
relations:
  - extends K8310
  - related K8356
  - related K8358
  - related K8359
artifacts:
  - research/experiments/caps-m4row-apos-depth-20261231/README.md
  - research/experiments/caps-m4row-apos-depth-20261231/scripts/verify_apos_depth.py
  - research/experiments/caps-m4row-apos-depth-20261231/output/apos_depth_verification.json
  - research/experiments/caps-m4row-apos-depth-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal theorem、手証明 + 機械対照 22,769 チェック)。

  **補題A-POS-DEPTH — 全 v ≥ 4・全 a ≥ 18 で A_a(v) = 2v³(v+1)^(a−4) −
  (v+1)^(a−1) − v^(a−1) > 0**。証明 3 ステップ (すべて初等):
  (P1) A_a(v) = (v+1)^(a−4)·D(v) − v^(a−1)、D(v) = v³−3v²−3v−1 (v ≥ 4 で
  D(4) = 3 > 0・D′ = 3v²−6v−3 > 0 で正値単調増加)。A_a(v) > 0 ⟺
  v³(v/(v+1))^(a−4) < D(v) で左辺は a について狭義単調減少 → ある a で
  A > 0 なら以後すべての a で A > 0。よって a = 18 の 1 点で十分。
  (P2) A_18(v) > 0 ⟺ v^17 < D(v)(v+1)^14 ⟺ v³[1−(v/(v+1))^14] > 3v²+3v+1。
  (P3) 補題: 1−(1−x)^n ≥ nx/(1+(n−1)x) (x ∈ [0,1]・n ≥ 1)。証明は
  g(y) = ny^(n−1)−(n−1)y^n (y = 1−x) が g′ = n(n−1)y^(n−2)(1−y) ≥ 0・
  g(1) = 1 で [0,1] 上 ≤ 1 であることから。x = 1/(v+1), n = 14 で
  1−(v/(v+1))^14 ≥ 14/(v+14) → 左辺 ≥ 14v³/(v+14) > 3v²+3v+1 ⟺
  h(v) = 11v³−45v²−43v−14 > 0。h(5) = 21 > 0・h′ = 33v²−90v−43 > 0
  (v ≥ 4) で v ≥ 5 で正。v = 4 は厳密整数直接: 3·5^14 = 18,310,546,875 >
  4^17 = 17,179,869,184。∎

  **系1 (深さ–符号ブリッジ)**: M ≥ 4 ∧ v ≥ 4 ⟹ a ≥ 4v+5 ≥ 21 ≥ 18 ⟹
  A_a(v) > 0。K8356 の transverse 表 (v=4..24・a* = 18,12,10,10,9,...) の
  一様上限 **a*(v) ≤ 18 が全 v ≥ 4 で確定** (a*(4) = 18 が最大)。K8310 の
  「a ≥ a*(v) ⟹ A > 0」全称帰結と接続し、a*(v) の v 方向の一様評価を与える。

  **系2 (交差二分法)**: d_{a+1}(t,v) = (a+1)!·A_a(v) は全称恒等式 (次数
  a+1 の多項式のトップ係数論法)。よって M ≥ 4 のとき: v ≥ 4 → 全行の尾部
  は正 → +…+−…− 型交差は構造的に不可能 (行は全 + またはゼロを含む・
  ゼロなしは予想 C2-i (K8359))。v ∈ {2,3} → A < 0 for all a ≥ 6 (K8310
  全称) → 全行の尾部は負 → C2 が正しければ全行がちょうど 1 回交差。
  **帰結: beyond 領域 (t+k ≥ M+2) の交差構造 (k*(t₀)・s* 二重度) は
  M ≥ 4 のとき v ∈ {2,3} 現象であることが全称確定**。K8359 の 253 対
  センサスで交差が v=2,3 にしか現れなかったのはこの必然である。

  スコープ外: M ≤ 3 での v ≥ 4 の交差 (a < 18 かつ M ≥ 1: v=4 では
  a ∈ [10,17]・M ∈ [1,3]・未掃引)、C2-i 非消滅の全称証明 (v ≥ 4 で成立
  すれば「全行全 +」が確定)、11×11 判定。
evidence: |
  手証明 (上記 P1–P3・初等不等式のみ・浮動小数点なし) + 機械対照
  scripts/verify_apos_depth.py (標準ライブラリのみ・厳密整数・fail-closed・
  @gate): L1 D 正値単調増加 5,991 (v=4..2000)・L2 A_18 正値 297 (v=4..300
  厳密整数)・L3 h 境界 5,989 (v=5..2000・h′ 正値・v=4 厳密整数対照)・
  L4 閾値の a 単調性 6,276 (v=4..50 × a=6..80・一度正なら以後正の直接確認)・
  L5 ブリッジ直接対照 3,136 (v=4..60 × a=6..130・M ≥ 4 ⟹ a ≥ 4v+5 ∧ A > 0)・
  L6 v=2,3 負性窓 250 (a=6..130・K8310 全称主張の窓内再確認)・L7 d_{a+1}
  恒等式 266 (a=6..24 × v=2..8・K8331 系譜構成子の差分三角形で (a+1)!·A と
  厳密一致)・L8 二分法対照 564 (a=6..60 × v=2..24・M ≥ 4 で v ≥ 4 ⟺ A > 0・
  v=2,3 ⟺ A < 0・M ≥ 4 ∧ a < 18 の不可能性)。**ALL GATES PASS 22,769
  チェック** (output/apos_depth_verification.json・決定論的・timing は全ゲート
  0.0 秒で出力は再現一致)。check.py / build.py は未実行 (PC 到達不可・repo
  tooling への network なし)。
---

# K8360: 補題A-POS-DEPTH — v ≥ 4 のトップ係数正値の一様境界と深さ–符号ブリッジ

K8359 の 253 対センサスで、beyond 領域の交差 (反転点 k*(t₀)) が v = 2, 3 にしか現れないという観測が残された疑問だった。本項はその全称説明を与える: **v ≥ 4 では a ≥ 18 で常に A_a(v) > 0** であり、M ≥ 4 は a ≥ 4v+5 ≥ 21 を強制するので、深い行領域 (M ≥ 4) では v ≥ 4 のトップ係数は必ず正、v ∈ {2,3} は必ず負 (K8310) となる。d_{a+1} = (a+1)!·A 恒等式 (全称) により、尾部の符号 = sign(A) なので、+…+−…− 交差は v ∈ {2,3} でしか起こり得ない。

証明は初等: A_a(v) = (v+1)^{a−4}D(v) − v^{a−1} (D = v³−3v²−3v−1 > 0 for v ≥ 4) は a について「一度正なら以後正」(v³(v/(v+1))^{a−4} の単調性) なので a = 18 の 1 点に帰着し、そこでは不等式 1−(1−x)^n ≥ nx/(1+(n−1)x) (g(y) = ny^{n−1}−(n−1)y^n ≤ 1 で証明) により v³[1−(v/(v+1))^14] ≥ 14v³/(v+14) > 3v²+3v+1 (⟺ h(v) = 11v³−45v²−43v−14 > 0・h(5) = 21 > 0・h′ > 0 for v ≥ 4)、v = 4 は 3·5^14 > 4^17 の厳密整数チェック。

K8356 との関係: 同項の transverse 表 a*(v) (v=4..24) は v 方向に 18,12,10,10,9,9,9,9,8,... と減少するが、表は v=24 までだった。本項は **a*(v) ≤ 18 の全 v ≥ 4 一様版** を証明として与え、K8310 の全称帰結 (a ≥ a*(v) ⟹ A > 0) に接続する。残る開放部分は C2-i (非消滅): v ≥ 4 でそれが成立すれば「M ≥ 4 の v ≥ 4 行はすべて全 +」が閉じる。

次標的: (1) M ≤ 3 領域 (v ≥ 4・a < 18) の交差構造の掃引 (v=4 では a ∈ [10,17]・M ∈ [1,3] が未掃引)、(2) C2-i 非消滅の全称証明、(3) v ∈ {2,3} 側の k*(t₀) 閉形式 (K8359 次標的の続き)。
