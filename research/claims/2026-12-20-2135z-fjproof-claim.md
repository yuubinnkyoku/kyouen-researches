# Claim: 2135z fjproof — F_j ep+「死なない」の全称証明 (K2748 open problem 1 closure, fast lane s11)

## Status: OPEN → CLOSED (2026-12-20T21:40Z)

成果確定。3 コミット構成 (claim OPEN 580d6aa8 → kit f85928c5 →
K2748 + log + 本クローズ)。

## 確定した成果

**定理（全称・PROVED）**: すべての j ≥ 1 とすべての有効 k
（k ≥ j+3・k ≠ 2j+3）について、F_j の境界 member r = j+1 は
ep+ 条件付き ⟺ k ≥ k_on(j,1)。**F_j は決して死なない**。

証明の骨格（すべて初等不等式: sin x ≤ x・cos x ≥ 1−x²/2・π < 22/7）:
1. 積形式恒等式 h_{j+1}(θ_hi) = 2[C(a)cos((8j+7)a/4) − cos(5a/2)]
   （C = cos(a/4)+sin(a/4)・a = π/(4k−5)・機械照合 1.11e-15）。
2. 有効域 a ≤ π/(4j+7) で φ = (8j+7)a/4 < π/2（振動なし）。
3. R = C·cos φ/cos(5a/2) の log-凹性: (log R)″ ≤ −225/16 +
   (25/4)(98/73)² = −2.7987 < 0（j に一様）。
4. (log R)(0) = 0・(log R)′(0) = 1/4 > 0・端点 h(A_j)/2 ≤
   57/112 − 73/98 = −185/784 < 0 ⟹ 単峰性より交叉ちょうど 1 回。
5. θ_lo 側は K2748 既証明（h = 2cos((j+1)w)−2cos(w) < 0）。

**帰結**:
- K2748 は status: proved に昇格（θ_hi 側 COMPUTED が全称 PROVED に）。
- onset の明示的普遍ブラケット: (2πG_j+5)/4 ≤ k_on(j,1) ≤
  (2πḠ_j+5)/4+1（幅 O(1)≈30・j に普遍）。
  k_on(j,1) = π(8j+7)²/32 + O(1) = 2πj²+3.5πj+O(1)（誤差定数明示）。
- 新規 j=21..30（k_on = 2999, 3280, 3574, 3880, 4199, 4530, 4874,
  5231, 5600, 5982）で完全単一交叉を独立検証 10/10
  （全有効 k < k_on: h ≤ 0・k_on..20000: h > 0・担い手 [j+1] 単独）。
- 一般 s の両窓端恒等式（θ_hi 積形式 + θ_lo）も PROVED
  （1.33e-15）: エピソード型 (s≥2) と永久型 (s=1) の二分を説明。

## Artifacts

- research/experiments/fjladder-2125z-20261220/ (fjproof.js, outputs/fjproof-results.txt, README proof セクション)
- research/knowledge/items/K2748-fjladder.md (status: proved へ昇格)
- research/log/2026-12-20-fjladder-2125z.md (追補③)
