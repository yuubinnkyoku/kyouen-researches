# ordered-tuple character の real span の特徴付け (新ゴール round 40 / 丸 400–402, 2026-12-24)

round 40 は K3118 の Fourier 像から、ordered-tuple characters の span を
class function の条件として明示した (K3119)。

## K3119: ordered-tuple span (ordered_tuple_span_characterization.py)

- 全 120×2 ordered-tuple chars (π^k, (π)_k; k=1..12) で:
  - **C14 で値0** (C14 は全 π_S=0; K3118),
  - **C12 と C13 で同じ値** (fixed-count 行が同一; K3093)。
- よって `span_R{π^k,(π)_k} ⊂ {f : f(C14)=0 かつ f(C12)=f(C13)}`;
  条件 rank2, span rank23=codim2 なので **一致**:
  **`L_ord = {f∈R²⁵ : f(C14)=0 かつ f(C12)=f(C13)}`**。
- **saturation lattice**: 22 個の e_C (C∉{C12,C13,C14}) + e_C12+e_C13 (rank23);
  L_ord の index は **90** (K3103 SNF [1²¹,3,30])。
- 検証: C14=0, C12=C13, constraint rank2, rank23, kernel equality,
  saturation basis, index90 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3103/K3118 と整合)。

## 検証・数値

- **929 ゲート 0 失敗** (前回 926 + OTSPAN 3)、**606 テスト OK** (前回 603 + 3)。
- K3119 validation エラー 0。
- 新規 K: **K3119**。
- 新規 script: `ordered_tuple_span_characterization.py`;
  出力: `output/ordered_tuple_span_characterization.{json,log}`,
  `output/run_round40_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. v1,v2 (C12,C13,C14 support) の幾何的意味; C14 のクラス。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ordered_tuple_span_characterization.py`
- `output/ordered_tuple_span_characterization.{json,log}`, `output/run_round40_checks.log`
- K: `research/knowledge/items/K3119-ordered-tuple-span-characterization.md`
