# GQ(4,2) の ovoid 200個 (W-orbits 40+160) と spread 不在 (新ゴール round 59 / 丸 440–442, 2026-12-24)

round 59 は 45 tritangent-plane points / 27 line K5s の GQ(4,2) について、
ovoid (各 line と1点で交わる9点集合) と spread (9 lines による45点分割) を
全探索した (K3148)。

## K3148: GQ ovoids/spreads (gq_ovoids_spreads.py)

- **ovoid = 200個**; 全 ovoid が 27 lines 各々と1点で交わる。
- **W(E6) の ovoid への orbits = size 40 と160**:
  - 40-orbit の stabilizer order **1296**;
  - 160-orbit の stabilizer order **324**。
- 各 plane を含む ovoid 数: 40-orbit から **8**, 160-orbit から **32**
  (合計 **40**, 全 plane 一定)。
- **spread は0個** (line K5 による exact cover を全探索)。
- 検証: ovoid200, line 交差, orbits [40,160], per-plane 8/32, total40,
  stabilizers1296/324, spread0 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3131/K3146 と整合)。

## 検証・数値

- **989 ゲート 0 失敗** (前回 986 + GQOVOID 3)、**666 テスト OK** (前回 663 + 3)。
- K3148 validation エラー 0。
- 新規 K: **K3148**。
- 新規 script: `gq_ovoids_spreads.py`;
  出力: `output/gq_ovoids_spreads.{json,log}`,
  `output/run_round59_checks.log`。
- 注: 当初 K3147 として push したが、他レーンが K3147-width86-87-p34-p36-exact を
  追加したため **K3148 へ再採番** (自分のファイル・参照のみ更新)。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 40-orbit ovoid の幾何的特徴付け / stabilizer 構造。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `gq_ovoids_spreads.py`
- `output/gq_ovoids_spreads.{json,log}`, `output/run_round59_checks.log`
- K: `research/knowledge/items/K3148-gq-ovoids-spreads-40-160-no-spread.md`
