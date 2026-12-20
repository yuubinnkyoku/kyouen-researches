# Claim: 2125z fjladder — F_j ladder ep+ 生涯構造の全確定 (K2748, fast lane s11)

## Status: OPEN

Claimed by the 2125z fast-lane run at 2026-12-20T21:27Z.

## Scope

F_j = { +g_{2r} + f_{2k-4-2j} } (famdrift/K2743 規約) の ep+ 窓
(theta in (pi/(4k-4), pi/(4k-5)), box = 2 sin(2k th)) における
条件付き member の生涯構造:

1. **Debut 閉形式**: envelope 判定 k_debut(j) = min{k: W_j(k) >= 0},
   W_j(k) = sqrt2 + f((2k-4-2j)pi/(4k-5)) - 2cos(5pi/(2(4k-5)))
   (必要側は W の単調性で証明済み・十分性は観測 15/15)。
   漸近 k0(j) = [pi(4j+3)/(pi-2 beta0)+5]/4, 傾き 4.38379
   (beta0 = pi/4 + arcsin(sqrt2-1))。
2. **生涯 = エピソード梯子** (k <= 300, j = 0..12): debut cluster
   (共鳴 member r ~ k/2) → member r = j+s の s 降順 transit 群 →
   s=1 (境界 member r = j+1) の linger。
3. **永久 linger** [theta_lo 側は証明]: 恒等式
   h_{j+1}(theta_lo) = 2cos((j+1)w) - 2cos(w) < 0 (w = pi/(2k-2),
   全 k >= (j+3)/2) により cross は theta_lo より上に永遠に留まり、
   h_{j+1}(theta_hi) の単一上向交叉 k_on(j,1) 以降は常に条件付き。
   **F_j は死なない**。k_on(j,1) ~ pi(32j^2+56j-25)/16 + 5/4
   (j=1..12: 14, 44, 87, 142, 209, 289, 382, 487, 605, 735, 878, 1034)。
   K2728 の境界 member 読みの精密化 (r 側は窓内から・m 側は窓外)。

## Plan

claim OPEN → kit (research/experiments/fjladder-2125z-20261220/) →
K2748 item + log + claim CLOSED。main に直接反映 (branch/PR なし)。

## Parallel-run note

2105z fambpass (K2747, famB 通過型) とは課題が異なる (F_j ladder は
K2746 ログの引き継ぎ②)。fjladder/F_j ladder で重複 claim なしを確認済み。
