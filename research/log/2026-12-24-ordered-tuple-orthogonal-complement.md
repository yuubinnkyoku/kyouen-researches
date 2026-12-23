# ordered-tuple character lattice の直交補空間 dim2 (新ゴール round 30 / 丸 380–382, 2026-12-24)

round 30 は K3103 の rank23 ordered-tuple lattice の直交補空間を明示した (K3105)。
2 次元の整数 basis v1,v2 と Gram [[9,9],[9,30]], det=189=3³·7 を与えた。

## K3105: orthogonal complement (ordered_tuple_orthogonal_complement.py)

- **v1 = [−1,−1,0,0,−1,0,0,0,0,1,1,1,0,0,0,0,0,0,0,−1,−1,1,0,0,0]**
  (support size 9)
- **v2 = [−1,−1,−1,−1,0,−1,−1,−1,−1,1,2,2,−1,−1,1,1,−1,−1,2,−1,−1,0,0,0,1]**
  (support size 21)
- 全 120 π^k, 全 120 (π)_k, basic 10 π_S の multiplicity vector に直交 (dot=0)。
- primitive: gcd(coords)=1, **gcd(all 2×2 minors)=1** ⇒ v1,v2 が W∩Z²⁵ の Z-basis。
- **Gram [[9,9],[9,30]]**: norm 9,30; inner 9; **det=189=3³·7**。
- 検証: orthogonality (all 120×2 families + basic), independence, primitive,
  Gram 9,9,9,30 det189, support9/21 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3103 と整合)。

## 検証・数値

- **899 ゲート 0 失敗** (前回 896 + OTORTH 3)、**576 テスト OK** (前回 573 + 3)。
- K3105 validation エラー 0。
- 新規 K: **K3105**。
- 新規 script: `ordered_tuple_orthogonal_complement.py`;
  出力: `output/ordered_tuple_orthogonal_complement.{json,log}`,
  `output/run_round30_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. v1,v2 の表現論的意味; 直交補空間の Gram det 189=3³·7 の起源。
2. exterior/symmetric lattice 不変性の理由, Schur functors。
3. g の意味/37 の起源, C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証,
   Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
   zeta pullback, twist/H¹。

## ファイル

- `ordered_tuple_orthogonal_complement.py`
- `output/ordered_tuple_orthogonal_complement.{json,log}`, `output/run_round30_checks.log`
- K: `research/knowledge/items/K3105-ordered-tuple-orthogonal-complement.md`
