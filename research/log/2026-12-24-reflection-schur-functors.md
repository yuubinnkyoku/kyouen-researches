# reflection representation の Schur functors (新ゴール round 38 / 丸 396–398, 2026-12-24; 同日 row3 訂正)

> **訂正**: 初版は K3112 と同じく row2 を reflection として使用; hecke-verifier の
> 指摘で **true reflection row3** に修正。n=3 の odd-|λ| は
> S_(3)=χ6(row3)+χ20(row11)+χ30(row15), S_(2,1)=χ6(row3)+χ64(row20),
> S_(1,1,1)=χ20(row9); n=2,4 (even) は初版と同じ。
> 正本は K3117 と `output/reflection_schur_functors.json` (row3)。

round 38 は reflection V=χ6 の Schur functors S_λ(V) を partitions of 2,3,4 で
計算し、25 既約に分解した (K3117)。

## K3117: reflection Schur functors (reflection_schur_functors.py)

- n=2: S_(2)=1+χ20(row11); S_(1,1)=χ15(row6)。
- n=3: **S_(3)=χ6(row2)+χ20(row10)+χ30(row14)** (dim56);
  **S_(2,1)=χ6(row2)+χ64(row19)** (dim70);
  **S_(1,1,1)=χ20(row9)** (dim20)。
- n=4:
  - S_(4)=1+χ6(row3)+χ15(row8)+2χ20(row11)+χ64(row20) (dim126)
  - **S_(3,1)=χ15(row6)+χ20(row11)+χ30(row15)+χ64(row20)+χ81(row23)** (dim210)
  - **S_(2,2)=1+χ20(row11)+χ24(row13)+χ60(row17)** (dim105)
  - **S_(2,1,1)=χ15(row6)+χ90(row24)** (dim105)
  - **S_(1,1,1,1)=χ15(row5)** (dim15)
- dims は hook-content formula と一致 (n3 [56,70,20], n4 [126,210,105,105,15])。
- 検証: all decompositions expected, all dims hook-content, n3/n4 dims,
  S_(2,1)=χ6+χ64 — checks all True。
- 独立 DSH subagent `hecke-verifier` に K3112/K3113/K3116 の再計算を依頼中
  (K3117 自体は lead exact integer; K3112 と整合)。

## 検証・数値

- **923 ゲート 0 失敗** (前回 920 + REFSCHUR 3)、**600 テスト OK** (前回 597 + 3)。
- K3117 validation エラー 0。
- 新規 K: **K3117**。
- 新規 script: `reflection_schur_functors.py`;
  出力: `output/reflection_schur_functors.{json,log}`,
  `output/run_round38_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. n≥5 の Schur functors / 他の既約表現の Schur functors。
2. v1,v2 の意味/Gram 189, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源。
3. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
4. C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近,
   g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `reflection_schur_functors.py`
- `output/reflection_schur_functors.{json,log}`, `output/run_round38_checks.log`
- K: `research/knowledge/items/K3117-reflection-representation-schur-functors.md`
