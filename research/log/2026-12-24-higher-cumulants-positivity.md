# configuration counts の高次 cumulants の正値性 (新ゴール round 42 / 丸 404–406, 2026-12-24)

round 42 は X_S の single κ3,κ4 と全220 mixed third cumulants を Haar/q=2 で
計算し、すべて厳密に正であることを確認した (K3121)。

## K3121: higher cumulants (higher_cumulants.py)

- **single κ3,κ4 (Haar, q=2) はすべて正**。
  - Haar κ3: lines8, ds9, tri10, sixers42, int151, skew446, pairs2076,
    flags151, sixerline2990, dsline2990。
  - Haar κ4: 59,91,133,1104,9249,54464,392273,9249,811530,811530。
- **全220 mixed third cumulants が Haar・q=2 両方で厳密に正**:
  - Haar: 220 pos, 0 zero, 0 neg; min≈5.0, max≈2990.0。
  - q=2: 220 pos, 0 zero, 0 neg; min≈1.21875, max≈389.125。
- flags=int, sixerline=dsline の対称性も成立。
- 検証: Haar κ3/κ4 expected, single positivity, mixed220 positive both,
  counts220, symmetry — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3070/K3085 と整合)。

## 検証・数値

- **935 ゲート 0 失敗** (前回 932 + CUMUL 3)、**612 テスト OK** (前回 609 + 3)。
- K3121 validation エラー 0。
- 新規 K: **K3121**。
- 新規 script: `higher_cumulants.py`;
  出力: `output/higher_cumulants.{json,log}`, `output/run_round42_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 高次 cumulants の正値性の一般証明 / mixed fourth cumulants。
2. C14/C12/C13 の幾何的意味; 11 incidence maps 部分代数; e_i の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `higher_cumulants.py`
- `output/higher_cumulants.{json,log}`, `output/run_round42_checks.log`
- K: `research/knowledge/items/K3121-higher-cumulants-positivity.md`
