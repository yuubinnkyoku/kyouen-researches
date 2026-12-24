# 40 parallel classes は SRG(40,12,2,4) をなし、自然に元の SRG40 と同型 (新ゴール round 71 / 丸 464–466, 2026-12-24)

round 71 は K3165 の40 parallel classes 同士の 5×5 block-intersection matrix を
解析し、class graph が SRG(40,12,2,4) で元の SRG40 と自然同型であることを
示した (K3166)。

## K3166: parallel class graph (ovoid_parallel_class_graph.py)

- 2 classes の 5×5 block-intersection matrix は2 pattern のみ:
  - **type A** (540 pairs): rows `(1,1,1,2,4)⁴,(1,2,2,2,2)`
  - **type B** (240 pairs): rows `(0,0,0,3,6)²,(0,0,3,3,3)³`
  - total 780=C(40,2)。
- **typeB を adjacency** とする graph: **degree12, λ=2, μ=4** →
  **SRG(40,12,2,4)**。
- class→唯一の40-orbit ovoid の自然 bijection で:
  - **typeB ⇔ 40-orbit ovoids が intersection3 (adjacent)**
  - **typeA ⇔ intersection1 (nonadjacent)**
  - よって class graph は元の SRG(40) に**自然同型**。
- 検証: pattern counts, typeB SRG params, typeB↔intersection3, natural bijection
  — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3152/K3153/K3165 と整合)。

## 検証・数値

- **1025 ゲート 0 失敗** (前回 1022 + GQ40PARGRAPH 3)、**702 テスト OK** (前回 699 + 3)。
- K3166 validation エラー 0。
- 新規 K: **K3166**。
- 新規 script: `ovoid_parallel_class_graph.py`;
  出力: `output/ovoid_parallel_class_graph.{json,log}`,
  `output/run_round71_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. parallel classes / class graph のさらなる幾何 (resolvable design 等)。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid_parallel_class_graph.py`
- `output/ovoid_parallel_class_graph.{json,log}`, `output/run_round71_checks.log`
- K: `research/knowledge/items/K3166-parallel-class-graph-srg40-selfisomorphic.md`
