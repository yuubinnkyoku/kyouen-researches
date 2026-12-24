# SRG(40) の distance2 graph = Schläfli graph − 9 line-triangles (新ゴール round 65 / 丸 452–454, 2026-12-24)

round 65 は K3155 の distance2 27-vertex graph を Schläfli graph から O の9 planes
の line-triangles を除いた graph と同定した (K3157)。

## K3157: distance2 = S − 9K3 (ovoid40_distance2_schlafli_minus_triangles.py)

- 40-orbit ovoid O (9 planes→27 lines 分割) を固定。
- distance2 27 ovoids (|O∩O'|=1) は intersection plane p∈O ごとに3個ずつ
  9 groups に分かれる。
- **explicit bijection witness (27→27)** が distance2 graph B を
  **S = Schläfli − O の9 line-triangles** に同型写像; 全 edge 保存を検証。
- B / S とも **degree8, edges108, triangles36**, traces **0,216,216**
  (spectrum 8¹,2¹²,(−1)⁸,(−4)⁶)。
- 9 groups は witness により9 plane-triangles に置換される; witness の
  plane 置換は `0→0,44→28,18→10,24→38,38→40,40→6,28→18,6→44,10→24`
  (8-cycle + fixed point)。各 group の3 ovoid が1 plane の3 lines に対応。
- 検証: iso bijection, deg/edges/tri, traces, groups→plane triangles,
  9 groups, 9 removed triangles — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3152/K3155 と整合)。

## 検証・数値

- **1007 ゲート 0 失敗** (前回 1004 + GQ40D2SCHLAFLI 3)、**684 テスト OK** (前回 681 + 3)。
- K3157 validation エラー 0。
- 新規 K: **K3157**。
- 新規 script: `ovoid40_distance2_schlafli_minus_triangles.py`;
  出力: `output/ovoid40_distance2_schlafli_minus_triangles.{json,log}`,
  `output/run_round65_checks.log`。
- 注: 当初 K3156 として push したが、他レーンが K3156-width91-p36-exact を
  追加したため **K3157 へ再採番**。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. canonical bijection (p→plane を identity にできるか) / 27 lines との自然な対応。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid40_distance2_schlafli_minus_triangles.py`
- `output/ovoid40_distance2_schlafli_minus_triangles.{json,log}`, `output/run_round65_checks.log`
- K: `research/knowledge/items/K3157-srg40-distance2-schlafli-minus-nine-triangles.md`
