# 40-orbit SRG(40,12,2,4)=GQ(3,3) の subconstituents (新ゴール round 64 / 丸 450–452, 2026-12-24)

round 64 は K3153 の SRG(40,12,2,4)=GQ(3,3) point graph について、1 vertex の
local graph と distance2 subconstituent を計算した (K3155)。

## K3155: SRG40 subconstituents (ovoid40_subconstituents.py)

- **local graph (12 neighbors) = 4 個の K3 の disjoint union**:
  components `[[1,8,9],[2,35,36],[5,19,20],[6,26,30]]`, degrees2
  (GQ(3,3) の point を通る4 lines)。
- **distance2 (27 vertices)**:
  - **連結**, **8-regular**, **108 edges**, **36 triangles**;
  - common-neighbour 分布 (496 pairs): **{0:27, 1:108, 3:216}** (SRG ではない)。
- 検証: local4K3, distance2 27/8-reg/108, connected, tri36, common dist —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3152/K3153 と整合)。

## 検証・数値

- **1004 ゲート 0 失敗** (前回 1001 + GQ40SUB 3)、**681 テスト OK** (前回 678 + 3)。
- K3155 validation エラー 0。
- 新規 K: **K3155**。
- 新規 script: `ovoid40_subconstituents.py`;
  出力: `output/ovoid40_subconstituents.{json,log}`,
  `output/run_round64_checks.log`。
- 注: 当初 K3154 として push したが、他レーンが K3154-width90-p36-exact を
  追加したため **K3155 へ再採番**。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. distance2 27-vertex graph の spectrum / 27 lines との関係。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid40_subconstituents.py`
- `output/ovoid40_subconstituents.{json,log}`, `output/run_round64_checks.log`
- K: `research/knowledge/items/K3155-srg40-subconstituents-local-4k3-distance2-27.md`
