# GQ(4,2) の plane41 局所・距離2部分グラフ (新ゴール round 50 / 丸 422–424, 2026-12-24)

round 50 は K3131 の tritangent-plane graph (SRG(45,12,3,3)=GQ(4,2) point graph)
について、Coxeter 固定 plane41 の局所・距離2部分グラフを解析した (K3132)。
あわせて K3131 の GQ 表記を **GQ(4,2)** (45 points, 27 lines of size5, 各 point は
3 lines 上) に訂正した (GQ(2,4) は誤記)。

## K3132: GQ subconstituents (gq_local_subconstituent.py)

- plane41 (lines [9,14,15], K3129) を固定。
- **local graph (12 neighbors) = 3 個の K4 の disjoint union**:
  - line9 → [3,20,39,40]; line14 → [9,26,35,38]; line15 → [12,17,30,44]。
  - 各 K4 は4頂点6辺; 全体 18 edges; local degree 3。
- **距離2 (32 nonneighbors)**: **連結**, 9-regular, **144 edges**, **288 triangles**,
  common-neighbor 分布 **{0:16, 2:288, 3:192}** (496 pairs) ⇒ SRG ではない。
- 検証: plane lines, local 3 components, =line groups, distance2 32/9-reg/144,
  connected/288 tri, common distribution — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3129/K3131 と整合)。

## 訂正

- K3131 は GQ(2,4) と書いていたが、line が5 points・point が3 lines なので
  **GQ(4,2)** が正しい。K3131 本体・log・共有 log の表記を修正 (数値は不変)。

## 検証・数値

- **962 ゲート 0 失敗** (前回 959 + GQLOCAL 3)、**639 テスト OK** (前回 636 + 3)。
- K3131/K3132 validation エラー 0。
- 新規 K: **K3132**。
- 新規 script: `gq_local_subconstituent.py`;
  出力: `output/gq_local_subconstituent.{json,log}`,
  `output/run_round50_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. plane41 stabilizer による distance2 の orbit 分解 / GQ(4,2) の code。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `gq_local_subconstituent.py`
- `output/gq_local_subconstituent.{json,log}`, `output/run_round50_checks.log`
- K: `research/knowledge/items/K3132-gq-local-distance2-subconstituents.md`
