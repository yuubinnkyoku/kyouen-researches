---
id: K8366
title: "CAPS クロス除数問題 m=4 行: Theorem G-STEP-DEEP (深い行 2v ≤ M+r−1 における予想 G-STEP の全称証明: s₁ > (M+2)s₀ ⟺ g(M+2) > g(M+1)) — TAIL-5TERM 消滅フロントによる s_u = P_u·Br_u 帰着・Br の成分別単調性 (part3 は 4w₀ > M+5 ⟺ M(4v−5) ≥ 1 の証明書付き)・P₁/P₀ の hockey-stick 望遠鏡 W = Π_{i=0}^{v}(N₀−3+i)/(c+1+i) と下界 W ≥ ((M+1)/2)^{v+1} > M+2 — K8365 の予想 G-STEP が深い行で完全解決・浅い行 (2v ≥ M+r) は残る"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-gstep, deep-rows, hockey-stick, positive-parts, part3-ratio-certificate, col1-affine-consequence, front-vanishing]
relations:
  - extends K8365
  - related K8331
  - related K8358
  - related K8362
  - related K8363
artifacts:
  - research/experiments/caps-m4row-gstep-deep-20261231/README.md
  - research/experiments/caps-m4row-gstep-deep-20261231/scripts/verify_gstep_deep.py
  - research/experiments/caps-m4row-gstep-deep-20261231/output/gstep_deep_verification.json
  - research/experiments/caps-m4row-gstep-deep-20261231/MANIFEST.sha256
scope: |
  K8365 の予想 (6) G-STEP (g(M+2) > g(M+1)・全 v ≥ 2・全 a ≥ 6) のうち
  **深い行 (2v ≤ M+r−1) における全称証明**。浅い行 (2v ≥ M+r) は本項目の
  対象外 (未解決のまま・census 证据のみ)。記号は K8365 と同一: NumL_a・
  M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・c = v−r・s_u = NumL_a(M+1+u,v)・
  g = Num/t^{(M+1)} (落下階乗)・P_u = Π_{j=4}^{a−1}(N_u−j)・N_u = (M+1+u)(v+1)・
  Br_u = 4Q3'_u + 2(t−1)tQ2'_u + tR3'_u·((M−2)v+r−u)・w_u = (M−2)v+r−u。

  **定理 G-STEP-DEEP (全称・手証明)**: v ≥ 2・a ≥ 6・2v ≤ M+r−1 ならば
  **s₁ > (M+2)·s₀**、すなわち **g(M+2) > g(M+1)**。
  (落下階乗比 (M+2)^{(M+1)}/(M+1)^{(M+1)} = M+2 により同値。)

  証明鎖 (各ステップは検証キットのゲートが機械照合):
  (1) 深い行では t₀ = M+1 ≥ v+2 ≥ 4 かつ M ≥ v+1 ≥ 3・a ≥ (v+1)²+1。
  (2) **フロント消滅**: K8365 TAIL-5TERM の消滅フロント
      t5(u) = 0 ⟺ uv ≤ M−c・t6(u) = 0 ⟺ uv ≤ M−c−1 で、深い行は
      u ∈ {0,1} の両方で u·v ≤ v ≤ M−c−1 を満たすため
      **s_u = P_u·Br_u** (u = 0, 1)。P₀ > 0 (最小因子 N₀−(a−1) = c+1 ≥ 1)。
  (3) **Br の正値性と成分別単調性**: Br₀ > 0 (tv₀ = (M+1)v ≥ 8 > 3・
      N₀ ≥ 12 > 3・w₀ ≥ 3)。part1 = 4Q3'・part2 = 2(t−1)tQ2' は
      tv ≥ 4 で各因子正かつ t について狭義増加。part3 = tR3'w は
      **φ(1)/φ(0) ≥ (1+1/(M+1))⁴·(1−1/w₀) > 1**: t と R3' の 4 因子は
      それぞれ ≥ 1+1/(M+1) (N 因子は 1+(v+1)/(N₀−i) ≥ 1+1/(M+1)) で、
      必要十分側 4w₀ > M+5 は**証明書** 4w₀−(M+5) = 4(M−2)v+4r−M−5 ≥
      4(M−2)v+4(2v+1−M)−M−5 = M(4v−5)−1 ≥ 3·3−1 = 8 > 0
      (深い行の r ≥ 2v+1−M を使用) で全場合成立・例外なし。
      **Br₁ > Br₀ > 0**。
  (4) **W 望遠鏡 (hockey-stick・無条件恒等式)**:
      W := P₁/P₀ = Π_{m=c+1}^{N₀−4}(m+v+1)/m = **Π_{i=0}^{v}(N₀−3+i)/(c+1+i)**
      (分子範囲 [c+v+2, N₀+v−3] と分母範囲 [c+1, N₀−4] の補集合対
      [N₀−3, N₀+v−3]・[c+1, c+v+1] が連続性から一致・a ≥ 5 で無条件)。
  (5) **W の下界**: 各因子 (N₀−3+i)/(c+1+i) は i について単調減少
      (分子 > 分母) なので最小因子は i = v:
      因子 ≥ (N₀−3+v)/(c+1+v) ≥ (N₀−3+v)/(2v+1) ≥ (M+1)/2
      (同値変形 2(N₀−3+v) − (M+1)(2v+1) = M+2v−5 ≥ 0・深い行で成立)。
      よって **W ≥ ((M+1)/2)^{v+1} ≥ ((M+1)/2)³ > M+2**
      ((M+1)³ > 8(M+2) は M ≥ 3 で単調増加・M = 3 で 64 > 40)。
  (6) **結合**: s₁ − (M+2)s₀ = P₀Br₀·(W·(Br₁/Br₀) − (M+2)) >
      P₀Br₀·(W − (M+2)) > 0。∎

  **系 COR1-DEEP (全称)**: K8365 COL1-AFFINE と合わせると、深い行では
  第 1 beyond 列 D(p,1) = (M+1)!·[(M+2)g(M+2)−(p+1)g(M+1)] が
  **全行 (全 p) で正**。すなわち C2 の第 1 beyond 列全行正値性は
  深い行で完全解決。

  **スコープ外 (明示)**: 浅い行 (2v ≥ M+r) での G-STEP。census
  (a ∈ [6,120] × v ∈ [2,12] の浅い行 814 件) では全て成立し、
  最悪は (a,v,M,r) = (7,2,2,0) で s₁/((M+2)s₀) = 959/195 ≈ 4.92
  (マージン約 4.9 倍・フロントは t5(1) ≠ 0 で本証明の帰着が使えない)。
  浅い行では s₁ = P₁Br₁ − 2t5(1) − t6(1) の補正項 (非負) の定量評価
  が必要 (BFP-ALL 型閉形式処理・未着手)。交差列 n ≥ n₀ の解析 (C2-ii
  残り)・行 0 Newton 係数の全称決定・k*(t₀) 閉形式もスコープ外。
  11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch。
evidence: |
  手証明 (上記・初等: 単調性・Bernoulli (1+x)⁴ ≥ 1+4x・hockey-stick
  望遠鏡・整数の不等式証明書のみ・浮動小数点なし) + 機械照合
  scripts/verify_gstep_deep.py (標準ライブラリのみ・厳密整数/Fraction・
  fail-closed・@gate 構成・決定論的・外部データ非依存): **8 ゲート
  52,802 チェック・0 失敗・ALL GATES PASS (1.8 秒・再実行で照合数完全
  一致)**。G1 W 望遠鏡 (深い/浅い両側・無条件恒等式) 378 / G2 フロント
  消滅 + s_u = P_uBr_u (深い格子 v ≤ 8・M ≤ 40) 5,292 / G3 正値性 +
  Br₁ > Br₀ + 成分別狭義増加 7,938 / G4 part3 比評価 + 証明書
  4w₀−(M+5) ≥ M(4v−5)−1 (恒等式として照合) 15,141 / G5 W 下界鎖
  (因子単調減少・fv ≥ ρ ≥ (M+1)/2・(M+1)³ > 8(M+2) の M ∈ [3,2000]
  単調証明書) 20,528 / G6 端末 (深い格子 + 境界 λ=0 の v ≤ 30 +
  大 M ≤ 120 スポット・最悪マージン (16,2,5,0) = 347641/2850 記録)
  1,849 / G7 落下階乗比 (M+2)^{(M+1)}/(M+1)^{(M+1)} = M+2 (M ≤ 500)
  500 / G8 回帰 (深い側アンカー・浅い側最悪 (7,2,2,0) が定理対象外
  であることの明示的検証・M ≥ v+1・a ≥ (v+1)²+1) 1,176。
  check.py / build.py は未実行 (PC 到達不可・その旨明記)。
notes: |
  深い行の G-STEP 証明で使った単調性の向きの最初の見立て (因子は i に
  ついて増加 → 最小因子 i=0) は誤りで、機械照合が W ≥ ((N₀−3)/(v+1))^{v+1}
  の 554 件違反として捕捉した (正しくは減少 → 最小因子 i=v)。証明は
  修正版で完成。浅い行のマージン (最悪 4.92 倍) は大きく、補正項の
  定量評価による拡張が有望。次標的: 浅い行の G-STEP (M+r ≥ v+1 の
  片側フロント領域から)・交差列 n ≥ n₀。

**更新 (2345z lane)**: 本定理は K8367 G-STEP-S1 に厳密に含まれた
(M ≥ c+1 行全体で G-STEP が証明され、浅い行の主要部 S1-proper
(c+1 ≤ M ≤ v+c) も覆盖)。残る開放集合は M ≤ c (M+r ≤ v) のみ。
