# Claim: failure geography census 1630Z (fast lane s11)

- claim_id: 2026-12-19-1630z-failgeo-census-claim
- session: 2026-12-19 ~16:30Z fast lane s11
- status: OPEN
- opened: 2026-12-19T16:30Z
- scope: (a) 大 t 領域のタイ勝者形 no-failure 定理 (rung-0 シャドウ窓による
  枝刈り: k >= 3, t >= 4 で軸 m*PI/(2*phi) が [3,k] 内の整数の 2 近傍に
  ないなら tie-winner failure は存在しない; 系として PI*t/2 > k+2 なら
  failure なし — K2674 次課題 (3) の任意 (k,t) 一般化) +
  (b) これによる census 拡張 (k <= 200, t <= ceil(2(k+2)/PI)+1 の全数
  tie/window 枝刈り + survivor 全 WD 評価; k=2 は t <= 500 全数で
  K2671 定理 k2map との照合)。
- kind: computation + proof (tie-winner form theorem)
- relation: K2674 (必要条件の一般化・census は K2672 の k<=60, t<=500 を
  k<=200 へ拡張; 大 t 側の陰性は K2672 センサスの t > 2(k+2)/PI 領域
  27,600 スポットと整合するはず), K2675 (シャドウ窓機構の rung-0 軸版)
- planned artifacts:
  - research/experiments/failgeo-census-1630z-20261219/ (kit)
  - research/knowledge/items/K2676-failgeo-large-t-nofailure-census-k200.md (K番号はpush直前に要再確認)
  - research/log/2026-12-19-failgeo-census-1630z.md

## 主張 (作業中)

1. [PROVED・タイ勝者形] 大 t no-failure 定理 (rung-0 シャドウ窓)。
2. [COMPUTED] census 拡張 k<=200: 新規 sparse failure の発見と
   既知 518 (k=2 family + 22 sparse) の再現。
3. [COMPUTED] K2672 センサス (k<=60, t<=500) との全レコード照合。

## 制約

- repo checkout なし (check.py/build.py 未実施・慣例開示)。PC 到達不可
  (scheduled task)。
- tie-winner 形の定理は「全 failure は TT タイ勝者」観測 (762+ スポット)
  を仮定しないが、prune されたスポットの非 failure はタイ勝者形
  (非 TT failure の不可能性は引き続き open)。
- 11x11 空盤 UNKNOWN 不変・verdicts 不消費。
