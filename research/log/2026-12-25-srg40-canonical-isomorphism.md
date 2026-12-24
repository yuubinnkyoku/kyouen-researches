# distance2 ≅ Schläfli−9K3 の group-preserving isomorphism はちょうど3個 (新ゴール round 66 / 丸 454–456, 2026-12-24)

round 66 は K3157 の witness を group-preserving に強化し、各 group p を同じ
plane p の3 lines に写す graph isomorphism が **ちょうど3個** 存在することを
backtracking で確認した (K3158)。

## K3158: group-preserving isomorphism (ovoid40_canonical_isomorphism.py)

- K3157 witness は plane 置換が 8-cycle+fixed。
- **group-preserving isomorphism**（group G_p = {O':O∩O'={p}} → plane p の3 lines）
  を9 groups × 6 permutations の backtracking で全列挙 → **ちょうど3個**。
- 3個とも:
  - 27→27 bijection;
  - B の全 edge を S=Schläfli−9K3 の edge に保存 (全 entry 一致);
  - 各 group p の像 = plane p の3 lines。
- 3 mappings を JSON に保存。
- 検証: count3, all group-preserving+edge iso, three bijections, nine groups —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3155/K3157 と整合)。

## 検証・数値

- **1010 ゲート 0 失敗** (前回 1007 + GQ40CANON 3)、**687 テスト OK** (前回 684 + 3)。
- K3158 validation エラー 0。
- 新規 K: **K3158**。
- 新規 script: `ovoid40_canonical_isomorphism.py`;
  出力: `output/ovoid40_canonical_isomorphism.{json,log}`,
  `output/run_round66_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 3 isomorphism の間の関係 / 全 graph isomorphism 数。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid40_canonical_isomorphism.py`
- `output/ovoid40_canonical_isomorphism.{json,log}`, `output/run_round66_checks.log`
- K: `research/knowledge/items/K3158-srg40-distance2-group-preserving-isomorphism-three.md`
