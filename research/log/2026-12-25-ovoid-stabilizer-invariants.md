# GQ(4,2) ovoid stabilizer 2群の group invariants (新ゴール round 61 / 丸 444–446, 2026-12-24)

round 61 は K3149 の ovoid stabilizer S_40 (1296), S_160 (324) について、
center / derived subgroup / abelianization / conjugacy classes / exponent を
計算した (K3150)。

## K3150: ovoid stabilizer invariants (ovoid_stabilizer_invariants.py)

| stabilizer | order | center | derived | abelianization | classes | exponent |
|---|---:|---:|---:|---|---:|---:|
| S_40 | **1296** | 1 | **648** | **C2** | **18** | **12** |
| S_160 | **324** | 1 | **81** | **C2×C2** | **17** | **9** |

- S_40 class sizes: [1,2,9,18,24⁴,54,72³,108²,144,162²,216] (sum1296)。
- S_160 class sizes: [1,2,6⁴,9,18⁵,27²,36,54²] (sum324)。
- 検証: orders, centers, derived, abelianizations, classes, exponents —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3149 と整合)。

## 検証・数値

- **995 ゲート 0 失敗** (前回 992 + GQOVINV 3)、**672 テスト OK** (前回 669 + 3)。
- K3150 validation エラー 0。
- 新規 K: **K3150**。
- 新規 script: `ovoid_stabilizer_invariants.py`;
  出力: `output/ovoid_stabilizer_invariants.{json,log}`,
  `output/run_round61_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. stabilizer 1296/324 の同型 type 同定。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid_stabilizer_invariants.py`
- `output/ovoid_stabilizer_invariants.{json,log}`, `output/run_round61_checks.log`
- K: `research/knowledge/items/K3150-ovoid-stabilizer-group-invariants.md`
