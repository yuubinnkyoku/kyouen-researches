# tritangent-plane graph の clique 構造 — 27 maximal K5s = 27 lines (新ゴール round 58 / 丸 438–440, 2026-12-24)

round 58 は 45 tritangent planes の line 共有 graph の clique を列挙し、
**maximal clique がちょうど27 lines に対応する 27 個の K5** であることを確認した (K3146)。

## K3146: tritangent cliques (tritangent_cliques.py)

- **clique 数**: K3=**270**, K4=**135**, K5=**27**。
- **27 個の K5 = 各 line に含まれる5 planes の集合** (line_set と完全一致)。
- **Bron–Kerbosch maximal cliques**: size 分布 **{5:27}**; maximal は27個の K5 のみ。
  K4以下は必ず K5 に拡張。
- **全 edge 270 はちょうど1個の K5 に含まれる** (GQ(4,2) の line)。
- K3=27·10, K4=27·5 は各 K5 内 subset。
- 検証: counts, K5=lines, maximal only27 K5, edge unique, K4/K3 counts —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3131/K3142/K3145 と整合)。

## 検証・数値

- **986 ゲート 0 失敗** (前回 983 + TRICLIQUE 3)、**663 テスト OK** (前回 660 + 3)。
- K3146 validation エラー 0。
- 新規 K: **K3146**。
- 新規 script: `tritangent_cliques.py`;
  出力: `output/tritangent_cliques.{json,log}`,
  `output/run_round58_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. ovoid / spread 等 GQ(4,2) の further incidence 構造。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `tritangent_cliques.py`
- `output/tritangent_cliques.{json,log}`, `output/run_round58_checks.log`
- K: `research/knowledge/items/K3146-tritangent-plane-graph-maximal-cliques.md`
