# Claim: 2125z fjladder — F_j ladder ep+ 生涯構造の全確定 (K2748, fast lane s11)

## Status: OPEN → CLOSED (2026-12-20T21:35Z)

成果確定。3 コミット構成 (claim OPEN f7b4b62a → kit 18ad0c8c →
K2748 + log + 本クローズ)。

## 確定した成果

1. **Debut 閉形式** [必要側 PROVED・十分側 15/15]:
   k_debut(j) = min{k: √2+f((2k−4−2j)π/(4k−5)) ≥ 2cos(5π/(2(4k−5)))}。
   漸近 4.3838j+4.5379（傾き π/(π−2β₀)、β₀ = π/4+arcsin(√2−1)）。
2. **生涯 = エピソード梯子** [COMPUTED k≤300・K2743 全行一致]:
   debut cluster → r = j+s の s 降順 transit → s=1 linger。
3. **永久 linger・F_j は死なない** [θ_lo 側 PROVED]:
   h_{j+1}(θ_lo) = 2cos((j+1)w)−2cos(w) < 0（全 k ≥ (j+3)/2・厳密恒等式）。
   k_on(j,1) = 14, 44, 87, 142, 209, 289, 382, 487, 605, 735, 878, 1034
   (j=1..12・漸近式 π(32j²+56j−25)/16+5/4 は ±1 以内・j=7..12 は予言)。
   以降すべての有限 k で境界 member r = j+1 が条件付き。
   K2728 境界 member 読みの精密化（r 側は窓内から・m 側は窓外）。

## Artifacts

- research/experiments/fjladder-2125z-20261220/ (README.md, fjladder.js, outputs/fjladder-results.txt)
- research/knowledge/items/K2748-fjladder.md
- research/log/2026-12-20-fjladder-2125z.md
