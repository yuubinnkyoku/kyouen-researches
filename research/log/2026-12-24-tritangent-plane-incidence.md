# tritangent plane 固定点の二重数え上げ (新ゴール round 49 / 丸 418–420, 2026-12-24)

round 49 は K3129 の explicit fixed plane を class-level の二重数え上げに拡張し、
45 tritangent planes の固定点 incidence を求めた (K3130)。

## K3130: tritangent plane incidence (tritangent_plane_incidence.py)

- W(E6) は **45 planes に推移的** (e6.generators で BFS, orbit 45)。
- 各類 C: f_C = tri45 固定点数; pairs=|C|f_C は45で割り切れ、
  **1 plane あたり |C|f_C/45 個**の C 要素が固定。
  - C13: f=1, |C|=4320 → pairs4320 → **96 / plane**。
  - C12: f=1, |C|=720 → 720 → **16 / plane**。
  - C11: f=9, |C|=80 → 720 → **16 / plane**。
  - C14: f=0 → 0。
- **Burnside**: Σ_C |C| f_C = **51840** = |W| → 1 orbit。
- 固定 plane を持つ類は **20 類** (C1,C2–C13,C16–C20,C22,C23)。
- 検証: transitivity, Burnside51840, divisibility, C13=96, C12=16, C11=16,
  C14 absent, classes20 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead; K3069/K3124/K3129 と整合)。

## 検証・数値

- **956 ゲート 0 失敗** (前回 953 + TRIPLANE 3)、**633 テスト OK** (前回 630 + 3)。
- K3130 validation エラー 0。
- 新規 K: **K3130**。
- 新規 script: `tritangent_plane_incidence.py`;
  出力: `output/tritangent_plane_incidence.{json,log}`,
  `output/run_round49_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 固定 plane incidence の個別対応 / subspace lattice。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `tritangent_plane_incidence.py`
- `output/tritangent_plane_incidence.{json,log}`, `output/run_round49_checks.log`
- K: `research/knowledge/items/K3130-tritangent-plane-fixed-incidence-double-counting.md`
