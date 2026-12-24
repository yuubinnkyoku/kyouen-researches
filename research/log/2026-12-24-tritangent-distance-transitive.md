# tritangent plane graph は distance-transitive (rank 3) (新ゴール round 51 / 丸 424–426, 2026-12-24)

round 51 は K3131/K3132 の tritangent-plane graph について、plane41 stabilizer の
orbit を W(E6) 全列挙で計算し、distance-transitivity を確認した (K3133)。

## K3133: distance-transitive (tritangent_distance_transitive.py)

- e6.generators() から W(E6) を全列挙: **order 51840**。
- plane41 の stabilizer: **order 1152** (=|W|/45)。
- stabilizer の 45 planes への orbits: **{plane41} (1), neighbors (12), distance2 (32)**。
- stabilizer は 12 neighbors に推移的、32 distance2 にも推移的 →
  **rank 3, distance-transitive**。
- **intersection array {12,8;1,3}**:
  b0=12, b1=8, c1=1, c2=3, a1=3, a2=9。
- 検証: group/stab orders, orbit sizes [1,12,32], N/M transitive, rank3,
  intersection array — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3129/K3131/K3132 と整合)。

## 検証・数値

- **965 ゲート 0 失敗** (前回 962 + TRIDIST 3)、**642 テスト OK** (前回 639 + 3)。
- K3133 validation エラー 0。
- 新規 K: **K3133**。
- 新規 script: `tritangent_distance_transitive.py`;
  出力: `output/tritangent_distance_transitive.{json,log}`,
  `output/run_round51_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. stabilizer (order1152) の内部構造 / distance2 の各点 stabilizer。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `tritangent_distance_transitive.py`
- `output/tritangent_distance_transitive.{json,log}`, `output/run_round51_checks.log`
- K: `research/knowledge/items/K3133-tritangent-plane-graph-distance-transitive.md`
