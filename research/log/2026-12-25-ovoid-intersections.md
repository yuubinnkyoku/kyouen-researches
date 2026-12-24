# GQ(4,2) ovoid 200個の intersection numbers (新ゴール round 62 / 丸 446–448, 2026-12-24)

round 62 は K3148 の200 ovoids の相互 intersection 分布を orbit (40/160) ごとに
計算した (K3152)。

## K3152: ovoid intersections (ovoid_intersections.py)

- **O in 40-orbit**:
  - same 40-orbit (39個): **1×27, 3×12**
  - other 160-orbit: **0×40, 2×108, 6×12**
- **O in 160-orbit**:
  - same 160-orbit (159個): **0×21, 1×81, 3×30, 4×27**
  - other 40-orbit: **0×10, 2×27, 6×3**
- **全 C(200,2)=19900 pairs**: **0:3280, 1:7020, 2:4320, 3:2640, 4:2160, 6:480**
  (intersection 5,7,8 はなし)。
- 検証: 4 split distributions, row sums199, global distribution, pairs19900,
  no5/7/8 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3149 と整合)。

## 検証・数値

- **998 ゲート 0 失敗** (前回 995 + GQOVINT 3)、**675 テスト OK** (前回 672 + 3)。
- K3152 validation エラー 0。
- 新規 K: **K3152**。
- 新規 script: `ovoid_intersections.py`;
  出力: `output/ovoid_intersections.{json,log}`,
  `output/run_round62_checks.log`。
- 注: 当初 K3151 として push したが、他レーンが K3151-width88-89-p36-exact を
  追加したため **K3152 へ再採番** (自分のファイル・参照のみ更新)。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. triple intersections / ovoid graph の spectral 構造。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid_intersections.py`
- `output/ovoid_intersections.{json,log}`, `output/run_round62_checks.log`
- K: `research/knowledge/items/K3152-gq-ovoid-intersection-numbers.md`
