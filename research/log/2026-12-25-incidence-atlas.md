# 10自然集合の line-incidence matrix atlas (新ゴール round 55 / 丸 432–434, 2026-12-24)

round 55 は 10 自然集合すべてについて line-incidence matrix B_S (27×|S|) の
rank / SNF / mod-p rank を計算し、torsion の分類を得た (K3143)。

## K3143: incidence atlas (incidence_atlas.py)

| S | size | rank_Q | mod2 | mod3 | mod5 | SNF (torsion) |
|---|---:|---:|---:|---:|---:|---|
| lines27 | 27 | 27 | 27 | 27 | 27 | 1²⁷ |
| ds36 | 36 | 21 | **6** | 21 | 21 | [1⁶,2¹⁴,4] (index2¹⁶) |
| tri45 | 45 | 21 | 21 | 21 | 21 | 1²¹ |
| sixers72 | 72 | 27 | **26** | **21** | 27 | [1²¹,3⁵,18] (coker order2·3⁷=4374) |
| int135 | 135 | 27 | 26 | 27 | 27 | [1²⁶,2] |
| skew216 | 216 | 27 | 26 | 27 | 27 | [1²⁶,2] |
| pairs351 | 351 | 27 | 26 | 27 | 27 | [1²⁶,2] |
| flags135 | 135 | 27 | 27 | 27 | 27 | 1²⁷ |
| sixerline432 | 432 | 27 | 27 | 27 | 27 | 1²⁷ |
| dsline432 | 432 | 27 | 27 | 27 | 27 | 1²⁷ |

- **ds36**: rank21; 2-primary torsion index **2¹⁶**; mod2 rank6; left ker dim6
  (χ6 row3), right ker dim15。
- **sixers72**: rank27; cokernel order **4374**; mod2 rank26, mod3 rank21。
- **int135/skew216/pairs351**: rank27; coker Z/2。
- **flags135/sixerline432/dsline432**: unimodular surjection (SNF1²⁷)。
- 検証: sizes, ranks, mod2/3/5 ranks, SNF all10 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3142/K3069 と整合)。

## 検証・数値

- **977 ゲート 0 失敗** (前回 974 + INCATLAS 3)、**654 テスト OK** (前回 651 + 3)。
- K3143 validation エラー 0。
- 新規 K: **K3143**。
- 新規 script: `incidence_atlas.py`;
  出力: `output/incidence_atlas.{json,log}`,
  `output/run_round55_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. ds36/sixers72 の torsion の W(E6)-加群的な意味 / cokernel 構造。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `incidence_atlas.py`
- `output/incidence_atlas.{json,log}`, `output/run_round55_checks.log`
- K: `research/knowledge/items/K3143-incidence-atlas-10-natural-sets.md`
