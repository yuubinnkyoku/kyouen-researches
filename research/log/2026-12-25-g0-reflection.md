# explicit bijection を実装する g0 は reflection (class C16) (新ゴール round 76 / 丸 474–476, 2026-12-24)

round 76 は K3170 の g0 の正体を同定し、**W(E6) の reflection (class C16)** で
あることを示した (K3172)。

## K3172: g0 reflection (g0_reflection.py)

- **g0 order=2**; lines cycle type **2⁶1¹⁵**, tri45 **2¹⁵1¹⁵** → **class C16**
  (reflection class)。
- V=χ6(row3) 上の power sums (p1,p2)=(4,6) → charpoly
  **t⁶−4t⁵+5t⁴−5t²+4t−1 = (t−1)⁵(t+1)** → 固有値1⁵,−1, **rank(g0−I)=1**。
- よって spreads↔double sixes の explicit equivariant bijection は **reflection g0**
  で実装される。
- 検証: order2, cycle types, class C16, charpoly, p1p2 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3112/K3170 と整合)。

## 検証・数値

- **1039 ゲート 0 失敗** (前回 1037 + G0REFL 2)、**716 テスト OK** (前回 714 + 2)。
- K3172 validation エラー 0。
- 新規 K: **K3172**。
- 新規 script: `g0_reflection.py`;
  出力: `output/g0_reflection.{json,log}`,
  `output/run_round76_checks.log`。
- 注: 当初 K3171 として push したが、他レーンが K3171-oddq-class-pencil-structure を
  追加したため **K3172 へ再採番** (自分のファイル・参照のみ更新)。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. この reflection の幾何的意味 / 他の g0。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `g0_reflection.py`
- `output/g0_reflection.{json,log}`, `output/run_round76_checks.log`
- K: `research/knowledge/items/K3172-bijection-implemented-by-reflection-c16.md`
