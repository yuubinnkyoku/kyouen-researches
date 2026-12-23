# V の isotypic decomposition と Hecke algebra の中心 (新ゴール round 32 / 丸 384–386, 2026-12-24)

round 32 は K3106 の V=⊕_{10 sets} C[S] (dim1881) の isotypic 次元と、
commutant End_W(V) の中心を記録した (K3107)。

## K3107: isotypic decomposition / center (isotypic_decomposition_center.py)

- M_i=[11,11,2,6,20,4,7,4,9,2], degrees=[1,6,15,15,20,24,30,60,64,81]。
- **isotypic 次元 M_i·d_i = [11, 66, 30, 90, 400, 96, 210, 240, 576, 162]**
  (sum **1881** = dim V)。
- **center End_W(V) = 10 次元**; primitive central idempotents E_i
  (χ_i-isotypic projector) が basis; rank(E_i)=trace(E_i)=M_i d_i。
- **M_1=11 = V 上の W-orbit 数**: pairs351 のみ2 orbit
  (int135 + skew216); 他9 sets は transitive。
- 検証: isotypic dims, sum1881, center10, orbit sum11, pairs2/others1 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3106/K3069 と整合)。

## 検証・数値

- **905 ゲート 0 失敗** (前回 902 + ISOCTR 3)、**582 テスト OK** (前回 579 + 3)。
- K3107 validation エラー 0。
- 新規 K: **K3107**。
- 新規 script: `isotypic_decomposition_center.py`;
  出力: `output/isotypic_decomposition_center.{json,log}`,
  `output/run_round32_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 中心 idempotents の明示行列 / class sums; 11 incidence maps が生成する部分代数の次元。
2. v1,v2 の意味/Gram 189, exterior/symmetric lattice 不変性の理由。
3. g の意味/37 の起源, C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証,
   分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `isotypic_decomposition_center.py`
- `output/isotypic_decomposition_center.{json,log}`, `output/run_round32_checks.log`
- K: `research/knowledge/items/K3107-isotypic-decomposition-center-of-hecke-algebra.md`
